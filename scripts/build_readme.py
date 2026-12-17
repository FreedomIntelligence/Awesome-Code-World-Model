#!/usr/bin/env python3
"""Render the canonical bilingual READMEs and literature guides.

Called by build_catalog.py, the single repository publication entry point.
"""
import json
from pathlib import Path
import re

from build_catalog import paper_table, replace_region, related_surveys, badge_row, load_survey_links


ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ('systems', 'components', 'benchmarks', 'related')
DEPTH = {'targeted_fulltext': '定向正文', 'abstract': '摘要', 'metadata': '元数据'}
def require(condition, message):
    if not condition:
        raise ValueError(message)


def cell(value):
    return str(value).replace('|', r'\|').replace('\n', ' ')


def anchor(source_id):
    return 'p-' + re.sub(r'[^a-z0-9_-]', '-', source_id.lower())


def profiles(view):
    return [p for category in CATEGORIES for p in view[category]]


def validate(catalogue, classification, view):
    papers = catalogue['papers']
    by_id = {p['id']: p for p in papers}
    require(len(by_id) == len(papers), 'Duplicate canonical source ID')
    require(len({anchor(i) for i in by_id}) == len(by_id), 'Source anchor collision')
    records = classification['records']
    require(len(records) == len(by_id), 'Legacy classification count differs from catalogue')
    require(len({p['id'] for p in records}) == len(records), 'Duplicate legacy classification ID')
    require({p['id'] for p in records} == set(by_id), 'Legacy classification coverage mismatch')
    require(view['status'] == 'active', 'Expected an active reading view')
    fields = {
        'systems': ['focus', 'acquisition', 'state', 'execution', 'rendering', 'feedback', 'runtime'],
        'components': ['focus', 'interface', 'boundary'],
        'benchmarks': ['target', 'question', 'boundary'],
        'related': ['role', 'focus', 'boundary'],
    }
    seen = set()
    for category in CATEGORIES:
        for p in view[category]:
            pid = p['id']
            require(pid in by_id, f'Unknown source ID: {pid}')
            require(pid not in seen, f'Duplicate profile ID: {pid}')
            seen.add(pid)
            for field in ['label', *fields[category]]:
                require(isinstance(p.get(field), str) and p[field].strip(), f'{pid}: missing {field}')
            require(p.get('sections'), f'{pid}: missing section uses')
            require(all(s in {f'{i:02}' for i in range(1, 11)} for s in p['sections']), f'{pid}: invalid section')
            require(p.get('evidence'), f'{pid}: missing evidence')
            for evidence in p['evidence']:
                require(evidence['url'].startswith('https://'), f'{pid}: invalid evidence URL')
                require(bool(evidence['location']), f'{pid}: missing evidence location')
                require(evidence['depth'] in DEPTH, f'{pid}: invalid review depth')
            require(not any(k in p for k in ['title', 'authors', 'year', 'source_url']),
                    f'{pid}: bibliographic metadata must stay in papers.json')
    for collection in view['reading_collections']:
        require(set(collection['ids']) <= seen, f"Unknown profile in {collection['title']}")
        require(len(set(collection['ids'])) == len(collection['ids']), 'Duplicate reading collection entry')
    sections = view['paper_sections']
    subsection_keys = {sub['key'] for section in sections for sub in section['subsections']}
    for supplement in view.get('research_supplements', []):
        require(supplement['subsection'] in subsection_keys, 'Unknown research subsection')
        require(len(supplement['ids']) == len(set(supplement['ids'])), 'Duplicate research source')
        require(set(supplement['ids']) <= by_id.keys(), 'Research supplement must use canonical IDs')
        require(supplement.get('reason_en') and supplement.get('reason_zh'), 'Missing research rationale')
    for pid, summaries in view.get('reviewed_summaries', {}).items():
        require(pid in by_id and summaries.get('en') and summaries.get('zh'), 'Invalid reviewed summary')
    require(set(view['repo_assignments']) == subsection_keys, 'Repository part coverage mismatch')
    for key, assignment in view['repo_assignments'].items():
        ids = assignment['ids'] + assignment['comparison_ids']
        require(len(ids) == len(set(ids)), f'{key}: duplicate repository placement')
        require(set(ids) <= by_id.keys(), f'{key}: unknown repository source')
    require(set(view['repo_evaluation_tiers']) == {'B1', 'B2', 'B3', 'B4'}, 'Repository evaluation tiers mismatch')
    require(set(view['repo_assignments']['7.1']['ids']) ==
            {pid for ids in view['repo_evaluation_tiers'].values() for pid in ids}, 'Repository evaluation coverage mismatch')
    require([s['id'] for s in sections] == ['02', '03', '04', '05', '06', '07'], 'Expected manuscript Sec 2–7')
    matches = view['manuscript_alignment']['citation_matches']
    for key, match in matches.items():
        require(match['id'] is None or match['id'] in by_id, f'{key}: unknown matched source')
        require(bool(match['signals']) == (match['id'] is not None), f'{key}: missing identity evidence')
    def assignment_check(item):
        keys = item['citation_keys']
        require(len(keys) == len(set(keys)) and set(keys) <= matches.keys(), 'Invalid citation keys')
        expected = {matches[key]['id'] for key in keys if matches[key]['id']}
        require(len(item['ids']) == len(set(item['ids'])) and set(item['ids']) == expected, 'Citation/source mismatch')
        require(set(item['pending_keys']) == {key for key in keys if matches[key]['id'] is None}, 'Pending citation mismatch')
    for section in sections:
        assignment_check(section)
        require(section['subsections'], 'Empty section outline')
        keys = set(section['intro_citation_keys'])
        for index, sub in enumerate(section['subsections'], 1):
            require(sub['key'] == f"{int(section['id'])}.{index}", 'Subsection number mismatch')
            require(all(sub.get(k) for k in ['title_en', 'title_zh', 'focus_en', 'focus_zh']), 'Missing subsection text')
            assignment_check(sub)
            require(set(sub['citation_keys']) <= set(section['citation_keys']), 'Subsection escapes parent')
            keys.update(sub['citation_keys'])
            if sub.get('tiers'):
                require([tier['key'] for tier in sub['tiers']] == ['B1', 'B2', 'B3', 'B4'], 'Invalid evaluation tiers')
                for tier in sub['tiers']:
                    assignment_check(tier)
                    require(set(tier['citation_keys']) <= set(sub['citation_keys']), 'Tier escapes parent')
        require(keys == set(section['citation_keys']), 'Section citation coverage mismatch')
    return by_id


