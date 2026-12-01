#!/usr/bin/env python3
"""Read main.tex and its inputs; export canonical metadata using existing TeX keys.

This tool never writes into the manuscript directory. The generated BibTeX is a
reviewable export, not a second maintained bibliography or an applied TeX patch.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

from build_catalog import bibliography, require
from sync_manuscript_sections import bib_entries, citations, match_sources

ROOT = Path(__file__).resolve().parents[1]


def strip_comments(text):
    # A percent preceded by an odd number of backslashes is escaped.
    return re.sub(r'(?m)(?<!\\)((?:\\\\)*)%[^\n]*', r'\1', text)


def normalize(text):
    text = re.sub(r'\\+(?:["\'`^~=.uvHckbd])\s*', '', text)
    text = unicodedata.normalize('NFKD', text).casefold()
    return re.sub(r'[^a-z0-9]', '', text)


def author_list(text):
    out = []
    for name in re.split(r'\s+and\s+', text):
        name = name.replace('{', '').replace('}', '').strip()
        if ',' in name:
            last, first = name.split(',', 1)
            name = first.strip() + ' ' + last.strip()
        out.append(normalize(name))
    return out


def manuscript_inputs(main):
    base = main.parent
    inputs, sections, bibliography_paths, external = {}, {}, set(), set()
    active = set()

    def visit(path):
        require(path not in active, f'Recursive TeX input: {path}')
        if path in inputs:
            return
        active.add(path)
        raw = path.read_text(encoding='utf-8')
        text = strip_comments(raw)
        relative = path.relative_to(base).as_posix()
        inputs[path] = hashlib.sha256(path.read_bytes()).hexdigest()
        title = re.search(r'\\section\*?\{([^}]+)\}', text)
        sections[relative] = {'title': title[1] if title else relative,
                              'citation_keys': citations(text)}
        for command, name in re.findall(r'\\(input|include|bibliography|addbibresource)\s*\{([^}]+)\}', text):
            if command in ('bibliography', 'addbibresource'):
                for item in name.split(','):
                    p = base / item.strip()
                    bibliography_paths.add(p if p.suffix else p.with_suffix('.bib'))
            else:
                p = base / name
                p = p if p.suffix else p.with_suffix('.tex')
                if p.exists():
                    visit(p)
                else:
                    # TeX-distribution files such as glyphtounicode are external.
                    require('/' not in name, f'Missing local TeX input: {name}')
                    external.add(name)
        active.remove(path)

    visit(main)
    entries = {}
    for path in sorted(bibliography_paths):
        require(path.exists(), f'Missing bibliography: {path}')
        current = bib_entries(strip_comments(path.read_text()))
        require(not (entries.keys() & current.keys()), 'Duplicate keys across bibliography files')
        entries.update(current)
        inputs[path] = hashlib.sha256(path.read_bytes()).hexdigest()
    return inputs, sections, entries, sorted(external)


def table(headers, rows):
    def cell(value): return str(value).replace('|', '\\|').replace('\n', ' ')
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '|' + '|'.join(['---'] * len(headers)) + '|'] +
                     ['| ' + ' | '.join(map(cell, row)) + ' |' for row in rows])


def outputs(main):
    data = json.loads((ROOT / 'data/papers.json').read_text())
    papers = data['papers']; by_id = {p['id']: p for p in papers}
    inputs, sections, entries, external = manuscript_inputs(main)
    cited = {key for section in sections.values() for key in section['citation_keys']}
    missing = sorted(cited - entries.keys())
    matches = match_sources(entries, papers)
    unmatched = sorted(key for key, match in matches.items() if match['id'] is None)
    require(not missing, f'Cited keys missing from manuscript bibliography: {missing}')
    require(not unmatched, f'Unmatched manuscript bibliography records: {unmatched}')
    reverse = defaultdict(list)
    for key, match in matches.items(): reverse[match['id']].append(key)
    differences = []
    for key, fields in entries.items():
        p = by_id[matches[key]['id']]
        diffs = {}
        if normalize(fields.get('title', '')) != normalize(p['title']):
            diffs['title'] = {'manuscript': fields.get('title'), 'canonical': p['title']}
        if author_list(fields.get('author', '')) != [normalize(a) for a in p['authors']]:
            diffs['authors'] = {'manuscript': fields.get('author'), 'canonical': p['authors']}
        if fields.get('year') != str(p['year']):
            diffs['source_year'] = {'manuscript': fields.get('year'), 'canonical': p['year'],
                                    'note': 'First-public source year; a verified conference/journal year may legitimately differ.'}
        if p.get('arxiv_id') and not fields.get('eprint'):
            diffs['missing_eprint'] = {'manuscript': None, 'canonical': p['arxiv_id']}
        manuscript_urls = re.findall(r'https?://[^\s{}]+', fields.get('url', '') + ' ' + fields.get('howpublished', ''))
        if p['source_url'].rstrip('/') not in {u.rstrip('/') for u in manuscript_urls}:
            diffs['primary_url'] = {'manuscript': manuscript_urls, 'canonical': p['source_url']}
        if diffs:
            differences.append({'key': key, 'id': p['id'], 'cited': key in cited, 'differences': diffs})

    exported = []
    for p in papers:
        for key in sorted(reverse.get(p['id'], [p['citation_key']])):
            exported.append(dict(p, citation_key=key))
    export_keys = [p['citation_key'] for p in exported]
    require(len(export_keys) == len(set(export_keys)), 'BibTeX export key collision')
    require(cited <= set(export_keys), 'Export lost cited keys')
    cited_ids = {matches[k]['id'] for k in cited}
    stats = {'canonical_sources': len(papers), 'manuscript_bib_entries': len(entries),
             'cited_keys': len(cited), 'cited_sources': len(cited_ids),
             'uncited_bib_keys': len(entries.keys() - cited), 'unmatched_cited_keys': 0,
             'unmatched_bib_keys': 0, 'export_entries': len(exported),
             'metadata_difference_records': len(differences),
             'cited_metadata_difference_records': sum(d['cited'] for d in differences),
             'repo_sources_not_cited': len(by_id.keys() - cited_ids)}
    mapping = {'scope': 'main.tex and recursively loaded local inputs; identity alignment is separate from claim verification.',
               'main': main.name, 'input_sha256': {str(p.relative_to(main.parent)): h for p, h in inputs.items()},
               'canonical_sha256': hashlib.sha256((ROOT / 'data/papers.json').read_bytes()).hexdigest(),
               'external_tex_inputs': external, 'counts': stats,
               'sections': sections, 'citation_matches': matches,
               'uncited_bib_keys': sorted(entries.keys() - cited),
               'repo_sources_not_cited': sorted(by_id.keys() - cited_ids),
               'metadata_differences': differences}
    out = ['# 全稿文献对齐：main.tex → 统一主库', '',
           '[新版 repo](../../README.zh-CN.md) · [入库明细](ingestion/2026-12-01/README.md) · [兼容现稿引用键的 BibTeX](../../bibliography/overleaf.bib)', '',
           f'逐一读取 `main.tex` 实际加载的 Sec 1–10，以及其 `references.bib`。**{len(cited)} 个实际引用键全部匹配主库，未匹配 0 个**；对应 {len(cited_ids)} 条来源。书目文件共 {len(entries)} 个键，其中 {stats["uncited_bib_keys"]} 个当前正文未引用，也已匹配。', '',
           f'共享主库现有 **{len(papers)} 条来源**。Repo 中 {stats["repo_sources_not_cited"]} 条没有在当前正文引用；这是库与文章的用途差异，不算稿件漏引。', '',
           '仅修复并导出 repo 数据，没有修改 `main.tex`、章节文件或稿件 `references.bib`。身份匹配使用标识符、规范化题名、主链接及两条经核实的官方项目例外；不按引用键猜论文。', '',
           '## 必须区分的几项', '',
           '- `hunyuan2025world` 的 2507.21809 唯一指向 HunyuanWorld 1.0（2025）。现稿标题混写 1.0 / 2.0；HY-World 2.0 已单独收为 2604.14268（2026），需要两篇时应分别引用。',
           '- `worldlabs2025marble` 与 `odyssey2026odyssey2` 原来只给公司主页。已核对具体官方文章，日期分别为 2025-11-12、2025-10-27；保留现有键以兼容正文，键中的年份不代表书目年份。Odyssey-2 Max 是另一版本，未擅自替换。',
           '- Mundo 保留已有 `mundo` ID，补入 2611.37932 和正式题名。2026-10-23 项目公告与 2026-11-27 预印本日期分别记录。',
           '- Genie 4 使用官方发布文章的真实题名、署名与日期，标为项目资料；不当作公开架构论文。',
           '- 统一库的 `year` 指首次来源日期。会议／期刊年份可能不同；年份差异不直接判为错误，未核准的卷期、页码和 venue 不自动搬进统一导出。', '',
           '## 各章节覆盖', '',
           table(['输入文件 / 章节', '实际引用键', '唯一主库来源', '未匹配'],
                 [[f'`{path}` · {s["title"]}', len(s['citation_keys']), len({matches[k]['id'] for k in s['citation_keys']}), 0]
                  for path, s in sections.items() if path.startswith('sections/')]), '',
           '## 题录差异与待确认信息', '',
           f'共 **{len(differences)} 条书目记录**与统一导出有字段差异，其中 {stats["cited_metadata_difference_records"]} 条被当前正文引用。包括正式题名／作者更新、来源年份差异、补 arXiv ID 和具体主链接；不把全部差异统称为错误。完整前后值见 [机器可读对齐记录](../../data/tex-alignment.json)。', '',
           table(['现稿键', '来源', '差异字段', '当前正文'],
                 [[f'`{d["key"]}`', f'[{by_id[d["id"]].get("alias") or by_id[d["id"]]["title"]}]({by_id[d["id"]]["source_url"]})',
                   '、'.join(d['differences']), '已引用' if d['cited'] else '未引用'] for d in differences]), '',
           '## 共用一份文献库的方式', '',
           '- 唯一维护源：`data/papers.json`；中英文简介与章节用途分别在本库的本地化和组织视图中维护。',
           '- `papers.bib` 使用 repo 的稳定键；`bibliography/overleaf.bib` 从同一主库生成，保留现稿全部已有引用键，并提供其余主库来源。两者都不手工维护题录。',
           '- 采用前可对照本报告检查差异；本轮导出未替换 Overleaf 文件。Hunyuan 1.0/2.0 的正文引用范围仍需逐处决定，身份匹配不等于引用论据已验证。',
           '- 更新后运行 `python3 scripts/align_manuscript.py --main /path/to/overleaf-collab/main.tex`；追加 `--check` 检查生成结果和输入指纹。', '',
           '## 当前未引用的书目键', '',
           '、'.join(f'`{key}`' for key in sorted(entries.keys() - cited)), '',
           '此处检查实际加载的本地 TeX 文件，不执行 TeX 宏；当前章节没有额外条件化引用。TeX 发行版提供的 `glyphtounicode` 不属于研究文献输入。所有本地输入指纹保存在对齐记录中。', '']
    bib = bibliography({'papers': exported}).replace('% Generated from data/papers.json by scripts/build_catalog.py.',
        '% Generated from data/papers.json by scripts/align_manuscript.py; existing manuscript keys preserved.\n% Review export only: no manuscript files were modified.\n% HunyuanWorld 1.0 and HY-World 2.0 are distinct records; inspect citation scope in the manuscript.')
    return {ROOT / 'data/tex-alignment.json': json.dumps(mapping, ensure_ascii=False, indent=2)+'\n',
            ROOT / 'bibliography/overleaf.bib': bib,
            ROOT / 'docs/literature/tex-alignment.md': '\n'.join(out)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--main', required=True, type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = outputs(args.main.resolve())
    for path, content in result.items():
        if args.check:
            require(path.exists() and path.read_text() == content, f'Stale alignment output: {path}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8')
    counts = json.loads(result[ROOT / 'data/tex-alignment.json'])['counts']
    print(('Checked' if args.check else 'Generated') + ' full manuscript alignment: ' + json.dumps(counts))


if __name__ == '__main__':
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f'Manuscript alignment failed: {error}', file=sys.stderr)
        sys.exit(1)
