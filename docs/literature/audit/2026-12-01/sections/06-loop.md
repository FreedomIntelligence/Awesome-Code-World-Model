# Sec6 · Closing the Loop

[补漏总览](../section-gaps.md)

## 6.1 观察与回写

建议用“字段→提出者→检查者→提交条件→持久位置→失败方式”组织。至少区分状态/几何写回、外观记忆写入、程序修复三类。Oneira的停稳位置再登记，StateWM的规则兼容观察更新，Paintress的外观写入不是同一类权限。[Oneira §3.2](https://arxiv.org/html/2610.01614v1)、[StateWM](https://arxiv.org/html/2610.26811v1)、[Paintress](https://arxiv.org/abs/2611.28878)

ATAS是镜头生成/事件记忆的对照，不以此证明实时交互世界支持任意运行时回写。新候选AgiWorld可补生成关键帧到空间记忆再到agent状态的链路，但需继续查其误差门控。[ATAS](https://arxiv.org/abs/2610.20571)、[AgiWorld](https://arxiv.org/abs/2611.02341)

## 6.2 编辑与恢复

| 编辑对象 | 补充来源 | 要比较的保持性 |
|---|---|---|
| 世界规则/机制 | World Editing/IGMBench | 改对目标规则，非目标行为是否不变 |
| 场景图与几何程序 | Code4Scene、3DCodeEdit、BlenderFORGE | 对象关系、静态物理、非目标对象是否保留 |
| 持久城市/区域状态 | CityCode、WorldStream | 实体ID、版本、边界约束和已访问编辑 |
| 全景像素状态 | WM^MLLM | 同revision的重访、编辑区域外像素 |
| 世界运行checkpoint | WorldRuler | 状态、外观上下文、进度是否一起恢复 |

[World Editing](https://arxiv.org/html/2610.02331v1)、[Code4Scene](https://arxiv.org/abs/2609.36777)、[3DCodeEdit](https://arxiv.org/abs/2610.38231)、[BlenderFORGE](https://arxiv.org/abs/2611.10768)、[CityCode](https://arxiv.org/abs/2610.18342)、[WorldStream](https://arxiv.org/abs/2610.28827)、[WM^MLLM](https://arxiv.org/abs/2611.24193)、[WorldRuler](https://arxiv.org/html/2611.24869v2)

World Editing的225个regression checks覆盖30个任务，主要在L1；“编辑保持性”不是全部110项任务、全部深度的穷尽保证。INC的memory transplant是GUI记忆实验，不能写作“neural 3D substrate的物体替换”。[World Editing §3/Appendix B](https://arxiv.org/html/2610.02331v1)、[INC §5.3](https://arxiv.org/html/2611.32811v1)

WorldRuler joint checkpoint的Consistency为98.17%，而post-load RSR/FCR分别54.36/47.89；不能把前者改写成100%确定性逐像素replay。应列checkpoint保存内容和每个指标对象。[WorldRuler §5.3 Table4](https://arxiv.org/html/2611.24869v2)

## 6.3 实时操控

保留Matrix4、Zing、EdenLive、StreamRender-H3的系统路径；逐项标硬件。Zing报告的配置分离DiT与编码/解码，不能读成单GPU速度。StreamRender-H3的render step与VAE decode也有不同GPU条件。[Zing](https://arxiv.org/abs/2611.27336)、[StreamRender-H3](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/)

**仍需补查：** 正在运行时编辑何时生效、排队/并发冲突、失败回滚、多人写入顺序。这些常是工程推断，应在未公开时写“未说明”，不能从shared state一词推断实现。