def table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |', '|' + '|'.join('---' for _ in headers) + '|']
    lines += ['| ' + ' | '.join(cell(value) for value in row) + ' |' for row in rows]
    return '\n'.join(lines)


def document(lines):
    """Separate standalone HTML anchors from Markdown block headings."""
    result = []
    for line in lines:
        result.append(line)
        if re.fullmatch(r'<a id="[^"]+"></a>', line):
            result.append('')
    return '\n'.join(result)


def paper_link(profile, by_id, short=False):
    p = by_id[profile['id']]
    return f"[{profile['label'] if short else p['title']}]({p['source_url']})"


def evidence_link(profile, prefix):
    return f"[核查范围]({prefix}#{anchor(profile['id'])})"


def sorted_papers(papers):
    return sorted(papers, key=lambda p: (p.get('first_public_date') or p.get('available_by') or str(p['year']), p['id']), reverse=True)


def section_anchor(section):
    return 'papers-sec-' + section['id']


def subsection_anchor(subsection):
    return 'papers-sec-' + subsection['key'].replace('.', '-')


def mapped_ids(view):
    return {pid for section in view['paper_sections'] for pid in section['ids']}


def source_sections(view, pid):
    return [section for section in repo_sections(view) if pid in section['ids']]


def repo_sections(view):
    """Use the agreed outline, with independently curated repository placements."""
    sections = []
    for outline in view['paper_sections']:
        section = {key: outline[key] for key in ('id', 'title_en', 'title_zh', 'question_en', 'question_zh')}
        section['subsections'] = []
        for entry in outline['subsections']:
            sub = {key: entry[key] for key in ('key', 'title_en', 'title_zh', 'focus_en', 'focus_zh')}
            assignment = view['repo_assignments'][sub['key']]
            sub.update(ids=list(assignment['ids']), comparison_ids=list(assignment['comparison_ids']))
            if sub['key'] in view.get('repo_summary_notes', {}):
                for lang in ('en', 'zh'):
                    sub['focus_' + lang] = view['repo_summary_notes'][sub['key']][lang]
            if entry.get('tiers'):
                sub['tiers'] = [dict({key: tier[key] for key in ('key', 'title_en', 'title_zh')},
                                     ids=list(view['repo_evaluation_tiers'][tier['key']])) for tier in entry['tiers']]
            section['subsections'].append(sub)
        section['ids'] = sorted({pid for sub in section['subsections'] for pid in sub['ids'] + sub['comparison_ids']})
        sections.append(section)
    return sections


def repo_source_ids(view):
    return {pid for section in repo_sections(view) for pid in section['ids']}


def clean_legacy_summary(summary):
    """Omit the superseded index labels without editing the shared source record."""
    summary = summary.replace('L3 shared-dynamics system:', 'UniState:').replace('L3 共享动力学代表：', 'UniState：')
    summary = summary.replace('kept unlabeled in L0–L4 because internal state representation is undisclosed', 'its internal state representation is undisclosed')
    summary = summary.replace('因内部状态表征未公开，按综述 §3.2 严谨原则作为无标签外部对照', '内部状态表征未公开，作为实时操控的外部对照')
    summary = re.sub(r'\bL[0-4]\s+', '', summary)
    # Old summaries contain obsolete section numbers; current uses are given by the mapping.
    summary = re.sub(r'cited in §\d+(?:\.\d+)?\s*', '', summary)
    summary = re.sub(r'综述\s*§\d+(?:\.\d+)?(?:[–—-]§?\d+(?:\.\d+)?)?\s*', '', summary)
    summary = re.sub(r'§\d+(?:\.\d+)?(?:[–—-]§?\d+(?:\.\d+)?)?\s*', '', summary)
    summary = summary.replace('()', '').replace('（）', '').replace(' :', ':').replace(' .', '.')
    return re.sub(r'(?<=[\u3400-\u9fff]) +(?=[\u3400-\u9fff])', '', summary)


