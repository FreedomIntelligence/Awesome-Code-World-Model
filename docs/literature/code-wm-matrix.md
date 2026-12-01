# Code WM 机制矩阵

[返回文献目录](../../README.zh-CN.md)

按 Repo 的四个技术 part 展开六个已有比较样例；完整收录以README目录为准。“待查”表示尚未核准该字段，不表示系统不支持。定向正文阅读范围见文末，尚未复现实验。

## Sec 3 · World State Substrates

| 系统 | 持久状态 |
|---|---|
| [CWM](https://arxiv.org/abs/2608.25927) | 可执行状态与视觉状态分开表示 |
| [PWM](https://arxiv.org/abs/2609.10540) | 3D OBB、实体属性、关系与规则 |
| [State World Models](https://arxiv.org/abs/2610.26811) | 语义、空间事实与规则状态 |
| [Oneira](https://arxiv.org/abs/2610.01614) | 包含实体与属性的世界状态表 |
| [WorldRuler](https://arxiv.org/abs/2611.24869) | 3D 规则图、实体状态与感知绑定 |
| [Matrix-Game 4.0](https://arxiv.org/abs/2610.27999) | 引擎持有游戏实体、属性与交互规则 |

## Sec 4 · World Dynamics and Control

| 系统 | 程序获取 | 执行机制 |
|---|---|---|
| [CWM](https://arxiv.org/abs/2608.25927) | 扩展已有引擎与 proxy primitives；并非全部从零生成 | agent 处理高层决策，代码执行频繁的状态更新 |
| [PWM](https://arxiv.org/abs/2609.10540) | 视觉布局初始化，agent 将世界规格写成引擎可读程序 | 轻量引擎检查动作并提交规则后果 |
| [State World Models](https://arxiv.org/abs/2610.26811) | coding agent 编写类型化世界定义 | 运行时先执行规则，再进行视觉生成 |
| [Oneira](https://arxiv.org/abs/2610.01614) | agent 规划交互并维护可扩展世界状态 | 确定性表更新与视觉补全分工 |
| [WorldRuler](https://arxiv.org/abs/2611.24869) | 将可配置规则组织为执行图；生成细节继续核查 | 执行规则所规定的状态变化 |
| [Matrix-Game 4.0](https://arxiv.org/abs/2610.27999) | coding agent 修改已有游戏代码与场景 | 引擎确定动作后果，agent 改写玩法 |

## Sec 5 · Generative Neural Rendering

| 系统 | 渲染接口 |
|---|---|
| [CWM](https://arxiv.org/abs/2608.25927) | 状态编译为粗 proxy 视频，并结合文本条件 |
| [PWM](https://arxiv.org/abs/2609.10540) | 投影控制信号，配合时序历史和几何对齐外观记忆 |
| [State World Models](https://arxiv.org/abs/2610.26811) | 规则约束下的条件编译与冻结视频渲染器 |
| [Oneira](https://arxiv.org/abs/2610.01614) | 状态派生的粗视觉条件；完整接口留待 Sec 5 |
| [WorldRuler](https://arxiv.org/abs/2611.24869) | 与规则图关联的视频生成；条件格式继续核查 |
| [Matrix-Game 4.0](https://arxiv.org/abs/2610.27999) | 低模 proxy、动态语义条件与自回归视频 |

## Sec 6 · Closing the Loop

| 系统 | 反馈或编辑 | 运行条件 |
|---|---|---|
| [CWM](https://arxiv.org/abs/2608.25927) | 反馈改变哪些字段仍需专项核查 | 代码、agent 和渲染的频率分离；端到端性能待专项比较 |
| [PWM](https://arxiv.org/abs/2609.10540) | 渲染记忆更新与世界规则回写分开记录 | 分块自回归渲染；实时性待专项比较 |
| [State World Models](https://arxiv.org/abs/2610.26811) | 接受规则兼容的观察更新，不推翻已确定的规则结果 | 规则与回写顺序已查；在线编辑和时延另行核查 |
| [Oneira](https://arxiv.org/abs/2610.01614) | 注册新实体；移动对象在视野内静止后可重新注册 | 本轮未核查端到端时延 |
| [WorldRuler](https://arxiv.org/abs/2611.24869) | 更新实例绑定和局部几何，区分规则结果与视觉证据 | 保存恢复相关机制已定向阅读；时延待查 |
| [Matrix-Game 4.0](https://arxiv.org/abs/2610.27999) | 已读流程为引擎到渲染；不据此推断感知回写能力 | 交互性能需分别读取吞吐率与按键到显示延迟 |

感知注册、外观记忆和规则变更按变量与接受条件分别比较。机制矩阵是已有样例，不作为repo完整收录清单。

<a id="evidence"></a>

## 来源核查范围

以下列出当前repo位置与已读证据。目录位置不代替原文核查深度。

<a id="p-2608-25927"></a>

### CWM

[Code World Model: Coding Agent as World Brain](https://arxiv.org/abs/2608.25927)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 5](../../README.zh-CN.md#papers-sec-05)。

- [§3.1、§4.1](https://arxiv.org/html/2608.25927v1) · 定向正文

<a id="p-2609-10540"></a>

### PWM

[Programmable World Model](https://arxiv.org/abs/2609.10540)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [§4.1–4.2、§4.4.2](https://arxiv.org/html/2609.10540v2) · 定向正文

<a id="p-2610-26811"></a>

### State World Models

[State World Models: Execute the Rules, Generate the Pixels](https://arxiv.org/abs/2610.26811)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 6](../../README.zh-CN.md#papers-sec-06)、[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [摘要、附录 F.1；结合既有主库机制记录](https://arxiv.org/html/2610.26811v1) · 定向正文

<a id="p-2610-01614"></a>

### Oneira

[Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614)

Repo 目录位置：[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 6](../../README.zh-CN.md#papers-sec-06)、[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [§3.2、式 5–7](https://arxiv.org/html/2610.01614v1) · 定向正文

<a id="p-2611-24869"></a>

### WorldRuler

[WorldRuler: Interactive World Modeling under Configurable Rules](https://arxiv.org/abs/2611.24869)

Repo 目录位置：[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 6](../../README.zh-CN.md#papers-sec-06)、[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [§3.2–3.3、§5.3](https://arxiv.org/html/2611.24869v2) · 定向正文

<a id="p-2610-27999"></a>

### Matrix-Game 4.0

[Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds](https://arxiv.org/abs/2610.27999)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 6](../../README.zh-CN.md#papers-sec-06)。

- [§2、§5、§6.4](https://arxiv.org/html/2610.27999v1) · 定向正文

<a id="p-2611-25838"></a>

### ContextRenderer

[ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds](https://arxiv.org/abs/2611.25838)

Repo 目录位置：[Sec 5](../../README.zh-CN.md#papers-sec-05)。

- [§3.1–3.2](https://arxiv.org/html/2611.25838v1) · 定向正文

上游引擎提供状态；该论文贡献主要在渲染端

<a id="p-2611-32445"></a>

### M2R

[A Mesh to Remember: Persistent Appearance for Interactive Video Worlds](https://arxiv.org/abs/2611.32445)

Repo 目录位置：[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 6](../../README.zh-CN.md#papers-sec-06)。

- [v1 摘要、作者论文 §4](https://arxiv.org/abs/2611.32445v1) · 定向正文

外观持久性与动力学正确性需要分别评价

<a id="p-2609-21562"></a>

### GameLogicBench

[GameLogicBench: Evaluating Coding Agents on Runtime Game Logic with Tick-Level State Assertions](https://arxiv.org/abs/2609.21562)

Repo 目录位置：[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [§4.1、§6](https://arxiv.org/html/2609.21562v2) · 定向正文

任务解决率与 tick 断言通过率不是同一个指标

<a id="p-2611-16217"></a>

### WorldDraft

[WorldDraft: If Code Builds the World, Can Video Models Just Render It?](https://arxiv.org/abs/2611.16217)

Repo 目录位置：[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [§3.3–3.4、§5.2、表 1](https://arxiv.org/html/2611.16217v1) · 定向正文

必须保留 proxy 粒度、模型和冲突外观等实验条件

<a id="p-2606-20545"></a>

### WRBench

[Current World Models Lack a Persistent State Core](https://arxiv.org/abs/2606.20545)

Repo 目录位置：[Sec 7](../../README.zh-CN.md#papers-sec-07)。

- [摘要](https://arxiv.org/abs/2606.20545) · 摘要

目前仅摘要核查，指标与协议需要阅读全文

<a id="p-2402-12275"></a>

### WorldCoder

[WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://arxiv.org/abs/2402.12275)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 4](../../README.zh-CN.md#papers-sec-04)。

- [§2.1–2.2、AlfWorld 实验](https://arxiv.org/html/2402.12275v3) · 定向正文

综述可聚焦视觉世界，但该工作并不只包含二维网格任务

<a id="p-2505-10819"></a>

### PoE-World

[PoE-World: Compositional World Modeling with Products of Programmatic Experts](https://arxiv.org/abs/2505.10819)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 4](../../README.zh-CN.md#papers-sec-04)。

- [§2、§3.1–3.2](https://arxiv.org/html/2505.10819v4) · 定向正文

程序化表示不等于确定性模型；这里使用结构化对象观测

<a id="p-2611-07867"></a>

### PlayGen2

[PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State](https://arxiv.org/abs/2611.07867)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)、[Sec 3](../../README.zh-CN.md#papers-sec-03)、[Sec 4](../../README.zh-CN.md#papers-sec-04)、[Sec 5](../../README.zh-CN.md#papers-sec-05)、[Sec 6](../../README.zh-CN.md#papers-sec-06)。

- [§2.2、§3.1–3.2](https://arxiv.org/html/2611.07867v1) · 定向正文

局部处理区域外的对象被保留，但不持续模拟

<a id="p-2608-15265"></a>

### VibeWorlding

[VibeWorlding: Can Multimodal Agents Construct 3D Open Worlds End-to-End?](https://arxiv.org/abs/2608.15265)

Repo 目录位置：保留来源，尚未归入技术part。

- [§2.1–2.2](https://arxiv.org/html/2608.15265v2) · 定向正文

建造回合与世界自身的仿真时间分开评价

<a id="p-2602-09856"></a>

### Code2World

[Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856)

Repo 目录位置：[Sec 2](../../README.zh-CN.md#papers-sec-02)。

- [§3、式 1](https://arxiv.org/html/2602.09856v1) · 定向正文

代码作为观测表示，不自动证明存在持久规则执行器
