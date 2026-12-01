# Sec3 · World State Substrates

[补漏总览](../section-gaps.md)

这里最需要补的是**状态分层与持久性分层**。原有3.1–3.3可以承载，不必增加新的大类。

## 3.1 状态表、box和whitebox

建议每篇用相同字段：初始化来源、对象ID、几何字段、语义/规则字段、外观存储、更新者、生命周期。PWM、StateWM、Oneira、BoxWorld、WorldRuler、Mallea之间的差异应通过这些字段表达，不能仅列“explicit state”。

Oneira存交互相关的对象框与状态；移动对象的框会撤销，待停下后从生成帧重新登记。它不是对所有未建模物理做连续精确追踪。[Oneira §3.2、Fig2](https://arxiv.org/html/2610.01614v1)

库内补充：SceneCode、NeoWorld-3用于可执行结构/关节构建；SemProxy用于用户可编辑的语义box接口；Mundo用于真实观测重建、场景程序和仿真连接。它们分别承担初始化/构建或运行环节，不都属于完整在线生成世界。[SceneCode](https://arxiv.org/abs/2605.19587)、[NeoWorld-3](https://arxiv.org/abs/2610.27690)、[SemProxy](https://arxiv.org/abs/2611.34414)、[Mundo](https://mundo-world-model.github.io/)

## 3.2 原生3D/4D

移除INC作为原生3D场景/物体编辑例子的用法，保留GUI范围对照。MASS是学习的typed-state转移与多视图渲染，主对比及跨游戏研究不支持把它概括为连续3D物理模型。[INC §5.3](https://arxiv.org/html/2611.32811v1)、[MASS §6–8](https://arxiv.org/html/2608.06257v1)

候选AEON、PRIO、DepthWorld应分别写“可渲染4DGS”“学习对象配置空间，随后物理执行”“多视角RGB/depth预测”。这三种贡献不是同一种状态转移机制。[AEON](https://arxiv.org/abs/2610.28631)、[PRIO](https://arxiv.org/abs/2611.25500)、[DepthWorld](https://arxiv.org/abs/2610.08780)

## 3.3 持久性

| 要保存/执行的东西 | 建议代表 | 必须保留的边界 |
|---|---|---|
| 实体和规则事实 | PWM、StateWM、WorldRuler | 后端记录不等于视频总能正确体现 |
| 静态几何/布局 | WorldWeave、WorldStream | 几何保留不证明视野外动态物体持续演化 |
| 新生成的外观 | Paintress、M2R、MemoRenderer | 外观记忆不是规则/碰撞状态的权威来源 |
| 离开视野后的运动 | SWAM、MASS；WRBench诊断 | 必须看无观测时是否继续更新，以及返回后是否正确 |

WorldWeave正文明确当前聚焦静态几何，应纠正现稿3.3把它并入global off-screen rules/physics的表述。[§5限制](https://arxiv.org/html/2609.34221v1)

重点补Paintress的Gaussian外观记忆、M2R的对象网格表面特征、MemoRenderer的坐标对应patch/KV检索，形成对照而不是混称“3D memory”。[Paintress](https://arxiv.org/abs/2611.28878)、[M2R](https://arxiv.org/abs/2611.32445)、[MemoRenderer](https://arxiv.org/abs/2611.37359)

**仍需补查：** 各系统状态schema、初始化误差、实体删除/再出现规则、动态物体记忆失效条件。新增代表目前多为摘要证据，不能据此填未经核准的具体字段。