def render_readme(catalogue, view, by_id, classification, template, localized=None):
    zh = localized is not None
    def tr(en, cn):
        return cn if zh else en
    def field(obj, name):
        return obj[name + ('_zh' if zh else '_en')]
    def heading(aid, title, level=4):
        return ['', f'<a id="{aid}"></a>', '', '#' * level + ' ' + title, '']
    def rows(ids):
        overrides = view.get('reviewed_summaries', {})
        papers = [dict(by_id[pid], summary=overrides.get(pid, {}).get('en', clean_legacy_summary(by_id[pid]['summary']))) for pid in ids]
        local = None if not zh else dict(localized, summaries={pid: overrides.get(pid, {}).get('zh', clean_legacy_summary(localized['summaries'][pid])) for pid in ids})
        return paper_table(sorted_papers(papers), local)
    sections = repo_sections(view)
    navigation = [
        tr('[Full library](docs/literature/library.md) · [Mechanism matrix](docs/literature/code-wm-matrix.md) · [Repository review](docs/literature/repo-check.md) · [Manuscript alignment](docs/literature/tex-alignment.md) · [LLM summary (`llms.txt`)](llms.txt) · [Full LLM dossier](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt)',
           '[全量文献库](docs/literature/library.md) · [机制矩阵](docs/literature/code-wm-matrix.md) · [Repo 条目与各 part 核查](docs/literature/repo-check.md) · [稿件文献对齐](docs/literature/tex-alignment.md) · [LLM 摘要 (`llms.txt`)](llms.txt) · [完整 LLM 文献包](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt)'), '',
        tr('| Repository Part | Focus | Core Question | Sources |', '| Repo Part | 组织重点 | 核心问题 | 来源数 |'), '|---|---|---|---:|',
    ]
    focus = [tr('Three-stage overview', '三阶段总览'), tr('State substrates', '状态载体'), tr('Execution & authority', '执行与状态决定权'), tr('Conditioning & appearance', '条件接口与外观'), tr('Feedback, editing & steering', '反馈、编辑与操控'), tr('B1–B4 evaluation', 'B1–B4 评测体系')]
    for section, label in zip(sections, focus):
        title = f"Sec {int(section['id'])} · {field(section, 'title')}"
        navigation.append(f"| **[{title}](#{section_anchor(section)})** | {label} | {cell(field(section, 'question'))} | **{len(section['ids'])}** |")
    navigation += ['', tr('The agreed Sec 2–7 outline is retained. Repository entries are organized by their actual contributions; comparisons are labeled separately. Counts are unique within each part and include its comparisons.',
                         '保留已确认的 Sec 2–7 标题与四个技术主体；repo 条目按实际贡献组织，对照来源单列。各 part 内按来源去重，数量包含其对照文献。')]
    framework = [
        '### ' + tr('Survey Framework: Three-Stage Allocation, Two-Timescale Contract & Evaluation', '综述核心框架：三阶段职责划分、双时间尺度契约与评测通道'), '',
        tr('**What is a Code World Model (CWM)?** Within **Programmable World Models**, Code World Models (Stage 2—e.g., CWM, PWM, BoxWorld, State World Models, Oneira, WorldRuler, Matrix-Game 4.0) execute explicit programs, typed state tables, or 3D proxy engines authoritatively before conditional neural rendering. Sec 2 formalizes the two-timescale operational contract (`s̃_{t+1} ~ F_{k(t)}(s_t, a_t)` → `c_{t+1} = Π(s̃_{t+1}, v_{t+1})` → `o_{t+1} = R_θ(c_{t+1}, h_t, r_t)` → `s_{t+1} = Γ(s̃_{t+1}, Φ(o_{t+1}); F_{k(t)})`, with outer slow rule revision `M`).',
           '**什么是代码世界模型（Code World Model, CWM）？** 在**可编程世界模型（Programmable World Models）**谱系下，代码世界模型（Stage 2，如 CWM、PWM、BoxWorld、State World Models、Oneira、WorldRuler、Matrix-Game 4.0）在生成式神经渲染之前先由可执行程序、类型化状态表或 3D 代理引擎权威计算世界状态转移。Sec 2 形式化了双时间尺度操作契约（`s̃_{t+1} ~ F_{k(t)}(s_t, a_t)` → `c_{t+1} = Π(s̃_{t+1}, v_{t+1})` → `o_{t+1} = R_θ(c_{t+1}, h_t, r_t)` → `s_{t+1} = Γ(s̃_{t+1}, Φ(o_{t+1}); F_{k(t)})`，配合外层慢速规则修订 `M`）。'), '',
        table([tr('Stage', '阶段'), tr('State &amp; Dynamics Allocation', '状态与动力学职责'), tr('Primary Bottleneck', '核心瓶颈')], [
            ['**Stage 1 · Implicit Neural**', tr('Frame history / latents; implicit backbone transitions (e.g., Genie 4, DreamDojo, GameNGen)', '帧历史或潜变量；隐式主干网络承担转移（如 Genie 4、DreamDojo、GameNGen）'), tr('Off-screen evolution &amp; non-editable entity state (82.5% → 19.4% consistency drop on WBench-Long)', '视野外持续演化与实体状态不可直接编辑（WBench-Long 长时一致性 82.5% → 19.4%）')],
            ['**Stage 2 · Code WMs (Focus)**', tr('Executable code / proxies; deterministic program or engine rules (e.g., CWM, PWM, State World Models, WorldRuler, Matrix-Game 4.0)', '可执行代码或几何代理；程序/引擎确定性执行规则（如 CWM、PWM、State World Models、WorldRuler、Matrix-Game 4.0）'), tr('Automated authoring brittleness &amp; proxy appearance leakage (raises rule compliance 32% → 92% on WorldState-Bench)', '代码自动编写脆弱性与白模外观泄漏（WorldState-Bench 反事实规则遵循率 32% → 92%）')],
            ['**Stage 3 · Learnable (Outlook)**', tr('Shared explicit 3D/4D or entity state; learned dynamics + online calibration (e.g., PlayGen2, MASS, UniState, PointWorld, PRIO)', '共享显式 3D/4D 或实体状态；学习型动力学与在线校准修订（如 PlayGen2、MASS、UniState、PointWorld、PRIO）'), tr('Unified closed-loop state authority across open worlds', '开放世界下端到端统一的闭环状态权威机制')],
        ]), '',
        tr('Stage 3 frames a forward-looking architectural horizon rather than a single completed open-world system; individual prototypes demonstrate specific pillars.',
           'Stage 3 代表面向未来的架构远景与前沿组件突破，而非单一已完全闭环的开放世界成品系统。'), '',
        table([tr('Technical section', '技术主体'), tr('Key interfaces &amp; comparisons', '核心接口与比较维度')], [
            ['Sec 3 · World State Substrates', tr('Explicit schemas &amp; proxies, native 3D/4D spatial substrates, commitment granularity, off-screen persistence', '显式状态表与白模代理、原生 3D/4D 空间载体、承诺粒度与视野外持久性')],
            ['Sec 4 · World Dynamics and Control', tr('Program/engine execution, learned 3D/4D dynamics, MLLM controllers, authoritative state ownership', '程序/引擎执行、学习型 3D/4D 动力学、MLLM 控制与状态冲突权威归属')],
            ['Sec 5 · Generative Neural Rendering', tr('Conditioning interfaces `Π`, 3D appearance memory `r_t`, causal streaming routes, proxy leakage invariance', '条件投影接口 `Π`、3D 外观记忆 `r_t`、因果流式训练与抗代理泄漏不变性')],
            ['Sec 6 · Closing the Loop', tr('Observation writeback gating `Γ`, localized editing &amp; save/load consistency, live two-timescale steering `M`', '观测回写门控 `Γ`、局部世界编辑与存取档一致性、双时间尺度实时操控 `M`')],
        ]), '',
        tr('Sec 7 audits benchmarks across **three evidence channels**—**Channel 1** Observation Frames (`o_t`), **Channel 2** Runtime / Edit / Writeback Checks (`s_t, F_k, Γ, M`), and **Channel 3** Closed-Loop Policy &amp; External Trials (`π`)—paired with a **fault-attribution rule** and a **6-item minimal cross-stage reporting checklist** (catalogued below under facets **B1–B4**).',
           'Sec 7 按**三类证据通道**审视基准——**Channel 1** 观测帧（`o_t`）、**Channel 2** 运行时/编辑/回写检验（`s_t, F_k, Γ, M`）与 **Channel 3** 闭环策略与外部实测（`π`），配合**层间故障归因法则**与**六项跨阶段最小汇报清单**（下方目录沿用 **B1–B4** 分面索引）。'), '',
        tr('Detailed comparisons: [Code WM mechanism matrix](docs/literature/code-wm-matrix.md) · Machine-readable data: [`data/papers.json`](data/papers.json), [`papers.bib`](papers.bib), [`llms.txt`](llms.txt), [Full `llms-full.txt`](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt) · Coverage review: [repository review](docs/literature/repo-check.md).',
           '详细比较见 [Code WM 机制矩阵](docs/literature/code-wm-matrix.md) · 机器可读数据：[`data/papers.json`](data/papers.json)、[`papers.bib`](papers.bib)、[`llms.txt`](llms.txt)、[完整 `llms-full.txt`](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt) · 覆盖与核查见[Repo 核查](docs/literature/repo-check.md)。'),
    ]
    lines = [tr(f"**{len(by_id)} library sources** · updated through **{catalogue['literature_cutoff']}** · **{len(repo_source_ids(view))}** sources organized into the repository parts. [Full library](docs/literature/library.md).",
                f"**{len(by_id)} 条主库来源** · 截止 **{catalogue['literature_cutoff']}** · **{len(repo_source_ids(view))} 条**按贡献进入各 part。其余来源继续保留，见[全量索引](docs/literature/library.md)。"), '',
             tr('The repository list includes systems, components, benchmarks, and clearly marked comparisons. Per-entry checks and pending bibliographic updates are in the [repository review](docs/literature/repo-check.md).',
                '目录收录系统、组件、基准，并明确标注机制或范围对照。逐条检查及待处理的题录更新见[Repo 核查](docs/literature/repo-check.md)。')]
    for section in sections:
        lines += heading(section_anchor(section), f"Sec {int(section['id'])} · {field(section, 'title')}", 3)
        lines += ['*' + field(section, 'question') + '*', '',
                  ' · '.join(f"[{sub['key']} {field(sub, 'title')}](#{subsection_anchor(sub)})" for sub in section['subsections']), '']
        for sub in section['subsections']:
            lines += heading(subsection_anchor(sub), f"{sub['key']} · {field(sub, 'title')}")
            lines += ['*' + field(sub, 'focus') + '*', '']
            if sub.get('tiers'):
                for tier in sub['tiers']:
                    lines += ['##### ' + tier['key'] + ' · ' + field(tier, 'title'), '', *rows(tier['ids']), '']
            elif sub['ids']:
                lines += rows(sub['ids']) + ['']
            if sub['comparison_ids']:
                lines += ['<details>', '<summary>' + tr('Mechanism, evaluation, and scope comparisons', '机制、评测与范围对照') + '</summary>', '',
                          *rows(sub['comparison_ids']), '', '</details>', '']
        lines += [tr('[↑ Back to overview](#contents)', '[↑ 返回总览](#contents)')]

    survey_ids = {record['id'] for record in classification['records'] if record.get('unassigned_group') == 'survey'}
    retained = set(by_id) - repo_source_ids(view) - survey_ids
    lines += heading('papers-retained', tr('Retained Sources and Further Reading', '保留来源与后续补查'), 3)
    lines += [tr('Additional sources remain available for background and further review. Related surveys remain in the section below; no source is removed from the library.',
                 '其他来源继续保留为背景和后续补查材料，相关综述仍列在下一栏目；不删主库条目。'), '',
              '<details>', '<summary>' + tr(f'{len(retained)} retained sources', f'{len(retained)} 条保留来源') + '</summary>', '', *rows(retained), '', '</details>', '',
              tr('[Full library and section uses](docs/literature/library.md) · [Maintenance](docs/literature/maintenance.md)', '[全量书目与章节用途](docs/literature/library.md) · [维护说明](docs/literature/maintenance.md)')]
    related_data = dict(catalogue,
                        unassigned_groups={r['id']: r['unassigned_group'] for r in classification['records'] if r.get('unassigned_group')},
                        comparisons={r['id']: (r['comparison'], r['comparison_zh']) for r in classification['records'] if r.get('comparison')})
    result = replace_region(template, 'RELATED', related_surveys(related_data, localized))
    result = replace_region(result, 'BADGES', badge_row(catalogue, load_survey_links()))
    result = replace_region(result, 'NAVIGATION', '\n'.join(navigation))
    if '<!-- FRAMEWORK:BEGIN -->' in result and '<!-- FRAMEWORK:END -->' in result:
        result = replace_region(result, 'FRAMEWORK', '\n'.join(framework))
    else:
        start = result.index('<details>', result.index('<!-- NAVIGATION:END -->'))
        end = result.index('</details>', start) + len('</details>')
        result = result[:start] + '<!-- FRAMEWORK:BEGIN -->\n\n' + '\n'.join(framework) + '\n\n<!-- FRAMEWORK:END -->' + result[end:]
    result = replace_region(result, 'CATALOG', '\n'.join(lines))
    # Update the survey description in its existing cell, without changing the shell.
    result = result.replace('L0–L4 transition paradigm taxonomy, observation contracts, evaluation obligations, and curated literature.',
                            'Three-stage evolution; state, dynamics, rendering, and closed-loop mechanisms; evaluation and shared literature.')
    result = result.replace('L0–L4 转移范式谱系、观测契约、评测义务与动态文献库。',
                            '三阶段演化；状态、动力学、渲染与闭环机制；评测与共享文献库。')
    # Preserve the related-survey layout while replacing the superseded self-description.
    a = result.index('<!-- RELATED:BEGIN -->'); b = result.index('<!-- RELATED:END -->', a)
    related = result[a:b]
    details = related.index('<details>')
    related = '<!-- RELATED:BEGIN -->\n\n' + tr(
        'This survey centers on **Code World Models**, with a three-stage overview and four technical sections on state substrates, dynamics and control, generative rendering, and closing the loop. Adjacent models and components provide comparisons at the relevant layer.',
        '本综述以 **Code World Models** 为重点，通过三阶段总览和状态载体、动力学与控制、生成式渲染、闭环四个技术主体组织文献；相关模型与组件在对应环节提供对照。') + '\n\n' + related[details:]
    related = related.replace('—spanning state-only dynamics (01), proxy+renderer worlds (02) and full 3D engine code (03)—and uses L0–L4 to separate upstream state ownership.', ' and compares state, dynamics, rendering, and feedback across the technical sections.')
    related = related.replace('覆盖纯状态动力学（01）、白模加生成式渲染（02）与完整三维世界构建（03），并用 L0–L4 拆解上游状态决定权。', '按状态、动力学、渲染与闭环展开机制比较。')
    related = related.replace('across L0–L4 transition authority and rendering contracts.', 'with separate treatment of state authority and rendering interfaces.')
    related = related.replace('及其 L0–L4 决定权与渲染契约。', '，并分别考察状态决定权与渲染接口。')
    related = related.replace('and only methods where code is the world substrate are included.', 'with adjacent systems retained as mechanism comparisons.')
    related = related.replace('只收录以代码为世界载体的方法。', '相关系统作为机制对照纳入相应章节。')
    related = related.replace('Here such models sit alongside Python transition programs, physical residuals, generatively rendered code worlds and 3D world programs.', 'Here planning formalization provides background; the technical focus is visual, interactive code worlds organized by state, dynamics, rendering, and feedback.')
    related = related.replace('本综述将其与 Python 转移程序、物理残差、生成式渲染的代码世界和 3D 世界程序放在同一框架下。', '本综述将规划形式化作为背景，技术主体聚焦视觉交互代码世界的状态、动力学、渲染与闭环。')
    related_lines = related.splitlines()
    for pid, summaries in view.get('reviewed_summaries', {}).items():
        for index, line in enumerate(related_lines):
            if line.startswith('|') and by_id[pid]['source_url'] in line:
                cells = line.split('|')
                require(len(cells) == 6, 'Expected four-column related-survey row')
                cells[3] = ' ' + cell(summaries['zh' if zh else 'en']) + ' '
                related_lines[index] = '|'.join(cells)
    related = '\n'.join(related_lines) + '\n'
    result = result[:a] + related + result[b:]
    return result


