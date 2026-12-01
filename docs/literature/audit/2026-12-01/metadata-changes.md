# 题录修订建议

> 入库前历史快照：本页所列候选与题录建议现已处理，最新状态见[入库记录](../../ingestion/2026-12-01/README.md)及[全稿对齐](../../tex-alignment.md)。下文保留核查当时的状态。

[审计入口](README.md) · [逐篇台账](paper-ledger.md)

19条arXiv差异＋3条项目记录更新。均未改动主库。作者/题名变化先固定引用版本；first_public_date用首次公开日期，会议年份另存，不能混在一个字段。

| ID | 原值→一手来源/需要处理的字段 | 证据 |
|---|---|---|
| 2609.32679 | 题名：The GUI Is Not the State: Diagnosing State Aliasing in GUI World Models → The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models；作者：新增 Junxian Duan；移除 Ran He；同时检查顺序 | [当前版本](https://arxiv.org/abs/2609.32679v2) |
| 2610.23826 | 作者：新增 Elia Savino、Geyuan Xie、Xiaoman Guo、Derk H. W. ten Klooster、Simone Pilon、Timothy Noël；移除 无；同时检查顺序 | [当前版本](https://arxiv.org/abs/2610.23826v3) |
| 2610.27690 | 作者：新增 Haoan Yu；移除 无；同时检查顺序 | [当前版本](https://arxiv.org/abs/2610.27690v2) |
| 2610.15166 | 作者：新增 Zehui Chen、Jie Huang；移除 Zehui Che；同时检查顺序 | [当前版本](https://arxiv.org/abs/2610.15166v2) |
| 2610.40339 | 作者：新增 Cheston Tan、Bihan Wen；移除 无；同时检查顺序 | [当前版本](https://arxiv.org/abs/2610.40339v2) |
| 2611.15789 | 作者：新增 无；移除 Wentao Zhang；同时检查顺序 | [当前版本](https://arxiv.org/abs/2611.15789v2) |
| 2611.12324 | 题名：How Many Exposures Does a World Model Need? Learning Unseen Game Mechanics at Test Time → How Many Exposures Does a World Model Need? Learning Mechanics in Unseen Games at Test Time | [当前版本](https://arxiv.org/abs/2611.12324v2) |
| 2610.25414 | date：2026-10-22 → 2026-10-18 | [当前版本](https://arxiv.org/abs/2610.25414v1) |
| 2603.03482 | date：2026-03-04 → 2026-03-03 | [当前版本](https://arxiv.org/abs/2603.03482v2) |
| 2606.09828 | date：2026-06-09 → 2026-06-08 | [当前版本](https://arxiv.org/abs/2606.09828v2) |
| 2603.06679 | date：2026-03-06 → 2026-03-03 | [当前版本](https://arxiv.org/abs/2603.06679v2) |
| 2607.26754 | date：2026-07-26 → 2026-07-29 | [当前版本](https://arxiv.org/abs/2607.26754v1) |
| 2607.27380 | date：2026-07-27 → 2026-07-29 | [当前版本](https://arxiv.org/abs/2607.27380v2) |
| 2611.26595 | date：2026-11-20 → 2026-11-19 | [当前版本](https://arxiv.org/abs/2611.26595v2) |
| 2601.14674 | 作者：新增 Numair Khan、Tianfu Wang、Naina Dhingra、Haitao Yang、Christopher Metzler、Lei Luo；移除 Naeemullah Khan、Tianyi Wang、Nitesh Dhingra、Hongyi Yang、Christopher A. Metzler；同时检查顺序；date：2026-01-15 → 2026-01-21 | [当前版本](https://arxiv.org/abs/2601.14674v2) |
| 2511.01266 | date：2026 → 2025-11-03 | [当前版本](https://arxiv.org/abs/2511.01266v5) |
| 2412.02700 | date：2025 → 2024-12-03 | [当前版本](https://arxiv.org/abs/2412.02700v2) |
| 2610.25276 | date：2026-10-22 → 2026-10-18 | [当前版本](https://arxiv.org/abs/2610.25276v1) |
| 2510.02387 | 作者：新增  FAIR CodeGen team、Jade Copet、Quentin Carbonneaux、Gal Cohen、Jonas Gehring、Jacob Kahn、Jannik Kossen、Felix Kreuk、Emily McMilin、Michel Meyer、Yuxiang Wei、David Zhang、Kunhao Zheng、Jordi Armengol-Estapé、Pedram Bashiri、Maximilian Beck、Pierre Chambon、Abhishek Charnalia、Chris Cummins、Juliette Decugis、Zacharias V. Fisches、François Fleuret、Fabian Gloeckle、Alex Gu、Michael Hassid、Daniel Haziza、Badr Youbi Idrissi、Christian Keller、Rahul Kindi、Hugh Leather、Gallil Maimon、Aram Markosyan、Francisco Massa、Pierre-Emmanuel Mazaré、Vegard Mella、Naila Murray、Keyur Muzumdar、Peter O'Hearn、Matteo Pagliardini、Dmitrii Pedchenko、Tal Remez、Volker Seeker、Marco Selvi、Oren Sultan、Sida Wang、Luca Wehrstedt、Ori Yoran、Lingming Zhang、Taco Cohen、Yossi Adi、Gabriel Synnaeve；移除 Meta FAIR CodeGen Team；同时检查顺序；date：2025-10-02 → 2025-09-30 | [当前版本](https://arxiv.org/abs/2510.02387v1) |

## 非arXiv记录

| ID | 修订建议 | 证据 |
|---|---|---|
| mundo | 正式题名改为Mundo: Towards Customizable World Models；补arXiv2611.37932；Xiao-Ming Wu拼写按正式引用。沿用原ID，不再建同一方法副本。 | [官方Citation](https://mundo-world-model.github.io/) |
| genrender | 官方页面作者已扩充；简介中的68系统/29基准已过时。建议删动态计数或记录快照日期，勿以计数推断综述质量。 | [官方页面](https://genrender-hub.github.io/) |
| deepmind2026genie4 | 当前题名是自拟概括，若引用该URL，应使用Genie 4 is now available及2026-11-18，类型标官方产品发布；组织作者与页面署名采用一致政策。 | [官方发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) |

## 不能自动判错或合并的情况

- MotionStream、Motion Prompting：核对预印本首次年份与会议发表年份；先明确year字段语义。CSGNet、GPT4Motion已有会议年，同样不能机械改成预印本年。
- PCG 2013：Crossref题名不含“A Survey”，作者版带副标题；不是链接错配。[出版商注册记录](https://api.crossref.org/works/10.1145/2422956.2422957)
- 2504.05482与2510.16147：作者、方法、82%/94%结果高度重合，可能是扩展/重投；仍需作者或会议版本声明，暂不删任一来源，独立方法计数先标关联待确认。[前者](https://arxiv.org/abs/2504.05482)、[后者](https://arxiv.org/abs/2510.16147)
- Magpie（2608.27168）与MAGPIE（2611.32462）不是同一工作；两个SceneAgent（2610.34745/2611.17821）也须用ID消歧。

完整机器可读差异见[metadata-differences.json](metadata-differences.json)。该文件是冻结的差异记录，只用于修订主库。
