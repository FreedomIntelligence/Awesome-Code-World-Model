#!/usr/bin/env python3
"""Read a manuscript and sync citation locations into the reading view only."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def balanced(text, start):
    depth = 0
    for end in range(start, len(text)):
        if end and text[end - 1] == '\\':
            continue
        if text[end] == '{':
            depth += 1
        elif text[end] == '}':
            depth -= 1
            if depth == 0:
                return text[start + 1:end], end + 1
    raise ValueError('Unclosed BibTeX braces')


def bib_entries(text):
    entries = {}
    for match in re.finditer(r'@\w+\s*\{\s*([^,\s]+)\s*,', text):
        body, _ = balanced(text, text.index('{', match.start()))
        fields = {}
        pos = body.index(',') + 1
        while pos < len(body):
            field = re.search(r'(\w+)\s*=\s*', body[pos:])
            if not field:
                break
            start = pos + field.end()
            if body[start] == '{':
                value, pos = balanced(body, start)
            elif body[start] == '"':
                pos = body.index('"', start + 1) + 1
                value = body[start + 1:pos - 1]
            else:
                end = body.find(',', start)
                pos = len(body) if end == -1 else end + 1
                value = body[start:pos].rstrip(',').strip()
            fields[field[1].lower()] = value
        require(match[1] not in entries, f'Duplicate bibliography key: {match[1]}')
        entries[match[1]] = fields
    return entries


def normalized_title(value):
    return re.sub(r'[^a-z0-9]', '', value.lower())


def identifiers(value):
    return set(re.findall(r'(?<!\d)\d{4}\.\d{4,5}(?!\d)', value))


def match_sources(entries, papers):
    result = {}
    for key, fields in entries.items():
        source_fields = fields.get('url', '') + ' ' + fields.get('howpublished', '')
        source_urls = re.findall(r'https?://[^\s{}]+', source_fields)
        arxiv = identifiers(fields.get('eprint', '') + ' ' + source_fields)
        title = normalized_title(fields.get('title', ''))
        matches = []
        for paper in papers:
            signals = []
            paper_arxiv = identifiers(paper.get('arxiv_id', '') + ' ' + paper['id'] + ' ' + paper['source_url'])
            if arxiv & paper_arxiv:
                signals.append('arxiv_id')
            urls = [paper['source_url'], *paper.get('source_aliases', [])]
            if {u.rstrip('/') for u in source_urls} & {u.rstrip('/') for u in urls}:
                signals.append('source_url')
            if title and title == normalized_title(paper['title']):
                signals.append('normalized_title')
            if fields.get('doi') and fields['doi'].lower() == paper.get('doi', '').lower():
                signals.append('doi')
            if signals:
                matches.append({'id': paper['id'], 'signals': signals})
        require(len(matches) <= 1, f'Ambiguous source identity: {key}')
        result[key] = matches[0] if matches else {'id': None, 'signals': []}
    override_path = ROOT / 'data/manuscript-identity-overrides.json'
    if override_path.exists():
        by_id = {p['id']: p for p in papers}
        for key, override in json.loads(override_path.read_text())['overrides'].items():
            if key not in entries:
                continue
            require(override['id'] in by_id, f'Unknown override source: {key}')
            require(entries[key] == override['expected_fields'],
                    f'Manual identity needs rechecking after BibTeX change: {key}')
            require(result[key]['id'] in (None, override['id']), f'Conflicting identity override: {key}')
            result[key] = {'id': override['id'], 'signals': ['reviewed_primary_source_override'],
                           'evidence_url': override['evidence_url'], 'note': override['note']}
    return result


def citations(text):
    return sorted({key.strip() for m in re.finditer(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}', text)
                   for key in m[1].split(',') if key.strip()})


def assignment(text, matches):
    keys = citations(text)
    require(set(keys) <= matches.keys(), 'Citation key absent from manuscript bibliography')
    return {'citation_keys': keys,
            'ids': sorted({matches[key]['id'] for key in keys if matches[key]['id']}),
            'pending_keys': [key for key in keys if not matches[key]['id']]}


def snapshot(manuscript, view, papers):
    bib_path = manuscript / 'references.bib'
    entries = bib_entries(bib_path.read_text())
    matches = match_sources(entries, papers)
    inputs = {str(bib_path.relative_to(manuscript)): hashlib.sha256(bib_path.read_bytes()).hexdigest()}
    for section in view['paper_sections']:
        path = manuscript / section['tex_file']
        raw = path.read_text()
        text = re.sub(r'(?<!\\)%[^\n]*', '', raw)
        inputs[section['tex_file']] = hashlib.sha256(path.read_bytes()).hexdigest()
        title = re.search(r'\\section\{([^}]+)\}', text)
        require(title and title[1] == section['title_en'], f"Section title changed: {path.name}")
        subheads = list(re.finditer(r'\\subsection\{([^}]+)\}', text))
        require([m[1] for m in subheads] == [s['title_en'] for s in section['subsections']],
                f'Subsection structure changed: {path.name}; update the reading outline first')
        section.update(assignment(text, matches))
        for index, (sub, heading) in enumerate(zip(section['subsections'], subheads)):
            end = subheads[index + 1].start() if index + 1 < len(subheads) else len(text)
            body = text[heading.end():end]
            sub.update(assignment(body, matches))
            if sub.get('tiers'):
                paragraphs = list(re.finditer(r'\\paragraph\{Tier (B[1-4]): ([^}]+)\}', body))
                require(len(paragraphs) == len(sub['tiers']) == 4, 'Evaluation tiers changed')
                for i, (tier, paragraph) in enumerate(zip(sub['tiers'], paragraphs)):
                    require(paragraph[1] == tier['key'], 'Evaluation tier order changed')
                    last = paragraphs[i + 1].start() if i + 1 < len(paragraphs) else len(body)
                    prose = body[paragraph.end():last].split('\\begin{table}', 1)[0]
                    tier.update(assignment(prose, matches))
        sub_keys = {key for sub in section['subsections'] for key in sub['citation_keys']}
        section['intro_citation_keys'] = sorted(set(section['citation_keys']) - sub_keys)
    cited = {key for section in view['paper_sections'] for key in section['citation_keys']}
    view['manuscript_alignment'] = {
        'source': 'Programmatic_World_Models__A_Survey/overleaf-collab',
        'scope': 'Sec 2–7 citation locations; identity matches are not new primary-source reviews',
        'input_sha256': inputs,
        'citation_matches': {key: matches[key] for key in sorted(cited)},
    }
    return view


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manuscript', required=True, type=Path, help='Read-only path to overleaf-collab')
    parser.add_argument('--check', action='store_true', help='Check the snapshot without writing')
    args = parser.parse_args()
    path = ROOT / 'data/reading-view.json'
    before = json.loads(path.read_text())
    view = snapshot(args.manuscript, json.loads(path.read_text()), json.loads((ROOT / 'data/papers.json').read_text())['papers'])
    if args.check:
        require(view == before, 'Manuscript alignment snapshot is stale')
    else:
        path.write_text(json.dumps(view, ensure_ascii=False, indent=2) + '\n')
    matches = view['manuscript_alignment']['citation_matches']
    print(f"{'Checked' if args.check else 'Synced'} Sec 2–7: {len({m['id'] for m in matches.values() if m['id']})} library sources; "
          f"{sum(m['id'] is None for m in matches.values())} unresolved citation keys. Manuscript unchanged.")


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError) as exc:
        print(f'Alignment failed: {exc}', file=sys.stderr)
        raise SystemExit(1)
