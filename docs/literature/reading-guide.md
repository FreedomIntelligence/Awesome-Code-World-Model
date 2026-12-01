# 按章节阅读 Code World Models

[返回新版入口](../../README.zh-CN.md)

当前任务以[Repo条目与各Part核查](repo-check.md)为准。以下保留上一轮写作阅读计划，不作为repo的收录和分组依据。

本综述以视觉交互 Code WM 为技术重点。每节围绕一个问题组织文献，再比较机制、证据和限制。同一来源可以跨节出现，书目只维护一次。

## 章节问题与阅读起点

| 节 | 核心问题 | 当前阅读起点 | 进度 |
|---|---|---|---|
| 1 Introduction | 可执行世界状态解决什么问题？本文为什么聚焦 Code WM？ | CWM、PWM、相关行为诊断 | 已有组织草案，随主体研究收紧 |
| 2 Foundations and Paradigm Evolution | 三阶段演化、共同形式化与综述边界是什么？ | GameNGen、CWM、PWM、State WMs、PlayGen2；规划文献用于边界核查 | 已完成首轮专项检索，覆盖未完成 |
| 3 World State Substrates | 状态中存什么？视野外保留与持续更新有何区别？ | PWM、State WMs、Oneira、WorldRuler、PlayGen2 | 已核查现有引用摘要与关键正文；新增状态/外观分层补漏 |
| 4 World Dynamics and Control | 程序从哪里来？谁计算后果？规则与引擎如何组合？ | CWM、PWM、Matrix-Game 4.0；WorldCoder、PoE 作为背景 | 已补程序获取/引擎残差路线；运行调用图待补 |
| 5 Generative Neural Rendering | 世界状态如何成为视觉条件？记忆怎样维持外观？ | PWM、ContextRenderer、M2R、WorldDraft | 已补记忆、训练和proxy服从；跨论文运行条件待统一 |
| 6 Closing the Loop | 哪些观察被写回？编辑何时生效？ | Oneira、WorldRuler、State WMs | 已核查写回/编辑/恢复边界；并发和回滚待查 |
| 7 Evaluation and Benchmarks | 程序、状态、画面和运行分别怎样检验？ | GameLogicBench、WorldDraft、WRBench | 已补B1–B4与系统内部基准；部分protocol仍待全文 |
| 8 Downstream Applications | 哪些应用能力已经验证，哪些只是演示？ | 从核心系统实验进入游戏、机器人和驾驶任务 | 只有跨节应用补查，未完成独立专项检索 |
| 9 Open Challenges and Future Directions | 哪些问题能由证据与反例支持？ | Sec 3–7 的机制和评测对照 | 尚未系统综合 |
| 10 Conclusion | 已建立的认识与仍待验证的方向是什么？ | 主体章节的结论 | 待主体稳定后整理 |

新版目录与现稿引用的逐小节对应关系见[章节对齐清单](section-alignment.md)：70 条主库来源已关联，22 个引用键待主库对齐。本轮另完成身份比对、摘要筛查及部分定向正文，具体深度见[逐篇核查与补漏报告](audit/2026-12-01/README.md)。

来源链接与已读位置见 [机制矩阵及核查范围](code-wm-matrix.md#evidence)。这里的进度是截至 2026-12-01 的研究状态，不等同于整个原库的历史阅读标签。

## Sec 2 首轮得到的组织原则

- 潜状态与可直接操作的世界事实不同。学习型模型也可以有内部状态。[World Models](https://worldmodels.github.io/)、[DreamerV3 的模型状态](https://arxiv.org/html/2301.04104v2)
- 程序表示、概率性和学习参数是不同属性。程序化模型不必是确定性的。[PoE-World §3](https://arxiv.org/html/2505.10819v4)
- 显式 3D 状态不决定其动力学一定来自程序执行；状态保留也不等于区域外持续模拟。[PlayGen2 §3.1–3.2](https://arxiv.org/html/2611.07867v1)
- 可渲染 HTML、场景搭建工具和持久世界规则承担不同任务，归类时应查看实际执行环节。[Code2World §3](https://arxiv.org/html/2602.09856v1)、[VibeWorlding §2](https://arxiv.org/html/2608.15265v2)

目录已按现稿结构对齐：Sec 2 使用三阶段总览；Sec 3–6 分别组织状态、动力学与控制、渲染、闭环，Code WM 是各节主体。程序获取归入 Sec 4，反馈与运行时编辑归入 Sec 6。三阶段中的具体能力判断仍需逐篇证据支持，尤其要区分 Stage 3 组件与完整系统。

Sec 7 沿用现稿定义：B1 为可执行 3D／代码构建与编辑，B2 为结构到视频保真度，B3 为持久性、重访与因果动力学，B4 为下游具身效用。

## 下一轮优先深入Sec3

Sec 3 先逐篇回答四个问题：

1. 世界状态包含哪些变量，初始值从何而来？
2. 对象离开视野后，是保留记录、继续更新，还是返回时重建？
3. 几何、语义规则与外观记忆分别由什么模块维护？
4. 论文用什么实验支持持久性与一致性？

首轮修订和补充已有[Sec3报告](audit/2026-12-01/sections/03-state.md)。下一轮按状态schema继续读方法正文，再把边界证据回填Sec2。

## 尚未进入共享主库的材料

以下链接用于保留后续阅读线索，不计入本版 264 条主库来源，也不在预览中另建书目记录。

| 材料 | 当前阅读范围 | 预期用途 |
|---|---|---|
| [MemoRenderer](https://arxiv.org/abs/2611.37359) | 定向原文核查 | Sec 5 的几何与外观记忆比较 |
| [World Editing](https://arxiv.org/abs/2610.02331) | 定向原文核查 | Sec 6–7 的编辑对象、功能与视觉评价 |
| [Artemis](https://arxiv.org/abs/2610.07031) | 摘要 | Sec 3、6 的共享地图与更新机制，待读方法 |
| [BoschDreams-7V](https://arxiv.org/abs/2611.36334) | 摘要 | Sec 5、7、8 的仿真器与多视角渲染，待读方法 |

完整的22个现稿待入库键与8个额外候选现见[候选来源核准](audit/2026-12-01/candidate-sources.md)，仍未写入唯一主库。
