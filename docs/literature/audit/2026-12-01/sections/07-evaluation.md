# Sec7 · Evaluation and Benchmarks

[补漏总览](../section-gaps.md)

保留B1–B4。当前缺的不是再发明一个轴，而是给每项测试记录**测试对象、oracle、干预、单位/分母、判定器、未覆盖能力**。同一paper可以含方法和多个基准，不只归入一个paper标签。

## 7.1 优先补充的评测

| 层级 | 基准/来源 | 应补的证据与边界 | 本轮深度 |
|---|---|---|---|
| B1 | [WorldCoder-Bench](https://arxiv.org/abs/2606.01869) | 3D世界的隐藏运行行为contract，补单纯可运行性以外的验证 | 摘要摘句 |
| B1 | [Code4Scene](https://arxiv.org/abs/2609.36777) | 引擎原生构建、保持性编辑、静态物理；不是通用动态物理测试 | 摘要摘句 |
| B1 | [Video2World](https://arxiv.org/abs/2610.04432) | 视觉示范到可交互仿真，几何/动力学/功能分开 | 摘要摘句 |
| B1 | [Asset4D-Bench](https://arxiv.org/abs/2611.33728) | 独立重开工程检查轨迹、对象关系 | 摘要摘句 |
| B1/B2 | [VibePrevisBench](https://arxiv.org/abs/2611.15789) | Scene Check与Screen Check分别测世界事实和画面实现 | 摘要摘句 |
| B1/B3 | [World Editing / IGMBench](https://arxiv.org/html/2610.02331v1) | 110任务、>1.1K行为标准；225保持性检查只覆盖30任务，集中L1 | 摘要＋保持性协议 |
| B2 | [RenderBench](https://arxiv.org/abs/2610.08684) | 配对真实目标与digital twin，12场景1496帧；不是任意真实世界真值 | 完整摘要 |
| B2 | [Proxy2World / ProxyBench](https://arxiv.org/abs/2609.35023) | 结构遵循/视觉质量；论文也提出方法，应双向引用 | 完整摘要 |
| B2/B3 | [PWM / CombatStateBench](https://arxiv.org/html/2609.10540v2) | 50视频；CountAcc按400帧、StateAcc按50死亡事件；94%/98%不能互换分母 | §5.1–5.2 |
| B2/B3 | [BoxWorld / PairedStateBench](https://arxiv.org/html/2610.36371v1) | 87cases、16场景族、37分支对；pair须两分支都满足后果 | Appendix C.2 |
| B2/B3 | [SimPWM](https://arxiv.org/abs/2611.32786) | 冻结物体proxy，看视频是否仍抬物；检验服从，不只检验视觉相似 | 完整摘要 |
| B3 | [Oneira / InteractionBench](https://arxiv.org/html/2610.01614v1) | 100interaction、50memory；记忆为两个segment、20秒，不能推广成无限期持久性 | §4.1 |
| B3 | [WorldRuler / RuleVerse及save-load](https://arxiv.org/html/2611.24869v2) | 规则/功能与恢复一致性分开；checkpoint保存内容必须报告 | §4.3、5.3 |
| B3 | [Paintress / Expedition-33](https://arxiv.org/abs/2611.28878) | 11静态场景×5路线×3缺席时长=165设置；相对各系统首次生成外观评分 | 完整摘要 |
| B3 | [MemoRenderer / CodeMemBench](https://arxiv.org/html/2611.37359v1) | 27静态/16动态；memory指标只用17/12合格case，两组均值等权 | Appendix E |
| B3 | [SceneMemBench](https://arxiv.org/abs/2611.31803) | 已见重访与跨视角恢复分开，控制轨迹漂移 | 摘要摘句 |
| B3 | [StrideWorld](https://arxiv.org/abs/2611.24408) | 固定初始几何和动作步幅参考，避免用生成结果拟合自己的参考 | 摘要摘句 |
| B3 | [WorldProbe](https://arxiv.org/abs/2610.39721) | 自适应探索、最长180秒；不是固定短路径评测 | 完整摘要 |
| B4 | [DemoFoundry](https://arxiv.org/abs/2611.34671) | 生成示范训练的机器人策略，比较raw simulation和等量真实示范 | 完整摘要 |
| B4 | [WorldOracle](https://arxiv.org/abs/2610.18826) | 预测与配对物理执行的对应；本身不等于policy training收益 | 摘要摘句 |

## 原有条目需要收紧的口径

- **GameLogicBench**：52.78%=任务解决率。tick-level assertions是判定方法。20个配置比较的是model–scaffold pair，不是单独模型。[§4.1、Table3](https://arxiv.org/html/2609.21562v2)
- **WorldBench**：约32%指required-item的judge分歧，实验围绕一个复杂voxel-world prompt；不能称通用3D任务失败率。[摘要](https://arxiv.org/abs/2610.10622)
- **StateWM**：50对/100clips，PairFollow=92%，PairStrict=90%；32→64→92对应不同条件。主评测的92%不能归因于独立的3D preview。[正文及Appendix F.1](https://arxiv.org/html/2610.26811v1)
- **WorldDraft**：432设置=48世界族×3proxy粒度×3外观条件，泄漏率必须带具体模型/条件。[摘要及评测](https://arxiv.org/abs/2611.16217)
- **WM^MLLM**：46次revisit和97次已通过检查的局部编辑来自258项测试的子集；全景版本保持不能被改写为任意3D世界物理状态保持。[摘要](https://arxiv.org/abs/2611.24193)

## 7.2 评测盲区

1. **可运行与正确后果分离。** 高平均transition accuracy也可能漏掉决定任务成功的少数事件。[Play-Adequacy](https://arxiv.org/abs/2607.14169)、[Events, Not Pixels](https://arxiv.org/abs/2610.29435)
2. **按改变字段评分。** 大量不变字段可能掩盖真正的状态更新失败。[ScratchWorld](https://arxiv.org/abs/2606.31689)
3. **自身历史不是外部真值。** 外观重访相似证明记得自己画过什么，不证明第一次画的就是真实场景；需与真实目标保真度分列。[Paintress](https://arxiv.org/abs/2611.28878)、[RenderBench](https://arxiv.org/abs/2610.08684)
4. **控制与记忆混杂。** 回不到同一视角时，不能直接归因于忘记；单纯scene similarity也可能让“不执行动作”得高分。[SceneMemBench](https://arxiv.org/abs/2611.31803)、[MIST](https://arxiv.org/abs/2610.23542)
5. **独立验证与代码身份。** 检查是否重开最终artifact、使用独立validator、固定revision、隔离求解者与判定器；报告执行失败和不可评分样本。[Asset4D-Bench](https://arxiv.org/abs/2611.33728)、[Real2SimLab](https://arxiv.org/abs/2611.34849)

**仍需补查：** 表中摘要摘句条目的完整protocol、数据划分、判定器校准、失败分母和代码版本。B4尤其需要固定policy/数据量/预算的消融；本轮没有复现任何基准。