def render_matrix(view, by_id):
    systems = view['systems']
    out = ['# Code WM 机制矩阵', '', '[返回文献目录](../../README.zh-CN.md)', '',
           '按 Repo 的四个技术 part 展开六个已有比较样例；完整收录以README目录为准。“待查”表示尚未核准该字段，不表示系统不支持。定向正文阅读范围见文末，尚未复现实验。', '']
    for sid, title, headers, fields in [
        ('03', 'World State Substrates', ['系统', '持久状态'], ['state']),
        ('04', 'World Dynamics and Control', ['系统', '程序获取', '执行机制'], ['acquisition', 'execution']),
        ('05', 'Generative Neural Rendering', ['系统', '渲染接口'], ['rendering']),
        ('06', 'Closing the Loop', ['系统', '反馈或编辑', '运行条件'], ['feedback', 'runtime']),
    ]:
        out += [f'## Sec {int(sid)} · {title}', '', table(headers, [[paper_link(p, by_id, True)] + [p[f] for f in fields] for p in systems]), '']
    out += ['感知注册、外观记忆和规则变更按变量与接受条件分别比较。机制矩阵是已有样例，不作为repo完整收录清单。', '',
            '<a id="evidence"></a>', '## 来源核查范围', '', '以下列出当前repo位置与已读证据。目录位置不代替原文核查深度。', '']
    for p in profiles(view):
        used = source_sections(view, p['id'])
        links = '、'.join(f"[Sec {int(s['id'])}](../../README.zh-CN.md#{section_anchor(s)})" for s in used)
        out += [f'<a id="{anchor(p["id"])}"></a>', f'### {p["label"]}', '', paper_link(p, by_id), '',
                'Repo 目录位置：' + (links if links else '保留来源，尚未归入技术part') + '。', '']
        for evidence in p['evidence']:
            out.append(f"- [{evidence['location']}]({evidence['url']}) · {DEPTH[evidence['depth']]}")
        if p.get('boundary'):
            out += ['', p['boundary']]
        out.append('')
    return document(out)


