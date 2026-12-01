# Sec4 · World Dynamics and Control

[补漏总览](../section-gaps.md)

此节建议保留4.1–4.4，重点把4.1内部的“代码从哪里来”展开。代码生成、世界模型识别和执行引擎复用应分开讨论。

## 4.1 程序获取与执行

| 路线 | 应补或强化的来源 | 比较内容 |
|---|---|---|
| 指令/视觉条件→场景与仿真代码 | Code2Worlds、ChronoAgentic、Code as Worlds、Video-Coder | 输出语言、引擎、构建反馈、是否离线 |
| 轨迹/交互→转移程序 | WorldCoder、GIF-MCTS、PoE-World | 观测接口、规则归纳、反例修复、适用域 |
| 扩展已有引擎 | EMPIRIC、CWM、Mundo | 引擎已有机制、生成的残差、参数拟合 |
| 构建真实/任务世界 | Code2Worlds-2、WorldMirror、DemoFoundry | 真实观测到仿真，独立验证及下游任务 |

[Code2Worlds](https://arxiv.org/abs/2602.11757)、[ChronoAgentic](https://arxiv.org/abs/2605.14398)、[Code as Worlds](https://arxiv.org/abs/2608.27549)、[Video-Coder](https://arxiv.org/abs/2611.09894)、[EMPIRIC](https://arxiv.org/abs/2609.35047)、[Code2Worlds-2](https://arxiv.org/abs/2610.17651)、[WorldMirror](https://arxiv.org/abs/2610.31834)、[DemoFoundry](https://arxiv.org/abs/2611.34671)

CWM2应说明其主要新贡献在Invoker-Render/ProForcing，不能只因上游用代码就把它作为新的程序归纳算法。GameLogicBench的52.78%应改为任务解决率；基于Godot游戏逻辑失败，不能直接推导连续接触、流体等所有物理类型都失败。[CWM2](https://arxiv.org/abs/2611.22925)、[GameLogicBench §4.1](https://arxiv.org/html/2609.21562v2)

## 4.2 学习动力学

用“状态表征×更新机制”解释差异：PlayGen2/SWAM/Marionette学习状态转移；PRIO学习配置空间后使用Lagrangian物理；EMPIRIC在物理引擎上加入可执行残差。不要写成“代码物理→神经物理”的单一替代关系。[SWAM](https://arxiv.org/abs/2611.30042)、[Marionette](https://arxiv.org/abs/2608.14530)、[PRIO](https://arxiv.org/abs/2611.25500)、[EMPIRIC](https://arxiv.org/abs/2609.35047)

DepthWorld证明几何监督改善RGB/depth预测，摘要不能支持“学会更准确的接触定律”。AEON的可渲染动态4D表示也不能直接等同任意动作条件下的连续物理模拟。[DepthWorld](https://arxiv.org/abs/2610.08780)、[AEON](https://arxiv.org/abs/2610.28631)

## 4.3 控制器

补WM^MLLM、AgiWorld、WorldStream对照：控制器读什么、生成什么命令、是否检查候选、什么时候提交状态。WM^MLLM是全景状态版本管理；AgiWorld通过共享空间记忆协调探索和生成；WorldStream是typed决策到procedural生成器，三者并不共享同一种执行接口。[WM^MLLM](https://arxiv.org/abs/2611.24193)、[AgiWorld](https://arxiv.org/abs/2611.02341)、[WorldStream](https://arxiv.org/abs/2610.28827)

## 4.4 决定权

后端authoritative仅说明“谁提交世界事实”，不保证生成的视频服从它。SimPWM对冻结物体proxy的干预表明，不同渲染器可能仍根据手臂动作生成抬起；应把这个问题连接到Sec5.3和B2/B3。[SimPWM](https://arxiv.org/abs/2611.32786)

**仍需补查：** 每个核心系统的运行调用图、程序获取输入、反馈是否更新规则、合成时与执行时的成本。现稿“编译后每步均低于1ms”不能跨系统泛化。
