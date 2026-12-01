# 文献入库与题录修复 · 2026-12-01

[新版目录](../../../../README.zh-CN.md) · [全稿文献对齐](../../tex-alignment.md) · [唯一主库](../../../../data/papers.json) · [兼容现稿键的 BibTeX](../../../../bibliography/overleaf.bib)

本轮已执行入库：**264 → 296 条来源，新增 32 条，更新 27 条已有记录**。新增包含此前 30 条候选，以及全稿核对发现的 Sora 技术报告和 3D Scene Generation 综述。

新增 29 条 arXiv 论文／综述及 3 条官方资料。阅读深度分别为 27 条完整摘要、2 条定向正文、3 条官方报告／项目页；这不表示全部完成全文精读或实验复现。Mundo 合并到原有 `mundo` 记录，WorldProbe 等已有来源未重复入库。

## 已落实到 repo

- 新增来源的正式题名、完整作者、日期、标识符、中英文简介和分类记录已写入共享数据。
- 其中 31 条进入 vNext 的具体 part；新增综述放相关综述区。当前 156 条来源进入各 part，140 条保留为相关综述／补充阅读。
- 22 条原题录差异及此前 8 条简介修正已落实；存在重叠，共更新 27 条已有记录。Mirage 的方法名按一手摘要修正，稳定引用键保留。
- `papers.bib`、目录、主清单、分类 CSV、中英文 vNext 从同一主库生成。另提供保留 TeX 现有 115 个键的全库导出。
- 原版 README、徽章资源、网站和全部 TeX/BibTeX 输入保持原样。共享文件更新前备份为 [before-update.tar.gz](before-update.tar.gz)，文件指纹见 [before-sha256.json](before-sha256.json)。

## 新增来源逐条记录

下表的 part 表示 repo 用途，不自动复制现稿引用位置。组件与比较工作不因收录而升格为完整 Code WM。