def render_library(catalogue, view, audit_records):
    assigned = repo_source_ids(view)
    out = ['# 共享文献库索引', '', '[返回文献目录](../../README.zh-CN.md) · [完整题录](../catalogue.md)', '',
           f"完整保留主库 **{len(catalogue['papers'])} 条来源**，收录截止 {catalogue['literature_cutoff']}。本表每条书目只列一次；README 可按不同章节用途重复展示。", '',
           f'其中 {len(assigned)} 条按实际贡献进入repo各part（含明确标注的对照）；其余继续保留。题名、年份与主链接来自同一份主库。', '',
           '[Repo各part中的来源](#mapped) · [保留来源与补查队列](#retained) · [Repo核查结果](repo-check.md)', '']
    out += ['下表阅读范围来自[原264条核查台账](audit/2026-12-01/paper-ledger.md)和[新增32条入库核查](ingestion/2026-12-01/README.md)及[远端增量核查](promotion.md)，不把题录匹配或摘句初筛当作全文核准。', '']
    for key, title, predicate in [('mapped', 'Repo各part中的来源', lambda p: p['id'] in assigned), ('retained', '保留来源与补查队列', lambda p: p['id'] not in assigned)]:
        papers = [p for p in catalogue['papers'] if predicate(p)]
        out += [f'<a id="{key}"></a>', f'## {title}（{len(papers)}）', '']
        rows = []
        for p in sorted_papers(papers):
            source = f'<a id="{anchor(p["id"])}"></a>[{p["title"]}]({p["source_url"]})'
            sections = source_sections(view, p['id'])
            usage = '、'.join(f"[Sec {int(s['id'])}](../../README.zh-CN.md#{section_anchor(s)})" for s in sections) or '保留来源／相关综述'
            record = audit_records[p['id']]
            depth = {'abstract_reviewed': '完整摘要', 'targeted_fulltext_reviewed': '定向正文',
                     'abstract_excerpt_screened': '摘要摘句初筛', 'official_project_reviewed': '官方项目页'}[record['content_check']]
            review = f'[{depth}]({record["ledger"]}#{anchor(p["id"])})'
            rows.append([p['year'], source, usage, review])
        out += [table(['年份', '来源', 'Repo位置', '阅读范围'], rows), '', '[返回顶部](#共享文献库索引)', '']
    return document(out)


