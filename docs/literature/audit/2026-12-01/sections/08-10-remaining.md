# Sec8–10及Introduction · 尚待展开的工作

[补漏总览](../section-gaps.md)

## Sec1

先修GameLogicBench分母。把“代码分离largely removes off-screen forgetting”收紧到可执行状态层；外观记忆、未建模对象和渲染不服从仍可能失败。Stage3保留为目标设计，不用产品功能公告推断内部架构。[GameLogicBench](https://arxiv.org/html/2609.21562v2)、[SimPWM](https://arxiv.org/abs/2611.32786)、[Paintress](https://arxiv.org/abs/2611.28878)

## Sec8

本轮只有跨节补查，**没有完成独立的应用实验系统检索**。建议按下游任务列“世界输入→生成/执行→实际使用者→评测收益”，避免再列一遍系统名称。

| 应用 | 优先补查 | 需要核实的结果 |
|---|---|---|
| 机器人数据与策略 | DemoFoundry、Mundo、BWM-Forge、SimPWM | 示范筛选、动作标签、训练数据量、真实机器人success，而非仅视频质量 |
| 驾驶仿真 | Apollo World、Artemis、BoschDreams-7V、CodeWAM | 多视角同步、闭环交通反馈、传感器帧率、实际规划栈接入 |
| 交互游戏 | Matrix4、Zing、GameAnything、GameDirector | 真实可玩性、按键延迟、状态错误、用户/agent任务 |
| 多人环境 | MASS、SWAM、CoCode-World、M2R | 多人独立动作、共享更新、多摄像头一致性分别验证 |

[DemoFoundry](https://arxiv.org/abs/2611.34671)、[Mundo](https://arxiv.org/abs/2611.37932)、[BWM-Forge](https://arxiv.org/abs/2611.16221)、[SimPWM](https://arxiv.org/abs/2611.32786)、[Apollo World](https://arxiv.org/abs/2611.36445)、[Artemis](https://arxiv.org/abs/2610.07031)、[BoschDreams-7V](https://arxiv.org/abs/2611.36334)、[CodeWAM](https://arxiv.org/abs/2611.32483)

现稿把Oneira、Mallea、EdenLive、Genie4等一起称作共享后端协调多个参与者，证据需要逐项补。项目页面演示多个视角或用户能分享作品，不自动等于并发的独立行动者共享可写状态。此项暂列“证据不足”，不能标成已证明错误或已证明成立。

## Sec9

挑战优先从Sec3–7的证据导出：不完全观测下的规则识别；未建模机制；后端和画面冲突；长期外观记忆与编辑失效；多写入者冲突；有限预算下验证覆盖。应把已有反例和本综述提出的研究方向分开。

## Sec10

待主体论点与范围确定后写。总结应说明目前代码/引擎承诺哪些变量，以及生成模型仍自由决定哪些细节；不把目标架构写成已解决的问题。
