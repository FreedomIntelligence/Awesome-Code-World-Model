# 文献核查与章节补漏 · 2026-12-01

> 入库前历史快照：本页所列候选与题录建议现已处理，最新状态见[入库记录](../../ingestion/2026-12-01/README.md)及[全稿对齐](../../tex-alignment.md)。下文保留核查当时的状态。

**范围说明：此页保留上一轮兼含稿件检查的研究记录。当前repo条目、分组修正和各part缺口请看[Repo核查](../../repo-check.md)。稿件问题不计作repo条目错误。**

[新版目录](../../../../README.zh-CN.md) · [264条逐篇台账](paper-ledger.md) · [题录修订建议](metadata-changes.md) · [逐节补漏](section-gaps.md) · [待入库来源](candidate-sources.md) · [检索记录](search-log.md)

本轮的结论是：**现有文献库覆盖较广，但新版章节没有充分利用它；另外有若干引用位置、机制表述和指标口径需要修正。** 不宜直接把当前 TeX 的引用位置当成已经核准的分类。

## 实际核查范围

| 工作 | 本轮范围 | 能说明什么 |
|---|---:|---|
| 已有文献身份检查 | 264条 | 251条arXiv通过一手API比较题名、作者和首次公开时间；13条通过出版商/官方页面核对 |
| 完整摘要 | 81条 | 阅读完整一手摘要；没有默认核实正文实验 |
| 定向正文 | 12条 | 只核查台账中列出的段落/表格，不是整篇精读 |
| 官方项目页/README | 6条 | 检查明确的项目说明、条件或引用信息 |
| 摘要摘句初筛 | 165条 | 人工对照摘要中的机制句与库内简介，尚未逐句核验全部摘要和实验 |
| 当前Sec2–7的引用 | 70条主库来源 | 均至少阅读完整摘要或官方项目页；高风险论断另做定向核查 |
| 章节补漏 | Sec2–7的全部18个小节 | 有补充来源、组织建议或明确的未完成项；Sec8–10另标状态 |

内容检查四类互斥，共264条。题录有 **22条差异/更新项**，其中19条来自arXiv版本与日期比对，另3条来自项目页。**这不意味着22篇论文不存在或选错了**：作者增删、改题和会议年/预印本年混用必须分别处理。暂未发现源链接指向完全无关论文的条目。

## 优先修正

1. **指标分母写错。** GameLogicBench的52.78%是72项任务中的任务解决率，不是tick-level assertion通过率。现稿Introduction明确写错，Sec4也容易误读；Sec7应补明“任务解决率”。[原文§4.1、Table3](https://arxiv.org/html/2609.21562v2)
2. **状态类型与能力归类过宽。** WorldWeave聚焦静态几何，不能用来证明视野外动力学；INC是GUI神经计算机，不能列为原生3D/4D物体编辑；MASS的typed state与多人游戏实验不等同连续3D物理。[WorldWeave限制](https://arxiv.org/html/2609.34221v1)、[INC §5.3](https://arxiv.org/html/2611.32811v1)、[MASS](https://arxiv.org/html/2608.06257v1)
3. **程序获取与渲染贡献没有充分分开。** CWM2的重点是Invoker-Render/ProForcing；EdenLive、M2R等应按组件实际贡献介绍，不能都写成新的世界程序归纳方法。[CWM2](https://arxiv.org/abs/2611.22925)、[M2R](https://arxiv.org/abs/2611.32445)
4. **持久性被当成一种能力。** 应至少分开规则事实、几何、生成外观、视野外持续演化；补Paintress、M2R、MemoRenderer，并说明各自保存什么。[Paintress](https://arxiv.org/abs/2611.28878)、[MemoRenderer](https://arxiv.org/abs/2611.37359)
5. **评测遗漏系统内部基准。** CombatStateBench、PairedStateBench、InteractionBench、RuleVerse及save/load测试应与系统介绍分开列出；同时补已有库内的RenderBench、VibePrevisBench、SceneMemBench、StrideWorld等。见[评测报告](sections/07-evaluation.md)。
6. **稿件书目存在合并和年份问题。** HunyuanWorld1.0与HY-World2.0应拆成两篇；Marble和Odyssey-2应使用具体官方发布页，而不是泛化题名＋首页。见[待入库来源核准](candidate-sources.md)。

## 已落实与待讨论

已落实到vNext：保持原README大版式和Sec2–7标题，加入按小节的调研补充；纠正8条预览简介；增加本报告入口。没有改原README、网站、主文献库、TeX或BibTeX。

待逐节讨论的是：哪些补充应升为正文代表作，哪些只作机制对照；尤其是Sec3的持久性分层、Sec4的程序获取细分、Sec5的外观记忆和Sec7的评测覆盖。这些建议有证据，但不应未经讨论直接改变稿件主张。

书目仍以`data/papers.json`为唯一主库。审计JSON是有日期的核查台账；候选表是待入库队列，均不作为第二份长期维护的书目。修订主库后再从同一来源导出repo与TeX所需条目。

## 仍未完成

165条保留来源目前只有摘要摘句初筛。Sec8还缺系统的应用实验对照；Sec9尚需综合；新候选的代码可用性、数据泄漏、评测复现均未系统检验。不能把本轮结果表述为“264篇全部全文核实”或“文献已经无遗漏”。