def render_alignment(view, by_id):
    matches = view['manuscript_alignment']['citation_matches']
    pending = {key for key, value in matches.items() if value['id'] is None}
    out = ['# 稿件章节与文献库对齐', '', '[返回文献目录](../../README.zh-CN.md) · [全稿与书目对齐](tex-alignment.md) · [逐节阅读进度](reading-guide.md)', '',
           f'本表按现稿 Sec 2–7 的实际引用位置生成：{len(mapped_ids(view))} 条主库来源已关联，{len(pending)} 个引用键尚未关联到主库。', '',
           '身份匹配使用 arXiv ID、URL、DOI 或规范化题名；引用键本身不作为身份依据。未匹配项保留引用键，不把稿件书目另存为第二份主库。本表用于检查章节覆盖，不证明稿件中的机制或实验结论已核实。', '']
    for section in view['paper_sections']:
        out += [f'<a id="sec-{int(section["id"])}"></a>', f"## Sec {int(section['id'])} · {section['title_en']}", '', f"对应稿件：`{section['tex_file']}`。", '']
        rows = []
        for sub in section['subsections']:
            links = '、'.join(f"[{by_id[pid].get('alias') or by_id[pid]['title']}](library.md#{anchor(pid)})" for pid in sub['ids']) or '无独立主库引用'
            unresolved = '、'.join('`' + key + '`' for key in sub['pending_keys']) or '无'
            rows.append([sub['key'] + ' ' + sub['title_en'], links, unresolved])
        out += [table(['现稿小节', '已关联来源', '待主库对齐的引用键'], rows), '']
    out += ['## 输入与更新', '', '映射使用的文件指纹保存在 `data/reading-view.json` 的 `manuscript_alignment.input_sha256`。当稿件标题或小节结构改变时，同步脚本会停止，要求先更新组织视图；不静默沿用旧标题。', '',
            '同步只读稿件，并更新来源 ID 与引用位置，不修改 TeX、稿件 BibTeX 或主库。操作见[维护说明](maintenance.md)。', '']
    return document(out)