| 新增来源 | 库内角色 | Repo 位置 | 核查深度 |
|---|---|---|---|
| <a id="p-2610-08780"></a>[DepthWorld](https://arxiv.org/abs/2610.08780) | comparator | 3.2、4.2（范围对照） | 完整摘要 |
| <a id="p-2402-15391"></a>[Genie](https://arxiv.org/abs/2402.15391) | comparator | 2.1 | 完整摘要 |
| <a id="p-2608-11876"></a>[D3D-GEN](https://arxiv.org/abs/2608.11876) | enabling | 3.1、4.1 | 完整摘要 |
| <a id="p-2607-07534"></a>[LingBot-World 2.0 / Infinity](https://arxiv.org/abs/2607.07534) | comparator | 2.1、5.2、6.3（范围对照） | 完整摘要 |
| <a id="p-2506-08009"></a>[Self Forcing](https://arxiv.org/abs/2506.08009) | enabling | 5.2 | 完整摘要 |
| <a id="p-2611-25500"></a>[PRIO](https://arxiv.org/abs/2611.25500) | enabling | 3.2、4.2 | 完整摘要 |
| <a id="p-2507-21809"></a>[HunyuanWorld 1.0](https://arxiv.org/abs/2507.21809) | enabling | 3.2 | 完整摘要 |
| <a id="p-2611-30042"></a>[SWAM](https://arxiv.org/abs/2611.30042) | comparator | 3.3、4.2、4.4 | 完整摘要 |
| <a id="p-2610-02331"></a>[World Editing / IGMWorld](https://arxiv.org/abs/2610.02331) | core | 6.2、7.1 | 定向正文 |
| <a id="p-2611-30898"></a>[NativeLAM / PAWlicy](https://arxiv.org/abs/2611.30898) | comparator | 4.2（范围对照） | 完整摘要 |
| <a id="p-2611-24193"></a>[WM^MLLM](https://arxiv.org/abs/2611.24193) | comparator | 4.3、6.1、6.2 | 完整摘要 |
| <a id="p-2611-37359"></a>[MemoRenderer / CodeMemBench](https://arxiv.org/abs/2611.37359) | enabling | 3.3、5.1、7.1 | 定向正文 |
| <a id="p-2610-29200"></a>[NeuralSRender](https://arxiv.org/abs/2610.29200) | enabling | 5.1、5.2 | 完整摘要 |
| <a id="p-2608-14530"></a>[Marionette](https://arxiv.org/abs/2608.14530) | enabling | 3.2、4.2、5.1 | 完整摘要 |
| <a id="p-2504-12369"></a>[WorldMem](https://arxiv.org/abs/2504.12369) | comparator | 3.3、5.1 | 完整摘要 |
| <a id="p-2606-17730"></a>[ActWorld](https://arxiv.org/abs/2606.17730) | comparator | 3.3、4.2（范围对照） | 完整摘要 |
| <a id="p-2606-31672"></a>[WorldRoamBench](https://arxiv.org/abs/2606.31672) | benchmark | 7.2、7.1 | 完整摘要 |
| <a id="p-2605-25874"></a>[WBench](https://arxiv.org/abs/2605.25874) | benchmark | 7.2、7.1 | 完整摘要 |
| <a id="p-2504-12626"></a>[FramePack](https://arxiv.org/abs/2504.12626) | enabling | 5.2 | 完整摘要 |
| <a id="p-2610-28631"></a>[AEON](https://arxiv.org/abs/2610.28631) | enabling | 3.2、4.2 | 完整摘要 |
| <a id="p-2611-02341"></a>[AgiWorld](https://arxiv.org/abs/2611.02341) | comparator | 3.3、4.3、6.1 | 完整摘要 |
| <a id="p-2611-36445"></a>[Apollo World](https://arxiv.org/abs/2611.36445) | comparator | 4.3、5.1 | 完整摘要 |
| <a id="p-2611-35702"></a>[PlaySmith](https://arxiv.org/abs/2611.35702) | core | 2.1（范围对照）、4.1（范围对照） | 完整摘要 |
| <a id="p-2611-30573"></a>[PersistWorld](https://arxiv.org/abs/2611.30573) | comparator | 3.3（范围对照） | 完整摘要 |
| <a id="p-2611-37003"></a>[World-R0](https://arxiv.org/abs/2611.37003) | comparator | 3.2（范围对照） | 完整摘要 |
| <a id="p-2604-14268"></a>[HY-World 2.0](https://arxiv.org/abs/2604.14268) | enabling | 3.2、6.2 | 完整摘要 |
| <a id="p-2610-07031"></a>[Artemis](https://arxiv.org/abs/2610.07031) | comparator | 3.3、5.1、6.1 | 完整摘要 |
| <a id="p-2611-36334"></a>[BoschDreams-7V](https://arxiv.org/abs/2611.36334) | enabling | 4.1、5.1、5.2 | 完整摘要 |
| <a id="p-2505-05474"></a>[3D Scene Generation Survey](https://arxiv.org/abs/2505.05474) | survey | 相关综述 | 完整摘要 |
| <a id="p-odyssey2"></a>[Odyssey-2](https://odyssey.systems/introducing-odyssey-2) | comparator | 2.1、6.3（范围对照） | 官方报告／项目页 |
| <a id="p-marble"></a>[Marble](https://worldlabs.ai/blog/marble-world-model) | comparator | 3.2、6.2 | 官方报告／项目页 |
| <a id="p-sora2024"></a>[Sora](https://openai.com/index/video-generation-models-as-world-simulators/) | comparator | 2.1 | 官方报告／项目页 |

## 修复已有条目

完整旧值和新值保存在 [changes.json](changes.json)。日期以对应的一手来源为依据；库内首次来源年份与会议发表年份分开理解。

| 已有记录 | 更新字段 |
|---|---|
| [StateAliasBench](https://arxiv.org/abs/2609.32679) | authors、title |
| [Self-Building Labs](https://arxiv.org/abs/2610.23826) | authors |
| [NeoWorld-3](https://arxiv.org/abs/2610.27690) | authors |
| [ExeWorldBench](https://arxiv.org/abs/2610.15166) | authors |
| [Mundo](https://arxiv.org/abs/2611.37932) | arxiv_id、authors、date_basis、evidence_notes、evidence_urls、first_public_date、prior_announcement_date、source_aliases、source_type、source_url、title |
| [Wizard](https://arxiv.org/abs/2610.40339) | authors |
| [VibePrevisBench](https://arxiv.org/abs/2611.15789) | authors |
| [Invoker-Render](https://arxiv.org/abs/2611.22925) | summary |
| [WorldWeave](https://arxiv.org/abs/2609.34221) | summary |
| [Interactive Neural Computers](https://arxiv.org/abs/2611.32811) | summary |
| [GenRender](https://genrender-hub.github.io/) | authors、summary |
| [Streaming CWM](https://github.com/TingtingLiao/streaming-code-world-model) | summary |
| [MechEval](https://arxiv.org/abs/2611.12324) | title |
| [UniState](https://arxiv.org/abs/2610.25414) | first_public_date |
| [MASS](https://arxiv.org/abs/2608.06257) | summary |
| [PERSIST](https://arxiv.org/abs/2603.03482) | first_public_date |
| [Mirage](https://arxiv.org/abs/2606.09828) | alias、first_public_date |
| [MultiGen](https://arxiv.org/abs/2603.06679) | first_public_date |
| [StatePlay](https://arxiv.org/abs/2607.26754) | first_public_date |
| [Genie 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) | authors、date_basis、evidence_notes、first_public_date、source_type、summary、title |
| [VideoCoCo](https://arxiv.org/abs/2607.27380) | first_public_date |
| [Coda-DaVinci](https://arxiv.org/abs/2611.26595) | first_public_date、summary |
| [LaVR](https://arxiv.org/abs/2601.14674) | authors、first_public_date |
| [MotionStream](https://arxiv.org/abs/2511.01266) | first_public_date、year |
| [Motion Prompting](https://arxiv.org/abs/2412.02700) | first_public_date、year |
| [Holo4D](https://arxiv.org/abs/2610.25276) | first_public_date |
| [Meta FAIR CWM](https://arxiv.org/abs/2510.02387) | authors、first_public_date |

## 需要保留的边界

- HunyuanWorld 1.0 与 HY-World 2.0 是两个来源，已用 `related_ids` 双向连接。现稿一个键混写两版的问题仅记录建议，没有改 TeX。
- MemoRenderer 的 CodeMemBench、World Editing 的 IGMBench 与方法共享同一书目记录；各自的评测入口可在 Sec 7 重复展示。
- 新收录的产品资料按官方文章的题名、署名和日期记录；不把公司主页或宣传名当作论文题录。
- 深度、Gaussian 表示和视频记忆的贡献分别标注，不从这些机制直接推断接触动力学、长期事实正确性或可验证程序执行。

## 证据与复查

[paper-audit.json](paper-audit.json) 保存逐条证据入口和阅读边界；[primary-metadata.json](primary-metadata.json) 是本轮抓取的一手题录快照和摘要指纹，供审计复查，不作为另一个长期维护的文献库。原 264 条审计保持为入库前历史快照。

主库完整性、分类覆盖、中文简介、两份 BibTeX 与引用键覆盖、vNext 生成一致性及本地链接分别由维护脚本检查。后续修改统一从 `data/papers.json` 出发，见 [维护说明](../../maintenance.md)。

本轮验证已通过：296条双语展示覆盖、32条新增元数据比对、27条修订前后值核对、分类与生成一致性、本地链接、全部现稿引用键覆盖，以及两份BibTeX解析。兼容现稿的296条参考文献在临时目录通过XeLaTeX独立编译；没有编译或修改实际稿件。52个受保护文件的内容指纹保持一致。
