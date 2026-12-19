# Repo条目与各Part核查

[中文版目录](../../README.zh-CN.md) · [英文目录](../../README.md) · [522条索引](library.md) · [全稿文献对齐](tex-alignment.md)

**核查对象是repo的文献条目和分组。** 检查题名/作者/年份/链接、简介是否准确、放在哪个part、各part还缺什么；不把文章中的数字或论证问题计作repo条目错误。

本版保留原README大版式、已确认的四个技术主体和Sec2–7标题。**304条来源**按贡献进入各part，另有**218条**继续保留（含相关综述）。来源可以跨part出现，主库共522条。

目录位置现在由`repo_assignments`维护，不再从稿件引用位置复制。`paper_sections`中的引用快照仅供独立对齐文档使用。

## 各Part已落实的内容

| Repo Part | 去重来源数（含对照） | 已落实的目录变化 |
|---|---|---|
| [Sec 2 · 基础与范式演化](../../README.zh-CN.md#papers-sec-02) | 51 | 程序动力学、GUI和代码策略放入明确的范围对照；控制/执行架构例子进入2.3。 |
| [Sec 3 · 世界状态载体](../../README.zh-CN.md#papers-sec-03) | 75 | INC、MASS、EdenLive移出原生3D/4D方法表；补可执行场景、对象ID与外观记忆。 |
| [Sec 4 · 世界动力学与控制](../../README.zh-CN.md#papers-sec-04) | 89 | CWM2归渲染贡献；补代码构建、轨迹归纳、物理引擎扩展；typed-state/混合物理单列对照。 |
| [Sec 5 · 生成式神经渲染](../../README.zh-CN.md#papers-sec-05) | 97 | 补Paintress、M2R、Proxy2World、DemoFoundry等；VideoCoCo按代码→draft→video归入；Motion Prompting放条件接口。 |
| [Sec 6 · 闭环](../../README.zh-CN.md#papers-sec-06) | 68 | 移除INC的3D编辑用法及CWM2的状态回写用法；补场景编辑、版本恢复、外观写入；非实时streaming单列。 |
| [Sec 7 · 评测与基准](../../README.zh-CN.md#papers-sec-07) | 105 | 增加构建/编辑、真实目标渲染、记忆/因果以及下游效用评测，系统内部基准也有对应入口。 |

## 归类和简介修正的证据

| 条目 | Repo中的处理 | 依据/边界 |
|---|---|---|
| INC | 移到2.1的GUI范围对照；不再放3.2/6.2的空间世界方法表 | [官方原文§5.3](https://arxiv.org/html/2611.32811v1)：记忆移植实验属于桌面/GUI环境 |
| MASS | 保留typed-state、共享状态决定权；在3D动力学部分只作对照 | [原文§6–8](https://arxiv.org/html/2608.06257v1)：不能由多人状态实验推断通用连续3D物理 |
| WorldWeave | 放几何持久性，简介明确静态几何边界 | [原文限制](https://arxiv.org/html/2609.34221v1)：当前动态交互能力不能由静态地图推出 |
| CWM2 / Invoker-Render | 保留5.1–5.3渲染用途，移出程序获取/运行时写回表 | [摘要](https://arxiv.org/abs/2611.22925)：主要新贡献为Invoker-Render与ProForcing |
| EdenLive | 放渲染、运行系统和执行架构；不作原生3D状态方法 | [官方README](https://github.com/VAST-AI-Research/EdenLive)：上游程序维护状态，EdenLive负责生成渲染 |
| Coda-DaVinci | 简介同时说明分析实验和任务自适应agent框架 | [摘要](https://arxiv.org/abs/2611.26595)：不只是一篇proxy粒度分析 |
| Streaming CWM | 保留流式实现，作为非实时对照 | [官方README](https://github.com/TingtingLiao/streaming-code-world-model)：0.71秒chunk需单H200计算5.1秒 |
| Genie4 / GenRender | 产品与相关综述身份保持明确，简介避免未披露架构/易过时计数 | [Genie4官方发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) · [GenRender官方页](https://genrender-hub.github.io/) |

此前8条中英文简介修正已写回统一主库与中文本地化。GameLogicBench的52.78%口径此前指出的是稿件问题；不能据此说repo原简介也写错了。

## 已在主库、此前各Part覆盖不足的代表

| Part | 现在直接纳入的代表及用途 |
|---|---|
| 状态 | SceneCode / NeoWorld-3 / SemProxy：可执行结构与构建接口；Paintress / M2R：外观持久性 |
| 动力学与控制 | Code as Worlds / ChronoAgentic / Code2Worlds / VideoCoCo：程序构建；EMPIRIC：已有物理引擎的机制扩展 |
| 渲染 | Paintress / M2R：记忆；Proxy2World：训练与结构控制；DemoFoundry：仿真数据渲染；SimPWM：proxy服从 |
| 闭环 | Code4Scene / 3DCodeEdit / BlenderFORGE：编辑；CityCode / WorldStream：版本/持久状态；StreamRender-H3：运行时 |
| 评测 | RenderBench / VibePrevisBench / SceneMemBench / StrideWorld / WorldProbe；PWM / BoxWorld / Oneira / WorldRuler内部基准入口 |

## 本轮已入库的代表

此前30条候选已入库，另补全稿对齐发现的Sora技术报告和3D Scene Generation综述，共新增32条。以下条目已进入对应part；完整列表和证据见[入库明细](ingestion/2026-12-01/README.md)。

| 来源 | Repo应补到哪里 | 具体补足什么 |
|---|---|---|
| [MemoRenderer](https://arxiv.org/abs/2611.37359) | 5.1 / B3 | 几何对应外观记忆、CodeMemBench |
| [World Editing](https://arxiv.org/abs/2610.02331) | 6.2 / B1 | 规则/机制编辑、保持性与行为验证 |
| [NeuralSRender](https://arxiv.org/abs/2610.29200) | 5.1 / 5.2 | G-buffer引导、合成到真实的训练 |
| [SWAM](https://arxiv.org/abs/2611.30042) | 3.3 / 4.2 | 独立于生成帧的3D角色状态演化 |
| [Marionette](https://arxiv.org/abs/2608.14530) | 4.2 / 5.1 | 3D骨架状态→graphics桥→外观 |
| [PRIO](https://arxiv.org/abs/2611.25500) | 3.2 / 4.2 | 学习配置空间与物理执行的组合 |
| [AgiWorld](https://arxiv.org/abs/2611.02341) | 4.3 / 6.1 | agent、共享空间记忆与生成闭环 |
| [WM^MLLM](https://arxiv.org/abs/2611.24193) | 4.3 / 6.2 | 全景revision、局部编辑提交与验证 |
| [WBench](https://arxiv.org/abs/2605.25874) / [WorldRoamBench](https://arxiv.org/abs/2606.31672) | 评测 | 多轮控制与长时探索，补评测覆盖 |

组件、基准、产品资料与范式对照分别标注；入库不代表全部属于Code WM核心系统。旧[候选队列](audit/2026-12-01/candidate-sources.md)保留为入库前的历史快照。

## 题录与链接检查的实际状态

原264条身份核查发现的22条题录差异已写回主库，具体字段前后值见[本轮修订记录](ingestion/2026-12-01/changes.json)。同轮合并简介修正，共更新27条已有记录；Mundo继续沿用原ID。与现稿的21条书目字段差异另列在[全稿对齐报告](tex-alignment.md)。

链接检查区分来源身份和页面可访问性：一些CVF/ACM页面被工具403拦截，已用同一论文的arXiv或出版商注册记录替代核查；不能把403说成错链，也未验证每个PDF或代码仓库都可下载运行。

原264条内容核查：81条完整摘要、12条定向正文、6条官方项目页、165条摘要摘句初筛。新增32条：27条完整摘要、2条定向正文、3条官方报告／项目页。另保留远端新增MeshAxiom的摘要核查，合计297条。审计保留各自日期和阅读边界，不宣称全部完成全文验证。

## 每个小Part的收录数

| 小Part | 主体条目 | 单列对照 |
|---|---|---|
| 2.1 问题定义、行为探针与范围 | 8 | 18 |
| 2.2 从端到端视频到 Code WM 及后续方向 | 14 | 6 |
| 2.3 双时间尺度引擎形式化 | 6 | 1 |
| 3.1 符号表、包围盒与白模代理 | 34 | 0 |
| 3.2 原生 3D、4D 与多模态空间表示 | 22 | 1 |
| 3.3 状态承诺粒度与视野外持久性 | 25 | 5 |
| 4.1 Code WM 中的程序与引擎执行 | 50 | 5 |
| 4.2 学习型 3D 与 4D 物理动力学 | 14 | 9 |
| 4.3 MLLM 控制器与分层控制 | 13 | 2 |
| 4.4 权威状态的决定权 | 21 | 1 |
| 5.1 条件接口与几何记忆 | 65 | 1 |
| 5.2 Sim-to-Real 训练与实时流式生成 | 28 | 6 |
| 5.3 Proxy 泄漏与跨 Proxy 不变性 | 16 | 5 |
| 6.1 观测反馈与回写门控 | 24 | 2 |
| 6.2 世界编辑与存取档一致性 | 24 | 2 |
| 6.3 实时操控与双时间尺度执行 | 21 | 5 |
| 7.1 功能评测体系 | 99 | 2 |
| 7.2 评测陷阱与未覆盖问题 | 13 | 1 |

正式中英文README已统一采用本轮组织，不再保留预览入口。保留远端门户迁移与MeshAxiom更新；TeX未修改。详见[正式版切换记录](promotion.md)。