def render_repo_review(catalogue, view, by_id, audit_records):
    sections = repo_sections(view)
    assigned = repo_source_ids(view)
    out = ['# Repo条目与各Part核查', '', f'[中文版目录](../../README.zh-CN.md) · [英文目录](../../README.md) · [{len(by_id)}条索引](library.md) · [全稿文献对齐](tex-alignment.md)', '',
           '**核查对象是repo的文献条目和分组。** 检查题名/作者/年份/链接、简介是否准确、放在哪个part、各part还缺什么；不把文章中的数字或论证问题计作repo条目错误。', '',
           f'本版保留原README大版式、已确认的四个技术主体和Sec2–7标题。**{len(assigned)}条来源**按贡献进入各part，另有**{len(by_id)-len(assigned)}条**继续保留（含相关综述）。来源可以跨part出现，主库共{len(by_id)}条。', '',
           '目录位置现在由`repo_assignments`维护，不再从稿件引用位置复制。`paper_sections`中的引用快照仅供独立对齐文档使用。', '',
           '## 各Part已落实的内容', '']
    changes = {
        '02': '程序动力学、GUI和代码策略放入明确的范围对照；控制/执行架构例子进入2.3。',
        '03': 'INC、MASS、EdenLive移出原生3D/4D方法表；补可执行场景、对象ID与外观记忆。',
        '04': 'CWM2归渲染贡献；补代码构建、轨迹归纳、物理引擎扩展；typed-state/混合物理单列对照。',
        '05': '补Paintress、M2R、Proxy2World、DemoFoundry等；VideoCoCo按代码→draft→video归入；Motion Prompting放条件接口。',
        '06': '移除INC的3D编辑用法及CWM2的状态回写用法；补场景编辑、版本恢复、外观写入；非实时streaming单列。',
        '07': '增加构建/编辑、真实目标渲染、记忆/因果以及下游效用评测，系统内部基准也有对应入口。',
    }
    out += [table(['Repo Part', '去重来源数（含对照）', '已落实的目录变化'],
                  [[f"[Sec {int(s['id'])} · {s['title_zh']}](../../README.zh-CN.md#{section_anchor(s)})", len(s['ids']), changes[s['id']]] for s in sections]), '',
            '## 归类和简介修正的证据', '',
            table(['条目', 'Repo中的处理', '依据/边界'], [
                ['INC', '移到2.1的GUI范围对照；不再放3.2/6.2的空间世界方法表', '[官方原文§5.3](https://arxiv.org/html/2611.32811v1)：记忆移植实验属于桌面/GUI环境'],
                ['MASS', '保留typed-state、共享状态决定权；在3D动力学部分只作对照', '[原文§6–8](https://arxiv.org/html/2608.06257v1)：不能由多人状态实验推断通用连续3D物理'],
                ['WorldWeave', '放几何持久性，简介明确静态几何边界', '[原文限制](https://arxiv.org/html/2609.34221v1)：当前动态交互能力不能由静态地图推出'],
                ['CWM2 / Invoker-Render', '保留5.1–5.3渲染用途，移出程序获取/运行时写回表', '[摘要](https://arxiv.org/abs/2611.22925)：主要新贡献为Invoker-Render与ProForcing'],
                ['EdenLive', '放渲染、运行系统和执行架构；不作原生3D状态方法', '[官方README](https://github.com/VAST-AI-Research/EdenLive)：上游程序维护状态，EdenLive负责生成渲染'],
                ['Coda-DaVinci', '简介同时说明分析实验和任务自适应agent框架', '[摘要](https://arxiv.org/abs/2611.26595)：不只是一篇proxy粒度分析'],
                ['Streaming CWM', '保留流式实现，作为非实时对照', '[官方README](https://github.com/TingtingLiao/streaming-code-world-model)：0.71秒chunk需单H200计算5.1秒'],
                ['Genie4 / GenRender', '产品与相关综述身份保持明确，简介避免未披露架构/易过时计数', '[Genie4官方发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) · [GenRender官方页](https://genrender-hub.github.io/)'],
            ]), '',
            '此前8条中英文简介修正已写回统一主库与中文本地化。GameLogicBench的52.78%口径此前指出的是稿件问题；不能据此说repo原简介也写错了。', '',
            '## 已在主库、此前各Part覆盖不足的代表', '',
            table(['Part', '现在直接纳入的代表及用途'], [
                ['状态', 'SceneCode / NeoWorld-3 / SemProxy：可执行结构与构建接口；Paintress / M2R：外观持久性'],
                ['动力学与控制', 'Code as Worlds / ChronoAgentic / Code2Worlds / VideoCoCo：程序构建；EMPIRIC：已有物理引擎的机制扩展'],
                ['渲染', 'Paintress / M2R：记忆；Proxy2World：训练与结构控制；DemoFoundry：仿真数据渲染；SimPWM：proxy服从'],
                ['闭环', 'Code4Scene / 3DCodeEdit / BlenderFORGE：编辑；CityCode / WorldStream：版本/持久状态；StreamRender-H3：运行时'],
                ['评测', 'RenderBench / VibePrevisBench / SceneMemBench / StrideWorld / WorldProbe；PWM / BoxWorld / Oneira / WorldRuler内部基准入口'],
            ]), '',
            '## 本轮已入库的代表', '',
            '此前30条候选已入库，另补全稿对齐发现的Sora技术报告和3D Scene Generation综述，共新增32条。以下条目已进入对应part；完整列表和证据见[入库明细](ingestion/2026-12-01/README.md)。', '',
            table(['来源', 'Repo应补到哪里', '具体补足什么'], [
                ['[MemoRenderer](https://arxiv.org/abs/2611.37359)', '5.1 / B3', '几何对应外观记忆、CodeMemBench'],
                ['[World Editing](https://arxiv.org/abs/2610.02331)', '6.2 / B1', '规则/机制编辑、保持性与行为验证'],
                ['[NeuralSRender](https://arxiv.org/abs/2610.29200)', '5.1 / 5.2', 'G-buffer引导、合成到真实的训练'],
                ['[SWAM](https://arxiv.org/abs/2611.30042)', '3.3 / 4.2', '独立于生成帧的3D角色状态演化'],
                ['[Marionette](https://arxiv.org/abs/2608.14530)', '4.2 / 5.1', '3D骨架状态→graphics桥→外观'],
                ['[PRIO](https://arxiv.org/abs/2611.25500)', '3.2 / 4.2', '学习配置空间与物理执行的组合'],
                ['[AgiWorld](https://arxiv.org/abs/2611.02341)', '4.3 / 6.1', 'agent、共享空间记忆与生成闭环'],
                ['[WM^MLLM](https://arxiv.org/abs/2611.24193)', '4.3 / 6.2', '全景revision、局部编辑提交与验证'],
                ['[WBench](https://arxiv.org/abs/2605.25874) / [WorldRoamBench](https://arxiv.org/abs/2606.31672)', '评测', '多轮控制与长时探索，补评测覆盖'],
            ]), '',
            '组件、基准、产品资料与范式对照分别标注；入库不代表全部属于Code WM核心系统。旧[候选队列](audit/2026-12-01/candidate-sources.md)保留为入库前的历史快照。', '',
            '## 题录与链接检查的实际状态', '',
            '原264条身份核查发现的22条题录差异已写回主库，具体字段前后值见[本轮修订记录](ingestion/2026-12-01/changes.json)。同轮合并简介修正，共更新27条已有记录；Mundo继续沿用原ID。与现稿的21条书目字段差异另列在[全稿对齐报告](tex-alignment.md)。', '',
            '链接检查区分来源身份和页面可访问性：一些CVF/ACM页面被工具403拦截，已用同一论文的arXiv或出版商注册记录替代核查；不能把403说成错链，也未验证每个PDF或代码仓库都可下载运行。', '',
            '原264条内容核查：81条完整摘要、12条定向正文、6条官方项目页、165条摘要摘句初筛。新增32条：27条完整摘要、2条定向正文、3条官方报告／项目页。另保留远端新增MeshAxiom的摘要核查，合计297条。审计保留各自日期和阅读边界，不宣称全部完成全文验证。', '',
            '## 每个小Part的收录数', '',
            table(['小Part', '主体条目', '单列对照'], [[f"{sub['key']} {sub['title_zh']}", len(sub['ids']), len(sub['comparison_ids'])] for s in sections for sub in s['subsections']]), '',
            '正式中英文README已统一采用本轮组织，不再保留预览入口。保留远端门户迁移与MeshAxiom更新；TeX未修改。详见[正式版切换记录](promotion.md)。']
    return document(out)


def render_llms_txt(catalogue, view, by_id):
    sections = repo_sections(view)
    total = len(by_id)
    organized = len(repo_source_ids(view))
    cutoff = catalogue['literature_cutoff']
    updated = catalogue['updated_on']
    site = 'https://freedomintelligence.github.io/Awesome-Code-World-Model'
    repo = 'https://github.com/FreedomIntelligence/Awesome-Code-World-Model'
    raw = 'https://raw.githubusercontent.com/FreedomIntelligence/Awesome-Code-World-Model/main'
    part_lines = [
        f"- **Sec {int(s['id'])} · {s['title_en']} ({len(s['ids'])} sources)**: {s['question_en']}"
        for s in sections
    ]
    return f"""# Awesome Code World Models — Toward Programmable World Models: State, Dynamics, and Rendering Beyond Video Generation

> Open research survey, {total}-source interactive literature atlas ({organized} mapped across Sec 2–7, cutoff {cutoff}), benchmarks, and curated bibliography on Code World Models and Programmable World Models.

## Canonical URLs & Machine-Readable Endpoints

- Project Page: {site}/
- Interactive Survey & Atlas ({total} Sources): {site}/survey/
- Complete LLM-Ready Dossier (30-System Matrix + All {total} Papers): {site}/llms-full.txt
- GitHub Repository: {repo}
- Raw Papers JSON ({total} records): {raw}/data/papers.json
- Complete BibTeX Library: {raw}/papers.bib
- Code WM Mechanism Matrix: {raw}/docs/literature/code-wm-matrix.md
- Last Updated: {updated} (Literature Cutoff: {cutoff})
- Participating Institutions: CUHK-Shenzhen; SLAI; Nanjing University; MBZUAI; McGill University; HKUST; UCL.

## Definition

Programmable world models are interactive visual simulators that make selected world state variables, spatial structures, and transition mechanisms explicit so that running worlds can be inspected, queried, and modified—while delegating photorealistic visual appearance and fine-scale motion to generative neural renderers.

Within this space, **Code World Models (CWMs)** (e.g., CWM, PWM, BoxWorld, State World Models, Oneira, WorldRuler, Matrix-Game 4.0) execute agent-authored programs or lightweight 3D proxy engines ahead of conditional neural rendering.

## Core Empirical Anchors

- **{total} curated sources** ({organized} mapped across Sec 2–7 repository parts, updated through {cutoff}).
- **32% to 92% counterfactual pair compliance** on WorldState-Bench when pairing deterministic execution with explicit backend state versus prompted video backbones.
- **82.52% to 19.39% long-horizon consistency drop** between 2-minute and 10-minute exploration on WBench-Long.
- **−50.3 percentage-point drop** from perceptual restoration to functional rule recovery across save-and-load on WorldRuler.

## Two-Timescale Operational Contract (Sec 2.3)

1. Fast transition dynamics: `\\tilde{{s}}_{{t+1}} ~ F_{{k(t)}}(s_t, a_t)`
2. Viewpoint projection: `c_{{t+1}} = \\Pi(\\tilde{{s}}_{{t+1}}, v_{{t+1}})`
3. Generative neural rendering: `o_{{t+1}} = R_\\theta(c_{{t+1}}, h_t, r_t)`
4. Guarded observation writeback: `s_{{t+1}} = \\Gamma(\\tilde{{s}}_{{t+1}}, \\Phi(o_{{t+1}}); F_{{k(t)}})`
5. Slow semantic revision: `\\mathcal{{M}}(F_k, \\mathcal{{H}}_{{\\le t}}, \\psi)`

## Three-Stage Responsibility Allocation (Table 1)

- **Stage 1 · Implicit Neural / Video World Models**: Frame history and latents with implicit backbone transitions (Genie 4, DreamDojo, LingBot-World 2.0, GameNGen). Bottleneck: off-screen evolution and non-editable entity state.
- **Stage 2 · Code World Models (Primary Focus)**: Explicit executable state substrates and deterministic rules paired with conditional neural rendering (CWM, PWM, BoxWorld, State World Models, Oneira, WorldRuler, Matrix-Game 4.0, Mallea, FastCWM). Bottleneck: automated authoring brittleness and proxy appearance leakage.
- **Stage 3 · Learnable Programmable Worlds (Forward-Looking Outlook)**: Shared explicit 3D/4D or entity state with learned dynamics, online calibration, and self-revision (PlayGen2, MASS, UniState, PointWorld, PRIO, RealSimLoop). Bottleneck: unified closed-loop authority across open worlds.

## Repository Parts (Sec 2–7)

{chr(10).join(part_lines)}

## Citation

```bibtex
@article{{freedomai2026programmable,
  title   = {{Toward Programmable World Models: State, Dynamics, and Rendering Beyond Video Generation}},
  author  = {{FreedomAI Team}},
  year    = {{2026}},
  url     = {{{site}/}}
}}
```
"""


def outputs(root=ROOT):
    catalogue = json.loads((root / 'data/papers.json').read_text(encoding='utf-8'))
    classification = json.loads((root / 'data/classification.json').read_text(encoding='utf-8'))
    view = json.loads((root / 'data/reading-view.json').read_text(encoding='utf-8'))
    by_id = validate(catalogue, classification, view)
    localized = json.loads((root / 'data/readme.zh-CN.json').read_text(encoding='utf-8'))
    audit = json.loads((root / 'docs/literature/audit/2026-12-01/paper-audit.json').read_text(encoding='utf-8'))
    audit_records = {p['id']: dict(p, ledger='audit/2026-12-01/paper-ledger.md') for p in audit['records']}
    increment = json.loads((root / 'docs/literature/ingestion/2026-12-01/paper-audit.json').read_text(encoding='utf-8'))
    require(not (set(audit_records) & {p['id'] for p in increment['records']}), 'Duplicate source across audit batches')
    audit_records.update({p['id']: dict(p, ledger='ingestion/2026-12-01/README.md') for p in increment['records']})
    upstream = json.loads((root / 'docs/literature/audit/2026-12-01/upstream-sync.json').read_text(encoding='utf-8'))
    require(not (set(audit_records) & {p['id'] for p in upstream['records']}), 'Duplicate upstream audit source')
    audit_records.update({p['id']: dict(p, ledger='promotion.md') for p in upstream['records']})
    for inc_path in sorted((root / 'docs/literature/ingestion').glob('*/paper-audit.json')):
        if inc_path.parent.name == '2026-12-01':
            continue
        inc = json.loads(inc_path.read_text(encoding='utf-8'))
        require(not (set(audit_records) & {p['id'] for p in inc['records']}), f'Duplicate {inc_path.parent.name} audit source')
        audit_records.update({p['id']: dict(p, ledger=f'ingestion/{inc_path.parent.name}/README.md') for p in inc['records']})
    require(set(audit_records) == set(by_id), 'Audit source coverage mismatch')
    return {
        root / 'README.md': render_readme(catalogue, view, by_id, classification, (root / 'README.md').read_text(encoding='utf-8')),
        root / 'README.zh-CN.md': render_readme(catalogue, view, by_id, classification, (root / 'README.zh-CN.md').read_text(encoding='utf-8'), localized),
        root / 'llms.txt': render_llms_txt(catalogue, view, by_id),
        root / 'docs/literature/code-wm-matrix.md': render_matrix(view, by_id),
        root / 'docs/literature/library.md': render_library(catalogue, view, audit_records),
        root / 'docs/literature/section-alignment.md': render_alignment(view, by_id),
        root / 'docs/literature/repo-check.md': render_repo_review(catalogue, view, by_id, audit_records),
    }


