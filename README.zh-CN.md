<a id="code-world-models"></a>
<div align="center">

<a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="Toward Programmable World Models — State, Dynamics, and Rendering Beyond Video Generation" src="assets/banner-light.svg" width="100%">
  </picture>
</a>

# Awesome Code World Models

<p>
  <strong>Toward Programmable World Models</strong> · <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">项目主页 ↗</a> · <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/">交互图谱 ↗</a> · <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<!-- BADGES:BEGIN -->

[![Project Page](https://img.shields.io/badge/Project%20Page-Live-18181b?style=flat-square&labelColor=000000)](https://freedomintelligence.github.io/Awesome-Code-World-Model/) [![Interactive Atlas](https://img.shields.io/badge/Interactive%20Atlas-522%20Sources-18181b?style=flat-square&labelColor=000000)](https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/) [![Survey PDF coming soon](https://img.shields.io/badge/Survey%20PDF-Coming%20Soon-27272a?style=flat-square&labelColor=000000)](#research-series) [![GitHub stars](https://img.shields.io/github/stars/FreedomIntelligence/Awesome-Code-World-Model?style=flat-square&logo=github&labelColor=000000&color=27272a)](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/stargazers) [![PRs welcome](https://img.shields.io/badge/PRs-Welcome-27272a?style=flat-square&labelColor=000000)](CONTRIBUTING.md)

<!-- BADGES:END -->

</div>

<a id="motivation"></a>
<a id="research-series"></a>
<a id="upcoming-releases"></a>
## 系列工作

仅靠局部连贯的视频帧并不能保证视野外的状态持续留存或约束后续动作。**可编程世界模型（Programmable World Models）**将关键状态变量与状态转移规则显式化为可执行程序、物理求解器或原生 3D/4D 空间载体，同时保留生成式神经渲染器负责视觉外观与精细动态合成。基于双时间尺度操作契约，本仓库系统梳理 **Stage 1** 隐式神经/视频世界模型、**Stage 2** **代码世界模型（核心重点）**，以及面向 **Stage 3** 可学习且经现实校准的可编程世界模型前沿方向。

> [!NOTE]
> **我们的目标** — 尽管代码世界模型发展迅速，但当前领域仍较为碎片化，从编码智能体、可执行状态引擎到渲染器之间缺乏统一且可自适应的工作接口。我们希望通过这一系列开源工作，为该领域建立清晰的研究脉络，并推动形成**统一、自适应的接口规范与评测标准**。

| 工作 | 核心内容 | 状态 |
|---|---|---|
| **01&nbsp;·&nbsp;综述与图谱** | 三阶段演化；状态、动力学、渲染与闭环机制；评测与共享文献库。 | [交互主页&nbsp;↗](https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/)<br>综述&nbsp;PDF&nbsp;*（即将发布）* |
| **02&nbsp;·&nbsp;评测基准** | 面向可执行动力学、状态保真度与可渲染世界仿真的标准化评测套件。 | `推进中` |
| **03&nbsp;·&nbsp;开源模型** | 开源建模方法、后训练配方与代码世界模型权重。 | `推进中` |

> **欢迎合作与贡献：** 欢迎提交 PR、推荐论文以及开展研究合作。请联系 [@YihDu](https://github.com/YihDu) 和 [@MichaelCao0](https://github.com/MichaelCao0)，或在 [GitHub](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/issues) 提交 Issue 参与讨论。

<a id="contents"></a>
<a id="taxonomy"></a>
## 分类与导航

<p align="center">
  <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">
    <img src="assets/taxonomy-overview.png" alt="可编程与代码世界模型全景分类图：覆盖世界状态载体（§3）、动力学与控制（§4）、生成式神经渲染（§5）、闭环回写与编辑（§6）与下游应用（§8）" width="96%">
  </a>
  <br>
  <em>代表性系统与组件按核心承担接口（§3–§6）与下游应用场景（§8）的综述全景谱系图。完整 10 张论文图表与交互式文献图谱请见<a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">项目主页 ↗</a>。</em>
</p>

<!-- NAVIGATION:BEGIN -->

[全量文献库](docs/literature/library.md) · [机制矩阵](docs/literature/code-wm-matrix.md) · [Repo 条目与各 part 核查](docs/literature/repo-check.md) · [稿件文献对齐](docs/literature/tex-alignment.md) · [LLM 摘要 (`llms.txt`)](llms.txt) · [完整 LLM 文献包](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt)

| Repo Part | 组织重点 | 核心问题 | 来源数 |
|---|---|---|---:|
| **[Sec 2 · 基础与范式演化](#papers-sec-02)** | 三阶段总览 | 端到端视频、Code WM 与新型解耦组件如何联系？ | **51** |
| **[Sec 3 · 世界状态载体](#papers-sec-03)** | 状态载体 | 哪些事实跨帧持久存在，以什么粒度存储？ | **75** |
| **[Sec 4 · 世界动力学与控制](#papers-sec-04)** | 执行与状态决定权 | 谁计算动作后果，冲突时采用哪个状态？ | **89** |
| **[Sec 5 · 生成式神经渲染](#papers-sec-05)** | 条件接口与外观 | 世界状态如何约束持续生成的外观？ | **97** |
| **[Sec 6 · 闭环](#papers-sec-06)** | 反馈、编辑与操控 | 观察与在线编辑可以改变运行中世界的哪些部分？ | **68** |
| **[Sec 7 · 评测与基准](#papers-sec-07)** | B1–B4 评测体系 | 基准测试哪个环节，使用什么条件和指标？ | **105** |

保留已确认的 Sec 2–7 标题与四个技术主体；repo 条目按实际贡献组织，对照来源单列。各 part 内按来源去重，数量包含其对照文献。

<!-- NAVIGATION:END -->

<!-- FRAMEWORK:BEGIN -->

### 综述核心框架：三阶段职责划分、双时间尺度契约与评测通道

**什么是代码世界模型（Code World Model, CWM）？** 在**可编程世界模型（Programmable World Models）**谱系下，代码世界模型（Stage 2，如 CWM、PWM、BoxWorld、State World Models、Oneira、WorldRuler、Matrix-Game 4.0）在生成式神经渲染之前先由可执行程序、类型化状态表或 3D 代理引擎权威计算世界状态转移。Sec 2 形式化了双时间尺度操作契约（`s̃_{t+1} ~ F_{k(t)}(s_t, a_t)` → `c_{t+1} = Π(s̃_{t+1}, v_{t+1})` → `o_{t+1} = R_θ(c_{t+1}, h_t, r_t)` → `s_{t+1} = Γ(s̃_{t+1}, Φ(o_{t+1}); F_{k(t)})`，配合外层慢速规则修订 `M`）。

| 阶段 | 状态与动力学职责 | 核心瓶颈 |
|---|---|---|
| **Stage 1 · Implicit Neural** | 帧历史或潜变量；隐式主干网络承担转移（如 Genie 4、DreamDojo、GameNGen） | 视野外持续演化与实体状态不可直接编辑（WBench-Long 长时一致性 82.5% → 19.4%） |
| **Stage 2 · Code WMs (Focus)** | 可执行代码或几何代理；程序/引擎确定性执行规则（如 CWM、PWM、State World Models、WorldRuler、Matrix-Game 4.0） | 代码自动编写脆弱性与白模外观泄漏（WorldState-Bench 反事实规则遵循率 32% → 92%） |
| **Stage 3 · Learnable (Outlook)** | 共享显式 3D/4D 或实体状态；学习型动力学与在线校准修订（如 PlayGen2、MASS、UniState、PointWorld、PRIO） | 开放世界下端到端统一的闭环状态权威机制 |

Stage 3 代表面向未来的架构远景与前沿组件突破，而非单一已完全闭环的开放世界成品系统。

| 技术主体 | 核心接口与比较维度 |
|---|---|
| Sec 3 · World State Substrates | 显式状态表与白模代理、原生 3D/4D 空间载体、承诺粒度与视野外持久性 |
| Sec 4 · World Dynamics and Control | 程序/引擎执行、学习型 3D/4D 动力学、MLLM 控制与状态冲突权威归属 |
| Sec 5 · Generative Neural Rendering | 条件投影接口 `Π`、3D 外观记忆 `r_t`、因果流式训练与抗代理泄漏不变性 |
| Sec 6 · Closing the Loop | 观测回写门控 `Γ`、局部世界编辑与存取档一致性、双时间尺度实时操控 `M` |

Sec 7 按**三类证据通道**审视基准——**Channel 1** 观测帧（`o_t`）、**Channel 2** 运行时/编辑/回写检验（`s_t, F_k, Γ, M`）与 **Channel 3** 闭环策略与外部实测（`π`），配合**层间故障归因法则**与**六项跨阶段最小汇报清单**（下方目录沿用 **B1–B4** 分面索引）。

详细比较见 [Code WM 机制矩阵](docs/literature/code-wm-matrix.md) · 机器可读数据：[`data/papers.json`](data/papers.json)、[`papers.bib`](papers.bib)、[`llms.txt`](llms.txt)、[完整 `llms-full.txt`](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt) · 覆盖与核查见[Repo 核查](docs/literature/repo-check.md)。

<!-- FRAMEWORK:END -->

<a id="paper-collection"></a>
## 文献目录

<!-- CATALOG:BEGIN -->

**522 条主库来源** · 截止 **2026-12-19** · **304 条**按贡献进入各 part。其余来源继续保留，见[全量索引](docs/literature/library.md)。

目录收录系统、组件、基准，并明确标注机制或范围对照。逐条检查及待处理的题录更新见[Repo 核查](docs/literature/repo-check.md)。

<a id="papers-sec-02"></a>

### Sec 2 · 基础与范式演化

*端到端视频、Code WM 与新型解耦组件如何联系？*

[2.1 问题定义、行为探针与范围](#papers-sec-2-1) · [2.2 从端到端视频到 Code WM 及后续方向](#papers-sec-2-2) · [2.3 双时间尺度引擎形式化](#papers-sec-2-3)


<a id="papers-sec-2-1"></a>

#### 2.1 · 问题定义、行为探针与范围

*定义状态、转移、观测与纳入边界。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation (Code World Models Survey)** | 系统综述将可执行代码表示与生成式视频耦合的代码世界模型，围绕代码承担的六大职责梳理系统架构与权衡，并按评测职责与四类失败归因组织现有基准。 | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **From Pixels to States: Rethinking Interactive World Models as Game Engines** | 以游戏引擎的"动作—状态—观测"循环为视角综述交互式游戏世界模型，并发布带状态标注的《黑神话：悟空》数据引擎。 | [PDF](https://arxiv.org/abs/2607.14076) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | 结合因果视频世界建模、交互控制与 agent 调度，支持持续探索；其视频生成机制与可执行场景程序需分别讨论。 | [PDF](https://arxiv.org/abs/2607.07534) |
| `2025` | **Introducing Odyssey-2: A General-Purpose World Model** | 官方发布的因果自回归视频世界模型，可用实时文本操控；作为交互视频对照，内部状态实现未完整披露。 | [Project](https://odyssey.systems/introducing-odyssey-2) |
| `2024` | **Genie: Generative Interactive Environments** | 从无标签视频学习潜在动作空间和动作条件视频动力学，作为早期生成式交互环境的对照。 | [PDF](https://arxiv.org/abs/2402.15391) |
| `2024` | **Video generation models as world simulators (Sora)** | 技术报告介绍时空视频 patch 上的扩散 Transformer 扩展，展示模拟能力，并明确物理交互和物体状态一致性的局限。 | [Project](https://openai.com/index/video-generation-models-as-world-simulators/) |
| `2023` | **Mastering Diverse Domains through World Models (DreamerV3)** | DreamerV3 是经典的隐式潜变量世界模型，将观测压缩为学习式潜状态并在想象轨迹中跨领域训练策略。 | [PDF](https://arxiv.org/abs/2301.04104) |
| `2018` | **World Models (World Models (Ha & Schmidhuber))** | 经典隐空间世界模型奠基作，用 VAE 压缩视觉帧并由循环网络 MDN-RNN 学习潜状态演化。 | [PDF](https://arxiv.org/abs/1803.10122) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model (PlaySmith)** | 从浏览器游戏交互构建持久视觉观察器、可执行预测器与 rollout 控制器；其动力学贡献与生成式渲染分别讨论。 | [PDF](https://arxiv.org/abs/2611.35702) |
| `2026` | **Do We Still Need Reinforcement Learning When We Can Read the World Model?** | 研究让编码智能体直接阅读可读环境源码（readable world models）以归纳并迭代修正可执行策略规则，无需任务特定 RL 训练即可匹敌或超越传统 RL。 | [PDF](https://arxiv.org/abs/2611.34656) |
| `2026` | **Interactive Neural Computers** | INC 研究神经桌面／GUI 仿真中的持久模块化记忆及记忆移植，作为空间世界的范围对照。 | [PDF](https://arxiv.org/abs/2611.32811) |
| `2026` | **Twin: Playing an Unknown Game with a Test-Time Digital Twin** | Twin 在测试时构建数字孪生，并在未知游戏中选择动作前检查历史转移。 | [PDF](https://arxiv.org/abs/2608.14490) |
| `2026` | **Code2World: A GUI World Model via Renderable Code Generation** | Code2World 结合 AndroidCode、视觉修订与渲染感知学习，生成下一屏 GUI 代码。 | [PDF](https://arxiv.org/abs/2602.09856) |
| `2025` | **Web World Models** | Web World Models 以类型化 Web 状态和代码定义的规则，支撑持久的生成式世界。 | [PDF](https://arxiv.org/abs/2512.23676) |
| `2025` | **CWM: An Open-Weights LLM for Research on Code Generation with World Models (Meta FAIR CWM)** | Meta FAIR 推出的开源权重代码大模型，基于 Python 执行轨迹训练以推理程序行为；收录于此用于与交互式代码世界模型（CWM）做术语消歧。 | [PDF](https://arxiv.org/abs/2510.02387) |
| `2025` | **PoE-World: Compositional World Modeling with Products of Programmatic Experts** | PoE-World 将多个程序化专家组合为随机世界模型，支持预测与规划。 | [PDF](https://arxiv.org/abs/2505.10819) |
| `2025` | **Text2World: Benchmarking Large Language Models for Symbolic World Model Generation** | Text2World 以多样化域和执行指标评价文本到 PDDL 世界模型的生成。 | [PDF](https://arxiv.org/abs/2502.13092) |
| `2024` | **Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents (WebDreamer)** | WebDreamer 直接让 LLM 作为世界模型预测候选网页动作的自然语言结果，在执行不可逆操作前进行基于模型的规划比较。 | [PDF](https://arxiv.org/abs/2411.06559) |
| `2024` | **Can Language Models Serve as Text-Based World Simulators? (ByteSized32-State-Prediction)** | 范式关键诊断：评测大模型在 32 个文本游戏中直接预测 JSON 状态转移，揭示缺少代码执行器时的计数与规则漂移。 | [PDF](https://arxiv.org/abs/2406.06485) |
| `2024` | **Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search (GIF-MCTS)** | GIF-MCTS 根据描述、离线转移数据和执行反馈，搜索可执行的 Python 世界模型。 | [PDF](https://arxiv.org/abs/2405.15383) |
| `2024` | **WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment** | WorldCoder 从交互中合成 Python 转移与奖励模型，将模型一致性与乐观规划结合。 | [PDF](https://arxiv.org/abs/2402.12275) |
| `2023` | **Reasoning with Language Model is Planning with World Model (RAP)** | 范式核心代表：在无中间可执行程序的情况下，直接用提示大模型预测文本下一状态并配合 MCTS 搜索规划。 | [PDF](https://arxiv.org/abs/2305.14992) |
| `2020` | **Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model (MuZero)** | 无需解码像素观测、在价值等价潜空间内规划的里程碑世界模型。 | [PDF](https://doi.org/10.1038/s41586-020-03051-4) |
| `2019` | **Learning Latent Dynamics for Planning from Pixels (PlaNet)** | 从像素学习紧凑循环潜状态动力学并执行在线规划的经典世界模型。 | [PDF](https://proceedings.mlr.press/v97/hafner19a.html) |
| `1998` | **Planning and Acting in Partially Observable Stochastic Domains (POMDP)** | 部分可观测随机环境中信念状态规划的奠基性形式化框架。 | [PDF](https://doi.org/10.1016/S0004-3702(98)00023-X) |
| `1991` | **Dyna, an Integrated Architecture for Learning, Planning, and Reacting** | 融合真实交互与内部世界模型模拟规划的奠基性架构。 | [PDF](https://doi.org/10.1145/122344.122377) |

</details>


<a id="papers-sec-2-2"></a>

#### 2.2 · 从端到端视频到 Code WM 及后续方向

*Stage 1 提供背景，Stage 2 Code WM 是重点，Stage 3 描述目标架构与逐渐成熟的组件。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | 发布 HiDream-O1-Video 与可编程世界模型 HiDream-A1：后者由编码智能体构建并修改可执行环境（实体状态、物理参数与行为规则），以语义推演引导视频扩散并结合实体锚定 World Memory，同时提出覆盖 38 类 1,064 回合的 API World Bench。 | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation (Code World Models Survey)** | 系统综述将可执行代码表示与生成式视频耦合的代码世界模型，围绕代码承担的六大职责梳理系统架构与权衡，并按评测职责与四类失败归因组织现有基准。 | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **Astraverse: Programming Worlds** | 结合结构化编程接口与交互式生成仿真的可编程世界演示系统。 | [PDF](https://research.google/conferences-and-events/google-at-neurips-2026-atlanta/) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Code2Worlds: Empowering Coding LLMs for 4D World Generation** | Code2Worlds 生成用于四维仿真的物体与场景程序，并结合 Blender 动力学与视觉运动反馈。 | [PDF](https://arxiv.org/abs/2602.11757) |
| `2024` | **Diffusion Models Are Real-Time Game Engines (GameNGen)** | 纯帧空间神经游戏引擎代表，基于近期帧历史与动作条件扩散模型实时模拟 DOOM，无显式代码状态。 | [PDF](https://arxiv.org/abs/2408.14837) |
| `2024` | **GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning** | 离线先驱：由 GPT 编写 Blender 物理脚本预渲染深度与边缘序列，引导单段视频扩散生成（无在线交互闭环）。 | [PDF](https://openaccess.thecvf.com/content/CVPR2024W/CVPM/html/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.html) |
| `2024` | **SceneCraft: An LLM Agent for Synthesizing 3D Scene as Blender Code** | SceneCraft 将场景蓝图转为 Blender 代码，并利用渲染反馈迭代修正。 | [PDF](https://arxiv.org/abs/2403.01248) |
| `2023` | **Combining Functional and Automata Synthesis to Discover Causal Reactive Programs (AutumnSynth)** | AutumnSynth 交替合成转移函数与自动机，恢复包含潜在状态的响应式程序。 | [PDF](https://doi.org/10.1145/3571249) |
| `2017` | **Game Engine Learning from Video** | 从视频中学习可执行的游戏引擎规则，以未来状态预测和 agent 训练进行评价。 | [PDF](https://www.ijcai.org/proceedings/2017/518) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Genie 4 is now available** | 支持实时文本操控与原生音频的交互世界产品发布；内部状态与动力学架构尚未公开。 | [Project](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) |
| `2026` | **Atlas: A World Model for Spatial Intelligence** | 融合持久三维空间结构与交互视觉生成的空间智能世界模型。 | [PDF](https://worldlabs.ai/blog/atlas) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS 将学习的权威 typed-state 更新器与视图渲染分离；主对比为多人 Snake，另有跨游戏和扩展性实验。 | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos** | 基于大规模人类视频预训练并支持蒸馏流式推理的通用机器人世界模型。 | [PDF](https://proceedings.mlr.press/v306/gao26q.html) |
| `2025` | **RTFM: A Real-Time Frame Model** | 通过位姿索引历史帧实现视角一致实时交互渲染的帧模型。 | [PDF](https://worldlabs.ai/blog/rtfm) |
| `2025` | **Genie 3: A new frontier for world models** | 支持分钟级实时交互导航与提示控制的通用视频世界模型。 | [PDF](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) |

</details>


<a id="papers-sec-2-3"></a>

#### 2.3 · 双时间尺度引擎形式化

*区分快速状态执行与渲染，以及较慢的语义编辑。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | Zing-1.0 由可执行引擎按世界规则解析玩家动作并生成代理视频，交由与仿真更新同步的分块因果流式渲染器生成可玩画面。 | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | 生成式渲染器把上游参考视频、目标首帧和提示转换为增强视频；状态和规则由上游程序维护。官方还提供从提示生成可玩游戏的 skill 与工作台。 | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | three.js 游戏引擎维护地图、规则和状态，并根据玩家输入推进；语义帧连接引擎和流式 MiniMax-H3 渲染器，构成执行式模拟与生成外观分离的系统。 | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Roblox Reality Hybrid Architecture: Democratizing Photorealistic Multiplayer Gaming (Roblox Hybrid)** | 将权威游戏引擎与逼真神经渲染结合的工业级多人混合世界架构。 | [PDF](https://about.roblox.com/newsroom/2026/04/roblox-reality-hybrid-architecture-democratizing-photorealistic-multiplayer-gaming) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Streaming Code World Model (Streaming CWM)** | CWM 的因果流式实现：报告配置中单 H200 用 5.1 秒生成 0.71 秒视频块，尚非实时交互。 | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |

</details>

[↑ 返回总览](#contents)

<a id="papers-sec-03"></a>

### Sec 3 · 世界状态载体

*哪些事实跨帧持久存在，以什么粒度存储？*

[3.1 符号表、包围盒与白模代理](#papers-sec-3-1) · [3.2 原生 3D、4D 与多模态空间表示](#papers-sec-3-2) · [3.3 状态承诺粒度与视野外持久性](#papers-sec-3-3)


<a id="papers-sec-3-1"></a>

#### 3.1 · 符号表、包围盒与白模代理

*比较状态字段和可执行场景表示，同时收录相关构建接口。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **MosaicPFN: Behavioral Operator Tables for Agent World Modeling** | MosaicPFN 将有限状态对象的局部转移规则表示为行为算子查找表，利用合成交互系统预训练的先验拟合网络单次前向推断交互依赖与缺失规则行，并支持跨布局规则迁移复用。 | [PDF](https://arxiv.org/abs/2612.28765) |
| `2026` | **Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness (CEVR)** | 提出代码作为可执行视觉表示（CEVR）与 Image-to-Code-to-Image 编码智能体 harness，在显式对象、灯光与相机场景程序层实现可验证、可纠错的逼真图像生成。 | [PDF](https://arxiv.org/abs/2612.27210) |
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | 基于持久可执行代码世界的多智能体长视频生成框架（WorldMax）：将条件划分为粗 proxy 视频（几何/运动）、参考图（静态外观）与文本（语义）三通道，并依据 3D 前景重叠确定性推导镜头并行/串行依赖。 | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | 将编码智能体与参考视频模型围绕可验证可编辑 3D 场景程序耦合：把平面图编译为 Depth-UV-Front（DUVF）proxy 视频，配合区域路由参考条件与按持久 3D ID 缓存的对象级回访记忆。 | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | 将小说到电影生成重构为“可执行世界演化 + 相机观测”：由动态世界图编译统一时间线 3D 模拟器输出各机位 proxy 观测以锚定多镜头外观生成，并提出六维世界持久性评测基准 SceneWorldBench。 | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | JiT-World 将后台编码智能体的按需场景/NPC 程序构建与四步因果流式视频渲染器通过遮挡感知 2D 包围盒相连：引擎在用户到达前异步生成 3D 盒世界与可执行的 NPC 交互程序，投影为 2D 盒条件并结合相机位姿检索的历史片段渲染，且直接用真实视频追踪的 2D 盒轨迹训练，无需配对 3D 网格资产。 | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic** | ArtiLogic 根据产品说明书与图像自动生成兼具几何铰接结构与物理可执行控制逻辑（工作模式与装配状态依赖）的 3D 交互家电仿真资产。 | [PDF](https://arxiv.org/abs/2612.20635) |
| `2026` | **Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning** | 将语义世界建模与几何重建耦合以从剪辑跳切电影中恢复共享 3D 世界：VLM 通过渲染对比构建初始可编程世界，再结合跨镜头对象身份与场景方向约束及点云/视频补全迭代精修。 | [PDF](https://arxiv.org/abs/2612.16144) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | 用紧凑视觉 DSL 程序统一编码实体身份、位置、运动、时序、叠层与相机运动，经确定性编译栅格化为可预览可编辑控制视频以驱动 LoRA 微调的视频扩散模型。 | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | 由协同 MLLM 智能体将全部 1,006 个 ScanNet++ 真实多视角扫描重建为可编辑的部件级场景程序（物体、部件、关节与物理属性），并结合部件几何对齐与观测引导的物理精修消除穿模与不稳定。 | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **Code Any Shape: Feedforward 3D Program Generation from a Single Image** | 提出通用几何语言 GeoFunc、61.7 万规模数据集 CAS-600K 与 CAS-Bench，结合 SFT 与分层执行奖励 RL 训练 VLM 单次前馈生成图像对齐的通用 3D 程序，以约 1/200 成本追平迭代式 Agent。 | [PDF](https://arxiv.org/abs/2612.11712) |
| `2026` | **HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation** | 以代码为中心的多智能体单图生成 3D 场景框架（HoloCode）：Arranger/Modeler/Refiner 智能体生成并基于视觉反馈精修带物体身份与 3D 变换的可执行 Blender Python 布局代码，并以可执行性与空间对齐 GRPO 奖励优化。 | [PDF](https://arxiv.org/abs/2612.11499) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | PAGen 将具身导航策略执行反馈纳入 Agentic 3D 场景生成闭环，结合难度感知结构化规划、标准/先知轨迹对比诊断与约束局部编辑，在 HM3D 与 HSSD 上提升策略性能与生成效率。 | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **CodeV: Taming Video Generation via Agentic Coding** | CodeV 通过分层编码智能体构建并校验时空 3D 粘土（clay）代理，为下游视频生成提供精确的空间布局、机位运动与多实体动态控制。 | [PDF](https://arxiv.org/abs/2612.07890) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | CS:WM 提出面向多智能体环境的协同代码世界模型，将多智能体并发交互的可执行动力学与各观测者视角的视觉渲染解耦，在部分可观测条件下保持跨视角因果一致性。 | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory** | DriveBlox 用代码定义的积木世界同时规范交通参与者与静态场景几何，并引入实例级记忆将缓存视觉 token 绑定到具体实体，提升长程自动驾驶视频生成的控制精度与一致性。 | [PDF](https://arxiv.org/abs/2612.04169) |
| `2026` | **Mundo: Towards Customizable World Models** | 从图像重建可编辑的三维代理场景；场景程序指定对象和物理参数，脚本及通常采用的 MuJoCo 推进状态，代理帧与参考视图共同控制视频渲染。 | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **SemProxy: Semantic 3D Proxies for Controllable Agentic 3D Modeling** | SemProxy 提出可序列化为文本并渲染为视图的语义 3D 包围盒 proxy 及 ProxyStudio 界面，免训练支持人类与编码智能体协同进行可控物体与场景 3D 建模。 | [PDF](https://arxiv.org/abs/2611.34414) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **VideoCoS: When Do Executable World States Help Video Reasoning and Generation?** | 重建可执行 Blender 骨架，系统分析显式世界状态何时提升视频推理与反事实生成。 | [PDF](https://arxiv.org/abs/2611.35375) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **NeoWorld-3: From Pixels to Code-Defined Physical Worlds** | 通过分层编码智能体、可微参数拟合以及关节与物理检查，从视觉证据重建可编辑几何程序。 | [PDF](https://arxiv.org/abs/2610.27690) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **CityCode: Building Agent-Operable 3D Cities from Sparse Aerial Observations** | 从每个区域一张航拍图构建可供 agent 操作的参数化 3D 城市，以带实体身份、版本化校验更新的代码状态持久保存。 | [PDF](https://arxiv.org/abs/2610.18342) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten 将程序定义的仿真后端连接到共享实时渲染器，并复用 agent 的文字技能手册。 | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR 协调可执行白盒世界的构建与生成式 Artist，创建开放式视觉世界。 | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **D3D-GEN: Robot-Aware Domain-Grounded Interactive 3D World Generation for Social Robotics** | 结合领域知识检索、场景规划与机器人约束，构建面向社交机器人仿真的可交互三维环境。 | [PDF](https://arxiv.org/abs/2608.11876) |
| `2026` | **SceneCode: Executable World Programs for Editable Indoor Scenes with Articulated Objects** | SceneCode 构建可编辑的室内世界程序，包含关节物体、仿真导出与持久场景组织。 | [PDF](https://arxiv.org/abs/2605.19587) |


<a id="papers-sec-3-2"></a>

#### 3.2 · 原生 3D、4D 与多模态空间表示

*原生空间状态与表示组件；状态更新机制须逐篇区分。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **COMET: Compositional Memory for Temporally Consistent World Models** | COMET 从历史观测构建对应不同空间成分的组合式记忆，按目标机位与动作预测目标视角记忆并通过内存注意力注入 DiT 主干，兼顾局部细节与长程重访的全局空间一致性。 | [PDF](https://arxiv.org/abs/2612.28018) |
| `2026` | **MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds** | MoWorld-1.5 是重建原生世界模型，串联全景先验初始化、语义导航规划、跨视角几何记忆扩展与带离群点修正的 3D 高斯泼溅重建，产出持久、可导航、实时渲染的 3D 世界。 | [PDF](https://arxiv.org/abs/2612.27264) |
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | NanoRelive 将实拍场景存储为可编辑解析 Gaussian 代理与紧凑 scene tokens，通过单步神经精修实现 43 FPS 实时视角切换、时刻回看与基于代理的物体编辑。 | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation** | RoboCodeVerse 用 3D 编码模型将机器人操作所需的铰接资产编写为可执行程序，并由物理仿真器闭环检验可操作性与定量反馈以迭代修复。 | [PDF](https://arxiv.org/abs/2612.10470) |
| `2026` | **Building New York City with Agents (Building NYC with Agents)** | 装备结构化领域 harness 与层次化建筑 SDK 的编码智能体依据地图、街景与航拍编写带语义部件、可动关节与室内楼层的可执行 3D 城市数字孪生，并通过 harness evolving 将前沿模型技能蒸馏至低成本智能体。 | [PDF](https://arxiv.org/abs/2612.07444) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | WorldLifter 从单张真实图像重建任务相关物体送入物理仿真器驱动交互，再通过 3D 锚点、实体中心记忆与跨视角注意力引导视频基础模型生成逼真可控的机器人交互视频并反哺真机策略。 | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **PhysVerse: Deformable Simulation-Ready 4D World Modeling from Monocular Videos** | 从单目视频重建可变形、可物理仿真的 4D 世界模型。 | [PDF](https://arxiv.org/abs/2612.04049) |
| `2026` | **PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds** | 从静态几何预测物体配置空间表示，再用于物理交互动力学，无需在每个仿真步重新调用神经预测器。 | [PDF](https://arxiv.org/abs/2611.25500) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **AEON: Unifying Video and 3D World Models** | 通过重建解码器和域适配器，将生成式视频潜变量解码为可渲染的 4D Gaussian 表示；显式几何本身不证明物理转移规律。 | [PDF](https://arxiv.org/abs/2610.28631) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState：将显式指定的 6-DoF 物体运动干预与视频模型生成的物理响应结合，并将生成后的几何与潜特征写回持久三维记忆。 | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Holo4D: Holistic 4D Reconstruction as Geometric Control for Video Diffusion** | 以整体四维几何重建作为密集结构条件控制视频扩散生成。 | [PDF](https://arxiv.org/abs/2610.25276) |
| `2026` | **DepthWorld: 3D World Model for Robot Manipulation** | 以视频扩散骨干生成机器人操作的多视角 RGB 与深度，并校准三维重建；几何预测不等于可执行接触模型。 | [PDF](https://arxiv.org/abs/2610.08780) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | 预测关节化三维世界状态，经无参数图形桥转换为几何，再交由视频渲染器生成外观。 | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **Latent Spatial Memory for Video World Models (Mirage)** | 通过存储与查询压缩的潜空间三维记忆张量，提升视频世界模型在视角重访时的空间一致性。 | [PDF](https://arxiv.org/abs/2606.09828) |
| `2026` | **HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds** | 结合全景生成、轨迹规划、记忆视图扩展与三维合成；支持多视角重建及 WorldLens 的交互式 3DGS 渲染。 | [PDF](https://arxiv.org/abs/2604.14268) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | 条件传输对照：利用 4D 重建模型的压缩三维场景潜特征替代显式点云投影，减轻上游几何重建噪声传递。 | [PDF](https://arxiv.org/abs/2601.14674) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | 从生成视频帧维护可更新三维空间点云记忆，并检索视角对齐参考图以保持长程视频空间一致性。 | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **Marble: A Multimodal World Model** | 官方发布介绍多模态三维世界生成、编辑与扩展，可导出 Gaussian splats 和网格；这些资产本身不意味着可执行动力学。 | [Project](https://worldlabs.ai/blog/marble-world-model) |
| `2025` | **HunyuanWorld 1.0: Generating Immersive, Explorable, and Interactive 3D Worlds from Words or Pixels** | 通过全景场景生成与结构化三维重建，从文本或图像构建可探索世界；与后续 HY-World 2.0 分别收录。 | [PDF](https://arxiv.org/abs/2507.21809) |
| `2023` | **PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics** | 将连续介质力学 MPM 物理求解直接集成到 3D 高斯泼溅载体的代表工作。 | [PDF](https://arxiv.org/abs/2311.12198) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **World-R0: A Unified Representation for World Modeling** | 通过因果编码器和非对称蒸馏统一视频、动作与三维表示；统一表征本身不提供可执行世界规则。 | [PDF](https://arxiv.org/abs/2611.37003) |

</details>


<a id="papers-sec-3-3"></a>

#### 3.3 · 状态承诺粒度与视野外持久性

*区分几何保留、规则事实、外观记忆和视野外演化。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **PhyState: From RGB to Physics-Grounded 4D Latent World Models** | PhyState 在 4D 监督的紧凑隐空间中从单帧 RGB 推演物理接地的 4D 未来，解码 3D 点轨迹、速度与碰撞而非像素，单图预测媲美 3D 输入的 PointWorld-L 并助力真机绳索 MPC 控制。 | [PDF](https://arxiv.org/abs/2612.28870) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | 显式分离世界状态演化与视觉生成：通过可执行世界程序在观测中断期间仍按世界时间持续推进状态，经状态-外观 proxy 桥接冻结视频生成器，并由程序/观测双层验证器反馈修正。 | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | 利用法线、实例图、世界／相机记忆和实例级注意力缓存，将持久外观记忆与代码世界几何对齐，并提出 CodeMemBench。 | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | M2R（Mesh to Remember）在物体网格表面持久化存储渲染特征并在重返视角时通过光栅化检索，支持动态与多智能体共享外观，零样本迁移至编码智能体生成的 3D 世界（720p 40 FPS）。 | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | 独立于生成 RGB 维护多 agent 三维状态，以运动先验和学习到的场景修正驱动状态演化，再合成观测。 | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **Eidetic Code World Model (Paintress)** | Paintress 将可执行几何 proxy 与共享度量坐标系下的 3D Gaussian 外观记忆耦合，分离写入与读出路径以消除回看时的纹理漂移，并提出 Expedition-33 外观保持基准。 | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | 将 agent 规划、空间记忆与视频片段生成结合，以几何对齐和遮挡感知历史检索支持世界交互。 | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | 分层规划预测区域与地块的类型化规格，固定过程生成器将其编译成场景；持久记录保留对象身份、边界约束和编辑，以支持流式加载与重访。 | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState：将显式指定的 6-DoF 物体运动干预与视频模型生成的物理响应结合，并将生成后的几何与潜特征写回持久三维记忆。 | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | 驾驶 agent 共享显式重建三维地图，以几何控制图约束视频，并从选定的 rollout 关键帧逐步更新记忆。 | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **WorldWeave: Growing Persistent Geometric Worlds for Video Generation** | WorldWeave 为视频生成维护持久几何先验；当前聚焦静态几何，动态交互仍属未来工作。 | [PDF](https://arxiv.org/abs/2609.34221) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **ActWorld: From Explorable to Interactive World Model via Action-Aware Memory** | 通过动作感知记忆，将视觉可探索世界扩展到交互，状态演化仍由学习型视频模型承担。 | [PDF](https://arxiv.org/abs/2606.17730) |
| `2026` | **Latent Spatial Memory for Video World Models (Mirage)** | 通过存储与查询压缩的潜空间三维记忆张量，提升视频世界模型在视角重访时的空间一致性。 | [PDF](https://arxiv.org/abs/2606.09828) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | 从生成视频帧维护可更新三维空间点云记忆，并检索视角对齐参考图以保持长程视频空间一致性。 | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **WorldMem: Long-term Consistent World Simulation with Memory** | 利用位姿和时间戳检索记忆帧，改善重访和长期场景一致性；视觉历史记忆与可执行世界规则分别讨论。 | [PDF](https://arxiv.org/abs/2504.12369) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Write, Evolve, Read: Streaming Cameras into a Persistent World State for 4D Occupancy Forecasting (PersistWorld)** | 以写入、演化和读取维护场景锚定的三维占据记忆，用于驾驶场景预测；与 PERSIST 视频生成论文分别收录。 | [PDF](https://arxiv.org/abs/2611.30573) |
| `2026` | **OmniPersist: Persistent Dynamic World Modeling via Coupled Panoramic Evolution** | 面向视野外持久动态演化的耦合全景世界模型。 | [PDF](https://arxiv.org/abs/2611.32473) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS 将学习的权威 typed-state 更新器与视图渲染分离；主对比为多人 Snake，另有跨游戏和扩展性实验。 | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **LiveWorld: Simulating Out-of-Sight Dynamics in Generative Video World Models** | 在生成式视频世界模型中显式模拟视野外动态演化的工作。 | [PDF](https://arxiv.org/abs/2603.07145) |
| `2022` | **SlotFormer: Unsupervised Visual Dynamics Simulation with Object-Centric Models** | 基于对象中心潜槽的无监督视觉动力学仿真对照基线。 | [PDF](https://arxiv.org/abs/2210.05861) |

</details>

[↑ 返回总览](#contents)

<a id="papers-sec-04"></a>

### Sec 4 · 世界动力学与控制

*谁计算动作后果，冲突时采用哪个状态？*

[4.1 Code WM 中的程序与引擎执行](#papers-sec-4-1) · [4.2 学习型 3D 与 4D 物理动力学](#papers-sec-4-2) · [4.3 MLLM 控制器与分层控制](#papers-sec-4-3) · [4.4 权威状态的决定权](#papers-sec-4-4)


<a id="papers-sec-4-1"></a>

#### 4.1 · Code WM 中的程序与引擎执行

*按程序获取、引擎扩展、仿真构建与执行展开。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **MosaicPFN: Behavioral Operator Tables for Agent World Modeling** | MosaicPFN 将有限状态对象的局部转移规则表示为行为算子查找表，利用合成交互系统预训练的先验拟合网络单次前向推断交互依赖与缺失规则行，并支持跨布局规则迁移复用。 | [PDF](https://arxiv.org/abs/2612.28765) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | 由视觉工具辅助的 LLM 智能体将场景布局与铰接角色动作编写为可持久保留的 3D 可执行程序并驱动视频渲染，后续局部编辑直接修改同一程序重渲；附 ComplexMotionIndoors 基准。 | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | RehearseBot 通过多智能体将观测场景重建为带形式化任务规范的可重置物理沙箱，在真实执行前预演程序、检查安全约束并以快慢同步抑制漂移，在 ManiGuard 上将安全成功率从 11.7% 提升至 68.3%。 | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | 将小说到电影生成重构为“可执行世界演化 + 相机观测”：由动态世界图编译统一时间线 3D 模拟器输出各机位 proxy 观测以锚定多镜头外观生成，并提出六维世界持久性评测基准 SceneWorldBench。 | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents** | PhysAgentGym 构建基于经典力学闭式物理定律的免标注自动验证代码执行环境，校验模型编写的 Python 仿真轨迹，并用验证筛选出的轨迹将 7B 代码模型微调至与前沿大模型持平。 | [PDF](https://arxiv.org/abs/2612.23406) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | 发布 HiDream-O1-Video 与可编程世界模型 HiDream-A1：后者由编码智能体构建并修改可执行环境（实体状态、物理参数与行为规则），以语义推演引导视频扩散并结合实体锚定 World Memory，同时提出覆盖 38 类 1,064 回合的 API World Bench。 | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | 显式分离世界状态演化与视觉生成：通过可执行世界程序在观测中断期间仍按世界时间持续推进状态，经状态-外观 proxy 桥接冻结视频生成器，并由程序/观测双层验证器反馈修正。 | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic** | ArtiLogic 根据产品说明书与图像自动生成兼具几何铰接结构与物理可执行控制逻辑（工作模式与装配状态依赖）的 3D 交互家电仿真资产。 | [PDF](https://arxiv.org/abs/2612.20635) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | PhysHow 让编码智能体根据文本操作指南编写仿真场景、带安全约束的子目标与物理交互规则，并基于仿真诊断迭代修订直至通过自动化物理 fail-to-pass 检验，产出 500 个高有效率环境（PhysHow-Studio）并显著提升真机策略表现。 | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery** | PhysCoder 通过智能体算法发现从单目真实视频联合估计几何、物体位姿、相机参数与隐物理属性，自动构建物理落地的可执行仿真环境。 | [PDF](https://arxiv.org/abs/2612.16566) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | 由协同 MLLM 智能体将全部 1,006 个 ScanNet++ 真实多视角扫描重建为可编辑的部件级场景程序（物体、部件、关节与物理属性），并结合部件几何对齐与观测引导的物理精修消除穿模与不稳定。 | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation** | 以代码为中心的多智能体单图生成 3D 场景框架（HoloCode）：Arranger/Modeler/Refiner 智能体生成并基于视觉反馈精修带物体身份与 3D 变换的可执行 Blender Python 布局代码，并以可执行性与空间对齐 GRPO 奖励优化。 | [PDF](https://arxiv.org/abs/2612.11499) |
| `2026` | **Programmatic Discovery of Physical Dynamics (AutoSim)** | 提出程序回归（programmatic regression）与 AutoSim，由编码智能体围绕实测数据编写、执行并迭代修订可读可编辑的物理仿真程序，在 20 个物理数据集中的 9 个取得最低中位终端误差。 | [PDF](https://arxiv.org/abs/2612.11280) |
| `2026` | **Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds** | Seoul Drive Model 将真实首尔街景与可编程交通动力学仿真结合，由 LLM 智能体把 what-if 场景需求编译为信号灯与车流规则并驱动街景视频生成。 | [PDF](https://arxiv.org/abs/2612.11222) |
| `2026` | **RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation** | RoboCodeVerse 用 3D 编码模型将机器人操作所需的铰接资产编写为可执行程序，并由物理仿真器闭环检验可操作性与定量反馈以迭代修复。 | [PDF](https://arxiv.org/abs/2612.10470) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | ST-CWM（Spatiotemporal Code World Model）以统一的可编辑任务规则契约同时约束机器人物理仿真与视频渲染，防止渲染过程篡改触发动作的时空事件条件。 | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model** | EleNav 用代码世界模型生成动态电梯社交导航仿真世界训练动作策略，并在实机部署阶段预测行人运动以在执行前修正不安全动作，在 Unitree A2-W 真机电梯大厅实测成功率达 93.3%（56/60）。 | [PDF](https://arxiv.org/abs/2612.07016) |
| `2026` | **Code-As-Policy Towards Agentic Generative Intelligence (Code-As-Policy Generative)** | Code-As-Policy 提出免训练框架，由具备编程能力的多模态大模型将场景状态与转移规则编译为可执行程序以驱动生成模型。 | [PDF](https://arxiv.org/abs/2612.06940) |
| `2026` | **Building New York City with Agents (Building NYC with Agents)** | 装备结构化领域 harness 与层次化建筑 SDK 的编码智能体依据地图、街景与航拍编写带语义部件、可动关节与室内楼层的可执行 3D 城市数字孪生，并通过 harness evolving 将前沿模型技能蒸馏至低成本智能体。 | [PDF](https://arxiv.org/abs/2612.07444) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | CS:WM 提出面向多智能体环境的协同代码世界模型，将多智能体并发交互的可执行动力学与各观测者视角的视觉渲染解耦，在部分可观测条件下保持跨视角因果一致性。 | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis** | ORCAs 编排编码智能体从语言指令与仿真特权状态合成可复用的 TAMP 规划程序（任务模型、谓词检测、运动采样与轨迹校验），通过代码归档复用规模化生成演示数据（LIBERO-PRO 平均程序成功率 92.7%）。 | [PDF](https://arxiv.org/abs/2612.00846) |
| `2026` | **Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use** | 通过高效强化学习训练的物理编码世界模型，面向泛化机器人原生控制。 | [PDF](https://arxiv.org/abs/2612.15470) |
| `2026` | **Mundo: Towards Customizable World Models** | 从图像重建可编辑的三维代理场景；场景程序指定对象和物理参数，脚本及通常采用的 MuJoCo 推进状态，代理帧与参考视图共同控制视频渲染。 | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | 面向 code-to-video 的程序级 4D 状态验证与自改进框架（VideoRSI）：执行 3D 场景程序核查 2D VLM 判官难以发现的时空错误，并驱动拒绝采样微调与验证门控的 harness 自进化。 | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation** | FANE（Function-Aligned Neural Engine）将交互式游戏视频生成与显式游戏规则函数对齐，以提升可玩视频仿真中的底层规则一致性。 | [PDF](https://arxiv.org/abs/2611.37049) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | 由显式交通仿真器向七个相机投影 HD map 与三维包围框，因果扩散渲染器经分阶段蒸馏生成环视视频。 | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **TelePhysica: Agentic Reconstruction of Physically Interactive Scenes** | 从单张照片重建可视网格与可执行物理模型，检验重力平衡后可反转外力并重新仿真。仿真轨迹还可用于引导视频生成。 | [PDF](https://arxiv.org/abs/2611.18078) |
| `2026` | **BWM-Forge: Agentic World Programming for Embodied Intelligence** | BWM-Forge 通过多智能体编写可编辑 Blender 场景程序指定物体、机械臂运动与机位，生成结构运动 proxy 视频并由视频生成模型补全逼真细节，支持经验复用与多构型迁移。 | [PDF](https://arxiv.org/abs/2611.16221) |
| `2026` | **Video-Coder: Reinforcing Agentic Coding for Video Generation** | Video-Coder 通过 SFT 与执行/视频双奖励退火 RL 训练代码驱动视频生成智能体，自主编写并执行动态 3D 场景程序产出 Draft Video 以条件化下游视频生成器。 | [PDF](https://arxiv.org/abs/2611.09894) |
| `2026` | **Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents** | 面向机器人代码智能体，先编写可执行世界程序再进行状态转移预测。 | [PDF](https://arxiv.org/abs/2611.36808) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation** | 将生成的视觉场景编译为具有物理属性的 MuJoCo 世界，通过仿真器反馈修正可执行动力学与场景设置。 | [PDF](https://arxiv.org/abs/2610.17651) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten 将程序定义的仿真后端连接到共享实时渲染器，并复用 agent 的文字技能手册。 | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **EMPIRIC: Experiment-Driven Learning of Residual World Models for Robot Planning** | EMPIRIC 学习残差代码，为物理引擎补充缺失的力、约束与隐藏状态。 | [PDF](https://arxiv.org/abs/2609.35047) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR 协调可执行白盒世界的构建与生成式 Artist，创建开放式视觉世界。 | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning** | Code as Worlds 通过提出、实例化、执行、渲染和验证的循环，发现可执行物理表示。 | [PDF](https://arxiv.org/abs/2608.27549) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie 将持久的游戏引擎状态与规则，连接到由白盒观测驱动的交互式神经渲染器。 | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **D3D-GEN: Robot-Aware Domain-Grounded Interactive 3D World Generation for Social Robotics** | 结合领域知识检索、场景规划与机器人约束，构建面向社交机器人仿真的可交互三维环境。 | [PDF](https://arxiv.org/abs/2608.11876) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | 离线对照：编码智能体预先生成 Blender 物理草稿用于双向视频渲染（属单段预固定结构，非在线动作交互世界模型）。 | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction** | ChronoAgentic 结合规划、编码、视觉审阅与轨迹检查，构建 PyChrono 仿真程序。 | [PDF](https://arxiv.org/abs/2605.14398) |
| `2026` | **Code2Worlds: Empowering Coding LLMs for 4D World Generation** | Code2Worlds 生成用于四维仿真的物体与场景程序，并结合 Blender 动力学与视觉运动反馈。 | [PDF](https://arxiv.org/abs/2602.11757) |
| `2025` | **PhysGen3D: Crafting a Miniature Interactive World from a Single Image** | 从单图构建小型三维可交互物理场景并通过 Mitsuba3 物理渲染合成阴影与运动（常规图形管线对照）。 | [PDF](https://arxiv.org/abs/2503.20746) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model (PlaySmith)** | 从浏览器游戏交互构建持久视觉观察器、可执行预测器与 rollout 控制器；其动力学贡献与生成式渲染分别讨论。 | [PDF](https://arxiv.org/abs/2611.35702) |
| `2026` | **Twin: Playing an Unknown Game with a Test-Time Digital Twin** | Twin 在测试时构建数字孪生，并在未知游戏中选择动作前检查历史转移。 | [PDF](https://arxiv.org/abs/2608.14490) |
| `2025` | **PoE-World: Compositional World Modeling with Products of Programmatic Experts** | PoE-World 将多个程序化专家组合为随机世界模型，支持预测与规划。 | [PDF](https://arxiv.org/abs/2505.10819) |
| `2024` | **Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search (GIF-MCTS)** | GIF-MCTS 根据描述、离线转移数据和执行反馈，搜索可执行的 Python 世界模型。 | [PDF](https://arxiv.org/abs/2405.15383) |
| `2024` | **WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment** | WorldCoder 从交互中合成 Python 转移与奖励模型，将模型一致性与乐观规划结合。 | [PDF](https://arxiv.org/abs/2402.12275) |

</details>


<a id="papers-sec-4-2"></a>

#### 4.2 · 学习型 3D 与 4D 物理动力学

*先列空间动力学方法，再单列typed-state与混合物理机制对照。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Hybrid Analytic Differentiability for Physics Simulation** | 为 GPU 批处理 MuJoCo Warp 提出混合解析可微反向通道，组合隐式微分（常内存单次线性求解）、自动微分与运动学/惯性树自定义解析导数，在不改动前向物理动力学的前提下提供稳定梯度。 | [PDF](https://arxiv.org/abs/2612.29429) |
| `2026` | **PhyState: From RGB to Physics-Grounded 4D Latent World Models** | PhyState 在 4D 监督的紧凑隐空间中从单帧 RGB 推演物理接地的 4D 未来，解码 3D 点轨迹、速度与碰撞而非像素，单图预测媲美 3D 输入的 PointWorld-L 并助力真机绳索 MPC 控制。 | [PDF](https://arxiv.org/abs/2612.28870) |
| `2026` | **Programmatic Discovery of Physical Dynamics (AutoSim)** | 提出程序回归（programmatic regression）与 AutoSim，由编码智能体围绕实测数据编写、执行并迭代修订可读可编辑的物理仿真程序，在 20 个物理数据集中的 9 个取得最低中位终端误差。 | [PDF](https://arxiv.org/abs/2612.11280) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | 独立于生成 RGB 维护多 agent 三维状态，以运动先验和学习到的场景修正驱动状态演化，再合成观测。 | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds** | 从静态几何预测物体配置空间表示，再用于物理交互动力学，无需在每个仿真步重新调用神经预测器。 | [PDF](https://arxiv.org/abs/2611.25500) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **PaletteSim: Fast Multi-Engine Neural Simulation** | 桥接多物理引擎后端的高速多引擎神经仿真框架。 | [PDF](https://arxiv.org/abs/2611.38697) |
| `2026` | **AEON: Unifying Video and 3D World Models** | 通过重建解码器和域适配器，将生成式视频潜变量解码为可渲染的 4D Gaussian 表示；显式几何本身不证明物理转移规律。 | [PDF](https://arxiv.org/abs/2610.28631) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | 预测关节化三维世界状态，经无参数图形桥转换为几何，再交由视频渲染器生成外观。 | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **PhysCoRe: Physics-Corrected Residual World Models for Material-Aware Deformable Dynamics** | 结合物理求解器与学习型残差的材料感知可变形物体世界模型。 | [PDF](https://arxiv.org/abs/2607.20653) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | 面向多人共享关卡的扩散游戏引擎，读取去噪器中间特征预测增量位姿更新。 | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **WonderPlay: Dynamic 3D Scene Generation from a Single Image and Actions** | 结合物理仿真与视频先验，从单图与动作生成可交互动态 3D 场景。 | [PDF](https://arxiv.org/abs/2505.18151) |
| `2025` | **PhysDreamer: Physics-Based Interaction with 3D Objects via Video Generation** | 从视频生成先验蒸馏物理材质参数至 3D 高斯以实现交互式物体动力学。 | [PDF](https://link.springer.com/chapter/10.1007/978-3-031-72627-9_22) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **World Models as Native Latent Action Models (NativeLAM / PAWlicy)** | 在视频扩散骨干中学习潜在动作的逆向与前向动力学，用于动作表征和策略迁移，作为机器人方向的对照。 | [PDF](https://arxiv.org/abs/2611.30898) |
| `2026` | **From Pixels to Executable Physics: Behavior-Grounded World Models for Embodied Action Consequence Prediction (DR-WM)** | 结合 RGB 场景重建、真实动作响应校准的地形接触先验与物理仿真，以模拟运动和几何指导视频世界模型。 | [PDF](https://arxiv.org/abs/2610.17630) |
| `2026` | **DepthWorld: 3D World Model for Robot Manipulation** | 以视频扩散骨干生成机器人操作的多视角 RGB 与深度，并校准三维重建；几何预测不等于可执行接触模型。 | [PDF](https://arxiv.org/abs/2610.08780) |
| `2026` | **EMPIRIC: Experiment-Driven Learning of Residual World Models for Robot Planning** | EMPIRIC 学习残差代码，为物理引擎补充缺失的力、约束与隐藏状态。 | [PDF](https://arxiv.org/abs/2609.35047) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS 将学习的权威 typed-state 更新器与视图渲染分离；主对比为多人 Snake，另有跨游戏和扩展性实验。 | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation** | 通过双向联合注意力耦合显式游戏状态变量与视觉潜变量，提升神经游戏生成的机制一致性。 | [PDF](https://arxiv.org/abs/2607.26754) |
| `2026` | **ActWorld: From Explorable to Interactive World Model via Action-Aware Memory** | 通过动作感知记忆，将视觉可探索世界扩展到交互，状态演化仍由学习型视频模型承担。 | [PDF](https://arxiv.org/abs/2606.17730) |
| `2026` | **PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation** | 面向开放环境机器人操作动力学的三维点云世界模型。 | [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Huang_PointWorld_Scaling_3D_World_Models_for_In-The-Wild_Robotic_Manipulation_CVPR_2026_paper.pdf) |
| `2026` | **LaWM: Learning Physics from Real Video with Least Action World Models for Long-Horizon Consistency** | 基于最小作用量原理从真实视频学习长程物理一致性的世界模型。 | [PDF](https://arxiv.org/abs/2605.08279) |

</details>


<a id="papers-sec-4-3"></a>

#### 4.3 · MLLM 控制器与分层控制

*区分语义指令处理与逐步状态更新。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | 面向自动驾驶的智能体世界模型（DriveVerse）：在共享 harness 中集成 VLM 子智能体、交通执行层与可控多视角视频生成器，结合内层闭环交互与外层经验引导精修，并发布 90 个 Waymo 冲突场景的 DriveVerse Benchmark。 | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **Apollo World: Building Driveable Worlds at Scale** | 将目标条件交通 agent 演化与因果多视角相机、LiDAR 生成分离，以结构化场景条件支持驾驶世界仿真。 | [PDF](https://arxiv.org/abs/2611.36445) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | 由 MLLM 维护并修订全景世界状态，图像生成提出局部编辑，验证过程控制编辑是否被接受。 | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | 将 agent 规划、空间记忆与视频片段生成结合，以几何对齐和遮挡感知历史检索支持世界交互。 | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | 分层规划预测区域与地块的类型化规格，固定过程生成器将其编译成场景；持久记录保留对象身份、边界约束和编辑，以支持流式加载与重访。 | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten 将程序定义的仿真后端连接到共享实时渲染器，并复用 agent 的文字技能手册。 | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR 协调可执行白盒世界的构建与生成式 Artist，创建开放式视觉世界。 | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **PAN 2: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning** | 融合概念推理与感知仿真的多模态世界模型，作为高层语义控制对照。 | [PDF](https://arxiv.org/abs/2611.38268) |
| `2026` | **Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene** | 由给定领域规则和单个练习场景生成可复用渲染、动力学、感知与规划程序，以执行和重建反馈改进，随后冻结复用。 | [PDF](https://arxiv.org/abs/2610.19234) |

</details>


<a id="papers-sec-4-4"></a>

#### 4.4 · 权威状态的决定权

*追踪可执行状态与生成观察不一致时的处理规则。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | RehearseBot 通过多智能体将观测场景重建为带形式化任务规范的可重置物理沙箱，在真实执行前预演程序、检查安全约束并以快慢同步抑制漂移，在 ManiGuard 上将安全成功率从 11.7% 提升至 68.3%。 | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | PAGen 将具身导航策略执行反馈纳入 Agentic 3D 场景生成闭环，结合难度感知结构化规划、标准/先知轨迹对比诊断与约束局部编辑，在 HM3D 与 HSSD 上提升策略性能与生成效率。 | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | InterPlay 提出免训练混合动力学框架：由 VLM 智能体决定场景中哪些物体交由物理引擎仿真，再经两阶段条件化由冻结视频模型补全人物、光学等未建模动态。 | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis** | ORCAs 编排编码智能体从语言指令与仿真特权状态合成可复用的 TAMP 规划程序（任务模型、谓词检测、运动采样与轨迹校验），通过代码归档复用规模化生成演示数据（LIBERO-PRO 平均程序成功率 92.7%）。 | [PDF](https://arxiv.org/abs/2612.00846) |
| `2026` | **FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation** | FANE（Function-Aligned Neural Engine）将交互式游戏视频生成与显式游戏规则函数对齐，以提升可玩视频仿真中的底层规则一致性。 | [PDF](https://arxiv.org/abs/2611.37049) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | SimPWM 用无参规则物理仿真器维护机械臂与物体 3D proxy 再由视频模型渲染，并通过冻结仿真物体的反事实扰动检验视频渲染器是否真正遵循底层仿真状态。 | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | 独立于生成 RGB 维护多 agent 三维状态，以运动先验和学习到的场景修正驱动状态演化，再合成观测。 | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState：将显式指定的 6-DoF 物体运动干预与视频模型生成的物理响应结合，并将生成后的几何与潜特征写回持久三维记忆。 | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS 将学习的权威 typed-state 更新器与视图渲染分离；主对比为多人 Snake，另有跨游戏和扩展性实验。 | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation** | 通过双向联合注意力耦合显式游戏状态变量与视觉潜变量，提升神经游戏生成的机制一致性。 | [PDF](https://arxiv.org/abs/2607.26754) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | 面向多人共享关卡的扩散游戏引擎，读取去噪器中间特征预测增量位姿更新。 | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Agora-2: An Action-Conditioned World Model for Real-Time Multiplayer Environments** | 在实时多人交互环境中维护权威共享状态的动作条件世界模型。 | [PDF](https://agora-2.odyssey.systems/agora-2.pdf) |

</details>

[↑ 返回总览](#contents)

<a id="papers-sec-05"></a>

### Sec 5 · 生成式神经渲染

*世界状态如何约束持续生成的外观？*

[5.1 条件接口与几何记忆](#papers-sec-5-1) · [5.2 Sim-to-Real 训练与实时流式生成](#papers-sec-5-2) · [5.3 Proxy 泄漏与跨 Proxy 不变性](#papers-sec-5-3)


<a id="papers-sec-5-1"></a>

#### 5.1 · 条件接口与几何记忆

*比较投影 proxy、几何信号、参考图及坐标索引的外观记忆。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | 基于持久可执行代码世界的多智能体长视频生成框架（WorldMax）：将条件划分为粗 proxy 视频（几何/运动）、参考图（静态外观）与文本（语义）三通道，并依据 3D 前景重叠确定性推导镜头并行/串行依赖。 | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | 由视觉工具辅助的 LLM 智能体将场景布局与铰接角色动作编写为可持久保留的 3D 可执行程序并驱动视频渲染，后续局部编辑直接修改同一程序重渲；附 ComplexMotionIndoors 基准。 | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | 将编码智能体与参考视频模型围绕可验证可编辑 3D 场景程序耦合：把平面图编译为 Depth-UV-Front（DUVF）proxy 视频，配合区域路由参考条件与按持久 3D ID 缓存的对象级回访记忆。 | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | 将小说到电影生成重构为“可执行世界演化 + 相机观测”：由动态世界图编译统一时间线 3D 模拟器输出各机位 proxy 观测以锚定多镜头外观生成，并提出六维世界持久性评测基准 SceneWorldBench。 | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | JiT-World 将后台编码智能体的按需场景/NPC 程序构建与四步因果流式视频渲染器通过遮挡感知 2D 包围盒相连：引擎在用户到达前异步生成 3D 盒世界与可执行的 NPC 交互程序，投影为 2D 盒条件并结合相机位姿检索的历史片段渲染，且直接用真实视频追踪的 2D 盒轨迹训练，无需配对 3D 网格资产。 | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | 发布 HiDream-O1-Video 与可编程世界模型 HiDream-A1：后者由编码智能体构建并修改可执行环境（实体状态、物理参数与行为规则），以语义推演引导视频扩散并结合实体锚定 World Memory，同时提出覆盖 38 类 1,064 回合的 API World Bench。 | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Object Anchor:Scaling Instance-Centric Generative Video Rendering** | Object Anchor 针对 3D proxy 生成式视频渲染在物体运动与视角重访中的外观漂移问题，为每个物体建立持久空间锚点以维持跨视角、跨时间的实例级外观一致。 | [PDF](https://arxiv.org/abs/2612.14777) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | 用紧凑视觉 DSL 程序统一编码实体身份、位置、运动、时序、叠层与相机运动，经确定性编译栅格化为可预览可编辑控制视频以驱动 LoRA 微调的视频扩散模型。 | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | ST-CWM（Spatiotemporal Code World Model）以统一的可编辑任务规则契约同时约束机器人物理仿真与视频渲染，防止渲染过程篡改触发动作的时空事件条件。 | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **CodeV: Taming Video Generation via Agentic Coding** | CodeV 通过分层编码智能体构建并校验时空 3D 粘土（clay）代理，为下游视频生成提供精确的空间布局、机位运动与多实体动态控制。 | [PDF](https://arxiv.org/abs/2612.07890) |
| `2026` | **Code-As-Policy Towards Agentic Generative Intelligence (Code-As-Policy Generative)** | Code-As-Policy 提出免训练框架，由具备编程能力的多模态大模型将场景状态与转移规则编译为可执行程序以驱动生成模型。 | [PDF](https://arxiv.org/abs/2612.06940) |
| `2026` | **OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry** | OmniStage 将独立提供且未对齐的前景主体与背景外观参考直接路由绑定到粗粒度 3D 几何代理，无需易出错的中间关键帧预对齐即可实现可控视频生成。 | [PDF](https://arxiv.org/abs/2612.06925) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | InterPlay 提出免训练混合动力学框架：由 VLM 智能体决定场景中哪些物体交由物理引擎仿真，再经两阶段条件化由冻结视频模型补全人物、光学等未建模动态。 | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory** | DriveBlox 用代码定义的积木世界同时规范交通参与者与静态场景几何，并引入实例级记忆将缓存视觉 token 绑定到具体实体，提升长程自动驾驶视频生成的控制精度与一致性。 | [PDF](https://arxiv.org/abs/2612.04169) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | WorldLifter 从单张真实图像重建任务相关物体送入物理仿真器驱动交互，再通过 3D 锚点、实体中心记忆与跨视角注意力引导视频基础模型生成逼真可控的机器人交互视频并反哺真机策略。 | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **ProxyCam: Extreme-View Video Reshooting with Proxy Representation** | ProxyCam 用多模态大模型从源视频构建粗粒度 3D 基元动态代理，按源/目标机位渲染代理视频并通过 LoRA 微调视频模型，在极端视角重拍中实现高精度相机控制与新显露区域可控补全。 | [PDF](https://arxiv.org/abs/2612.00794) |
| `2026` | **Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds** | 先构建显式几何脚手架再驱动像素合成，实现持久一致的视频世界。 | [PDF](https://arxiv.org/abs/2612.07009) |
| `2026` | **Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds** | 几何感知三维记忆架构，在重访生成世界时保持外观与布局一致。 | [PDF](https://arxiv.org/abs/2612.06631) |
| `2026` | **MemCWM: Memory for Revisits in Code World Models** | 面向代码世界模型设计重访记忆机制，在重复视角回访中保持长程视觉一致性。 | [PDF](https://arxiv.org/abs/2612.06486) |
| `2026` | **Nostos: Towards Place Permanence in Interactive World Generation** | 通过几何记忆锚定提升交互世界生成中长程场景恒存性。 | [PDF](https://arxiv.org/abs/2612.04759) |
| `2026` | **UnboundRun: Real-Time Endless Parkour Worlds with 3D Visibility-Guided Memory** | 基于三维可见性引导空间记忆的实时无尽跑酷世界生成系统。 | [PDF](https://arxiv.org/abs/2612.02942) |
| `2026` | **Mundo: Towards Customizable World Models** | 从图像重建可编辑的三维代理场景；场景程序指定对象和物理参数，脚本及通常采用的 MuJoCo 推进状态，代理帧与参考视图共同控制视频渲染。 | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | 利用法线、实例图、世界／相机记忆和实例级注意力缓存，将持久外观记忆与代码世界几何对齐，并提出 CodeMemBench。 | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **Apollo World: Building Driveable Worlds at Scale** | 将目标条件交通 agent 演化与因果多视角相机、LiDAR 生成分离，以结构化场景条件支持驾驶世界仿真。 | [PDF](https://arxiv.org/abs/2611.36445) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | 由显式交通仿真器向七个相机投影 HD map 与三维包围框，因果扩散渲染器经分阶段蒸馏生成环视视频。 | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **MaLiang: Painting Playable Game Worlds from Numbers** | MaLiang 通过轻量级类别池化编码器将游戏规则直接编辑的逐像素整数画布（Numerical Canvas）送入视频扩散 Transformer，省去引擎渲染代理视频步骤，单卡 22 FPS 流式响应实时规则修改。 | [PDF](https://arxiv.org/abs/2611.35782) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | M2R（Mesh to Remember）在物体网格表面持久化存储渲染特征并在重返视角时通过光栅化检索，支持动态与多智能体共享外观，零样本迁移至编码智能体生成的 3D 世界（720p 40 FPS）。 | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Eidetic Code World Model (Paintress)** | Paintress 将可执行几何 proxy 与共享度量坐标系下的 3D Gaussian 外观记忆耦合，分离写入与读出路径以消除回看时的纹理漂移，并提出 Expedition-33 外观保持基准。 | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds** | ContextRenderer 面向游戏引擎多样化动态代理提出动态上下文学习与循环历史压缩，在长程交互中保持条件跟随与视觉连续性。 | [PDF](https://arxiv.org/abs/2611.25838) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 以 Invoker-Render、ProForcing 改进代码条件下的双向与四步流式渲染；主要贡献应与上游程序构建区分。 | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models** | 从共享的可编程 3D 代理和 RGB 参考图联合渲染双人视角，以同步的 GTA V 观测检验同一角色跨视角的外观一致性。 | [PDF](https://arxiv.org/abs/2611.15602) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering (Navigation CWM)** | 将可执行代码中的语义路径规划与条件神经视觉渲染解耦的导航代码世界模型。 | [PDF](https://arxiv.org/abs/2611.41729) |
| `2026` | **Ref-Renderer: Beyond Geometric Proxies for Appearance-Aware Video Worlds** | 超越纯几何白模代理，实现外观感知的条件神经视频世界渲染。 | [PDF](https://arxiv.org/abs/2611.41277) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | 生成式渲染器把上游参考视频、目标首帧和提示转换为增强视频；状态和规则由上游程序维护。官方还提供从提示生成可玩游戏的 skill 与工作台。 | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark** | 把编码智能体生成的游戏 blockout 渲染成保持实体、布局和时序一致的高质量视频；属于 renderer 相邻工作。 | [PDF](https://arxiv.org/abs/2610.31466) |
| `2026` | **NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering** | 以 G-buffer 条件控制视频扩散，并通过两阶段训练从合成监督适配真实影像，用于可控 sim-to-real 渲染。 | [PDF](https://arxiv.org/abs/2610.29200) |
| `2026` | **SolarRenderer: Few-Step Generative Reference Rendering** | 通过控制与加速 LoRA 适配冻结视频骨干，将对齐的结构视频转成细节视频，并支持流式生成。 | [PDF](https://arxiv.org/abs/2610.28630) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Holo4D: Holistic 4D Reconstruction as Geometric Control for Video Diffusion** | 以整体四维几何重建作为密集结构条件控制视频扩散生成。 | [PDF](https://arxiv.org/abs/2610.25276) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | 驾驶 agent 共享显式重建三维地图，以几何控制图约束视频，并从选定的 rollout 关键帧逐步更新记忆。 | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie 将持久的游戏引擎状态与规则，连接到由白盒观测驱动的交互式神经渲染器。 | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model 通过可执行代理表示，连接编码世界大脑与视觉世界引擎。 | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | 预测关节化三维世界状态，经无参数图形桥转换为几何，再交由视频渲染器生成外观。 | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | 离线对照：编码智能体预先生成 Blender 物理草稿用于双向视频渲染（属单段预固定结构，非在线动作交互世界模型）。 | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | 条件传输对照：利用 4D 重建模型的压缩三维场景潜特征替代显式点云投影，减轻上游几何重建噪声传递。 | [PDF](https://arxiv.org/abs/2601.14674) |
| `2026` | **VerseCrafter: Dynamic Realistic Video World Model with 4D Geometric Control** | 利用四维几何控制图同时引导视频生成中的相机轨迹与多物体运动。 | [PDF](https://arxiv.org/abs/2601.05138) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | 从生成视频帧维护可更新三维空间点云记忆，并检索视角对齐参考图以保持长程视频空间一致性。 | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **FrameDiffuser: G-Buffer-Conditioned Diffusion for Neural Forward Frame Rendering** | 基于 G-Buffer 几何通道条件化扩散的前向神经帧渲染器。 | [PDF](https://arxiv.org/abs/2512.16670) |
| `2025` | **WorldMem: Long-term Consistent World Simulation with Memory** | 利用位姿和时间戳检索记忆帧，改善重访和长期场景一致性；视觉历史记忆与可执行世界规则分别讨论。 | [PDF](https://arxiv.org/abs/2504.12369) |
| `2025` | **PhysGen3D: Crafting a Miniature Interactive World from a Single Image** | 从单图构建小型三维可交互物理场景并通过 Mitsuba3 物理渲染合成阴影与运动（常规图形管线对照）。 | [PDF](https://arxiv.org/abs/2503.20746) |
| `2025` | **GEN3C: 3D-Informed World-Consistent Video Generation with Precise Camera Control** | 利用深度构建显式三维点云缓存投影引导精确相机控制与多视角一致视频生成。 | [PDF](https://arxiv.org/abs/2503.03751) |
| `2025` | **Cosmos-Transfer1: Conditional World Generation with Adaptive Multimodal Control** | 将多模态结构控制图转化为逼真交互视频的条件世界生成模型。 | [PDF](https://arxiv.org/abs/2503.14492) |
| `2025` | **CineMaster: A 3D-Aware and Controllable Framework for Cinematic Text-to-Video Generation** | 基于三维包围盒与显式相机位姿条件的文本生视频控制框架。 | [PDF](https://arxiv.org/abs/2502.08639) |
| `2025` | **MotionCanvas: Cinematic Shot Design with Controllable Image-to-Video Generation** | 解耦三维感知的物体运动轨迹与相机运镜控制以生成可控镜头。 | [PDF](https://arxiv.org/abs/2502.04299) |
| `2025` | **DiffusionRenderer: Neural Inverse and Forward Rendering with Video Diffusion Models** | 基于场景缓冲通道统一神经逆向与前向渲染的视频扩散框架。 | [PDF](https://arxiv.org/abs/2501.18590) |
| `2025` | **Diffusion as Shader: 3D-aware Video Diffusion for Versatile Video Generation Control** | 将三维追踪缓冲作为可控神经着色信号的 3D 感知视频扩散方法。 | [PDF](https://arxiv.org/abs/2501.03847) |
| `2024` | **Motion Prompting: Controlling Video Generation with Motion Trajectories** | 在采样前给定稀疏或稠密二维点追踪轨迹以控制双向视频生成（运动对应接口）。 | [PDF](https://arxiv.org/abs/2412.02700) |
| `2024` | **GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning** | 离线先驱：由 GPT 编写 Blender 物理脚本预渲染深度与边缘序列，引导单段视频扩散生成（无在线交互闭环）。 | [PDF](https://openaccess.thecvf.com/content/CVPR2024W/CVPM/html/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.html) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Matrix-Game 3.5: Enhancing Real-Time Streaming Interactive World Models with Patch Memory** | 引入块级记忆以增强长程一致性的实时流式交互世界模型。 | [PDF](https://arxiv.org/abs/2608.29910) |

</details>


<a id="papers-sec-5-2"></a>

#### 5.2 · Sim-to-Real 训练与实时流式生成

*比较数据配对、适配、因果采样、时延与记忆预算。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds** | MoWorld-1.5 是重建原生世界模型，串联全景先验初始化、语义导航规划、跨视角几何记忆扩展与带离群点修正的 3D 高斯泼溅重建，产出持久、可导航、实时渲染的 3D 世界。 | [PDF](https://arxiv.org/abs/2612.27264) |
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | NanoRelive 将实拍场景存储为可编辑解析 Gaussian 代理与紧凑 scene tokens，通过单步神经精修实现 43 FPS 实时视角切换、时刻回看与基于代理的物体编辑。 | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | 面向自演化代码世界模型的智能体框架（AuraWorld）：从单张参考图出发，编码智能体构建带验证任务代理的可执行世界，并在多轮迭代中审查修复 proxy-video 对以持续微调世界专属视频扩散渲染适配器。 | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | JiT-World 将后台编码智能体的按需场景/NPC 程序构建与四步因果流式视频渲染器通过遮挡感知 2D 包围盒相连：引擎在用户到达前异步生成 3D 盒世界与可执行的 NPC 交互程序，投影为 2D 盒条件并结合相机位姿检索的历史片段渲染，且直接用真实视频追踪的 2D 盒轨迹训练，无需配对 3D 网格资产。 | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | 用紧凑视觉 DSL 程序统一编码实体身份、位置、运动、时序、叠层与相机运动，经确定性编译栅格化为可预览可编辑控制视频以驱动 LoRA 微调的视频扩散模型。 | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling** | 面向白模代理条件世界渲染与几何记忆训练的多模态多保真度数据集。 | [PDF](https://arxiv.org/abs/2612.11702) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | 由显式交通仿真器向七个相机投影 HD map 与三维包围框，因果扩散渲染器经分阶段蒸馏生成环视视频。 | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **MaLiang: Painting Playable Game Worlds from Numbers** | MaLiang 通过轻量级类别池化编码器将游戏规则直接编辑的逐像素整数画布（Numerical Canvas）送入视频扩散 Transformer，省去引擎渲染代理视频步骤，单卡 22 FPS 流式响应实时规则修改。 | [PDF](https://arxiv.org/abs/2611.35782) |
| `2026` | **DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering** | DemoFoundry 结合编码智能体与生成式渲染合成逼真机器人演示：智能体既构建真值-proxy 视频对训练渲染器，又编写可执行物理仿真程序输出 proxy 视频并转译为写实观测。 | [PDF](https://arxiv.org/abs/2611.34671) |
| `2026` | **PlayRender: Streaming Neural Rendering for Interactive Worlds** | PlayRender 作为游戏引擎后端的流式神经渲染器，由引擎光栅化无纹理 3D proxy 严格决定运动与接触交互，再随仿真进程实时合成游戏级画面。 | [PDF](https://arxiv.org/abs/2611.38025) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | M2R（Mesh to Remember）在物体网格表面持久化存储渲染特征并在重返视角时通过光栅化检索，支持动态与多智能体共享外观，零样本迁移至编码智能体生成的 3D 世界（720p 40 FPS）。 | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | Zing-1.0 由可执行引擎按世界规则解析玩家动作并生成代理视频，交由与仿真更新同步的分块因果流式渲染器生成可玩画面。 | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 以 Invoker-Render、ProForcing 改进代码条件下的双向与四步流式渲染；主要贡献应与上游程序构建区分。 | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | 生成式渲染器把上游参考视频、目标首帧和提示转换为增强视频；状态和规则由上游程序维护。官方还提供从提示生成可玩游戏的 skill 与工作台。 | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering** | 以 G-buffer 条件控制视频扩散，并通过两阶段训练从合成监督适配真实影像，用于可控 sim-to-real 渲染。 | [PDF](https://arxiv.org/abs/2610.29200) |
| `2026` | **SolarRenderer: Few-Step Generative Reference Rendering** | 通过控制与加速 LoRA 适配冻结视频骨干，将对齐的结构视频转成细节视频，并支持流式生成。 | [PDF](https://arxiv.org/abs/2610.28630) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | three.js 游戏引擎维护地图、规则和状态，并根据玩家输入推进；语义帧连接引擎和流式 MiniMax-H3 渲染器，构成执行式模拟与生成外观分离的系统。 | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Proxy2World 通过跨模态流匹配从带位姿 RGBD 视频学习轻量代理条件生成，并提出 ProxyBench 评测不同场景与运动下的结构遵循度。 | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie 将持久的游戏引擎状态与规则，连接到由白盒观测驱动的交互式神经渲染器。 | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | 离线对照：编码智能体预先生成 Blender 物理草稿用于双向视频渲染（属单段预固定结构，非在线动作交互世界模型）。 | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **Generative World Renderer at the Speed of Play (AlayaRenderer-Flash)** | AlayaRenderer-Flash 将接收物理引擎结构化状态与 G-buffer 的生成式世界渲染器蒸馏为逾 30 FPS 的少步因果流式模型，支持实时可玩交互。 | [PDF](https://arxiv.org/abs/2607.18703) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | 结合因果视频世界建模、交互控制与 agent 调度，支持持续探索；其视频生成机制与可执行场景程序需分别讨论。 | [PDF](https://arxiv.org/abs/2607.07534) |
| `2026` | **Physical Simulator In-the-Loop Video Generation (PSIVG)** | 将物理仿真器嵌入视频生成闭环、耦合状态推进与神经渲染的框架。 | [PDF](https://arxiv.org/abs/2603.06408) |
| `2025` | **MotionStream: Real-Time Video Generation with Interactive Motion Controls** | 实时因果轨迹流式视频生成代表，展示在线流式条件注入与离线全序列草稿的时序差异。 | [PDF](https://arxiv.org/abs/2511.01266) |
| `2025` | **Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion** | 在训练中以 KV cache 展开自身生成的历史，并施加视频级监督，减轻自回归视频扩散的训练与推理上下文差异。 | [PDF](https://arxiv.org/abs/2506.08009) |
| `2025` | **Frame Context Packing and Drift Prevention in Next-Frame-Prediction Video Diffusion Models (FramePack)** | 将长帧历史压缩到有界上下文预算，并研究逐帧视频扩散的漂移抑制，作为生成组件收录。 | [PDF](https://arxiv.org/abs/2504.12626) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **RoboForcing: Streaming Action-Conditioned World Models across Embodiments** | RoboForcing 是基于 7,227 小时人机交互视频训练的跨构型流式动作条件视频世界模型（30B 总参 / 2.9B 激活），通过 2D 手部/夹爪投影轨迹与 4 步分块因果蒸馏实现流式生成（作为非代码流式视频世界模型对照）。 | [PDF](https://arxiv.org/abs/2612.28590) |
| `2026` | **Streaming Code World Model (Streaming CWM)** | CWM 的因果流式实现：报告配置中单 H200 用 5.1 秒生成 0.71 秒视频块，尚非实时交互。 | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |
| `2025` | **WorldPlay: Towards Long-Term Geometric Consistency for Real-Time Interactive World Modeling** | 面向实时交互式世界建模的长程几何一致因果流式模型。 | [PDF](https://arxiv.org/abs/2512.14614) |
| `2025` | **Memory Forcing: Spatio-Temporal Memory for Long-Horizon Interactive Video Generation** | 利用时空记忆强迫机制缓解长时程交互视频漂移的训练方法。 | [PDF](https://arxiv.org/abs/2510.03198) |
| `2024` | **From Slow Bidirectional to Fast Autoregressive Video Diffusion Models (CausVid)** | 将双向视频扩散教师蒸馏为高速因果自回归流式生成器的方法。 | [PDF](https://arxiv.org/abs/2412.07772) |
| `2024` | **Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion** | 通过逐帧噪声调度融合自回归与全序列扩散的序列生成范式。 | [PDF](https://arxiv.org/abs/2407.01392) |

</details>


<a id="papers-sec-5-3"></a>

#### 5.3 · Proxy 泄漏与跨 Proxy 不变性

*区分结构与运动遵循，以及不期望的 proxy 外观迁移。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Object Anchor:Scaling Instance-Centric Generative Video Rendering** | Object Anchor 针对 3D proxy 生成式视频渲染在物体运动与视角重访中的外观漂移问题，为每个物体建立持久空间锚点以维持跨视角、跨时间的实例级外观一致。 | [PDF](https://arxiv.org/abs/2612.14777) |
| `2026` | **OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry** | OmniStage 将独立提供且未对齐的前景主体与背景外观参考直接路由绑定到粗粒度 3D 几何代理，无需易出错的中间关键帧预对齐即可实现可控视频生成。 | [PDF](https://arxiv.org/abs/2612.06925) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | InterPlay 提出免训练混合动力学框架：由 VLM 智能体决定场景中哪些物体交由物理引擎仿真，再经两阶段条件化由冻结视频模型补全人物、光学等未建模动态。 | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics (PhysVideo)** | PhysVideo 构建“仿真—渲染—测量”闭环视频生成智能体，不仅校验仿真程序，还追踪测量渲染视频中的物体运动是否忠实于仿真轨迹，以更少采样次数显著超越仅检查仿真或依赖学习裁判的基线。 | [PDF](https://arxiv.org/abs/2612.03471) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | WorldLifter 从单张真实图像重建任务相关物体送入物理仿真器驱动交互，再通过 3D 锚点、实体中心记忆与跨视角注意力引导视频基础模型生成逼真可控的机器人交互视频并反哺真机策略。 | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **ProxyCam: Extreme-View Video Reshooting with Proxy Representation** | ProxyCam 用多模态大模型从源视频构建粗粒度 3D 基元动态代理，按源/目标机位渲染代理视频并通过 LoRA 微调视频模型，在极端视角重拍中实现高精度相机控制与新显露区域可控补全。 | [PDF](https://arxiv.org/abs/2612.00794) |
| `2026` | **ClayBench: Evaluating Text-to-Clay-to-Video Generation** | ClayBench 面向“文本→粘土 3D 代理（T2C）→视频渲染（C2V）”两阶段管线构建解耦评测基准，分离上游编码智能体 4D 布局失误与下游视频渲染保真失败。 | [PDF](https://arxiv.org/abs/2611.40848) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | ProxyGenBench 通过 60 个场景的 312 项用例系统评测代理引导视频生成的三项协同要求——结构保持、细节补全/伪影修正与多模态条件绑定，揭示 proxy 精细度过高反可能削弱补全能力的权衡。 | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | SimPWM 用无参规则物理仿真器维护机械臂与物体 3D proxy 再由视频模型渲染，并通过冻结仿真物体的反事实扰动检验视频渲染器是否真正遵循底层仿真状态。 | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **Coda-DaVinci: Reimagining Video Generation with Code2Video** | Coda-DaVinci 研究 proxy 粒度、物理和提示，并以任务自适应多 agent 框架选择生成路线、构建和修复场景 proxy。 | [PDF](https://arxiv.org/abs/2611.26595) |
| `2026` | **ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds** | ContextRenderer 面向游戏引擎多样化动态代理提出动态上下文学习与循环历史压缩，在长程交互中保持条件跟随与视觉连续性。 | [PDF](https://arxiv.org/abs/2611.25838) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 以 Invoker-Render、ProForcing 改进代码条件下的双向与四步流式渲染；主要贡献应与上游程序构建区分。 | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Proxy2World 通过跨模态流匹配从带位姿 RGBD 视频学习轻量代理条件生成，并提出 ProxyBench 评测不同场景与运动下的结构遵循度。 | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **WorldDraft: If Code Builds the World, Can Video Models Just Render It?** | 由 48 组可执行 4D 世界构造 432 个配对案例。固定动力学，改变代理精细度与外观提示，分别测运动和相机轨迹的保持程度、目标外观的实现程度。 | [PDF](https://arxiv.org/abs/2611.16217) |
| `2026` | **RenderBench: Benchmarking Render-to-Real Video Transfer with Reconstructed Digital Twins** | RenderBench 将可编辑三维数字孪生与代理渲染同真实目标视频配对，按物体、可见性、关节与运动定位代理到真实视频迁移的失真。 | [PDF](https://arxiv.org/abs/2610.08684) |
| `2026` | **PROWBench: Do Video Models Render What the Program Specifies?** | PROWBench 将渲染视频中的事件与可执行程序规格及事件日志进行对齐比较。 | [PDF](https://arxiv.org/abs/2610.02205) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | 条件传输对照：利用 4D 重建模型的压缩三维场景潜特征替代显式点云投影，减轻上游几何重建噪声传递。 | [PDF](https://arxiv.org/abs/2601.14674) |
| `2024` | **PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation** | 从单张图像提取二维刚体仿真轮廓并经扩散精修生成视频（物理先验渲染对照）。 | [PDF](https://arxiv.org/abs/2409.18964) |

</details>

[↑ 返回总览](#contents)

<a id="papers-sec-06"></a>

### Sec 6 · 闭环

*观察与在线编辑可以改变运行中世界的哪些部分？*

[6.1 观测反馈与回写门控](#papers-sec-6-1) · [6.2 世界编辑与存取档一致性](#papers-sec-6-2) · [6.3 实时操控与双时间尺度执行](#papers-sec-6-3)


<a id="papers-sec-6-1"></a>

#### 6.1 · 观测反馈与回写门控

*区分世界状态回写、外观记忆写入和开发阶段修订。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | 面向自演化代码世界模型的智能体框架（AuraWorld）：从单张参考图出发，编码智能体构建带验证任务代理的可执行世界，并在多轮迭代中审查修复 proxy-video 对以持续微调世界专属视频扩散渲染适配器。 | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | RehearseBot 通过多智能体将观测场景重建为带形式化任务规范的可重置物理沙箱，在真实执行前预演程序、检查安全约束并以快慢同步抑制漂移，在 ManiGuard 上将安全成功率从 11.7% 提升至 68.3%。 | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents** | PhysAgentGym 构建基于经典力学闭式物理定律的免标注自动验证代码执行环境，校验模型编写的 Python 仿真轨迹，并用验证筛选出的轨迹将 7B 代码模型微调至与前沿大模型持平。 | [PDF](https://arxiv.org/abs/2612.23406) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | 显式分离世界状态演化与视觉生成：通过可执行世界程序在观测中断期间仍按世界时间持续推进状态，经状态-外观 proxy 桥接冻结视频生成器，并由程序/观测双层验证器反馈修正。 | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | PhysHow 让编码智能体根据文本操作指南编写仿真场景、带安全约束的子目标与物理交互规则，并基于仿真诊断迭代修订直至通过自动化物理 fail-to-pass 检验，产出 500 个高有效率环境（PhysHow-Studio）并显著提升真机策略表现。 | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery** | PhysCoder 通过智能体算法发现从单目真实视频联合估计几何、物体位姿、相机参数与隐物理属性，自动构建物理落地的可执行仿真环境。 | [PDF](https://arxiv.org/abs/2612.16566) |
| `2026` | **Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning** | 将语义世界建模与几何重建耦合以从剪辑跳切电影中恢复共享 3D 世界：VLM 通过渲染对比构建初始可编程世界，再结合跨镜头对象身份与场景方向约束及点云/视频补全迭代精修。 | [PDF](https://arxiv.org/abs/2612.16144) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | 由协同 MLLM 智能体将全部 1,006 个 ScanNet++ 真实多视角扫描重建为可编辑的部件级场景程序（物体、部件、关节与物理属性），并结合部件几何对齐与观测引导的物理精修消除穿模与不稳定。 | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics (PhysVideo)** | PhysVideo 构建“仿真—渲染—测量”闭环视频生成智能体，不仅校验仿真程序，还追踪测量渲染视频中的物体运动是否忠实于仿真轨迹，以更少采样次数显著超越仅检查仿真或依赖学习裁判的基线。 | [PDF](https://arxiv.org/abs/2612.03471) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | 面向 code-to-video 的程序级 4D 状态验证与自改进框架（VideoRSI）：执行 3D 场景程序核查 2D VLM 判官难以发现的时空错误，并驱动拒绝采样微调与验证门控的 harness 自进化。 | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | M2R（Mesh to Remember）在物体网格表面持久化存储渲染特征并在重返视角时通过光栅化检索，支持动态与多智能体共享外观，零样本迁移至编码智能体生成的 3D 世界（720p 40 FPS）。 | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Eidetic Code World Model (Paintress)** | Paintress 将可执行几何 proxy 与共享度量坐标系下的 3D Gaussian 外观记忆耦合，分离写入与读出路径以消除回看时的纹理漂移，并提出 Expedition-33 外观保持基准。 | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | 由 MLLM 维护并修订全景世界状态，图像生成提出局部编辑，验证过程控制编辑是否被接受。 | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | 将 agent 规划、空间记忆与视频片段生成结合，以几何对齐和遮挡感知历史检索支持世界交互。 | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models** | 利用闭环执行反馈推动 Real-to-Sim 代码世界模型递归自我改进。 | [PDF](https://arxiv.org/abs/2611.40749) |
| `2026` | **GSExplorer: Interactive World Generation with a Persistent 3DGS World State** | 以持久 3D 高斯泼溅（3DGS）为世界状态的交互世界生成系统。 | [PDF](https://arxiv.org/abs/2611.01543) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState：将显式指定的 6-DoF 物体运动干预与视频模型生成的物理响应结合，并将生成后的几何与潜特征写回持久三维记忆。 | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | 驾驶 agent 共享显式重建三维地图，以几何控制图约束视频，并从选定的 rollout 关键帧逐步更新记忆。 | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **RealSimLoop: Online Real-to-Sim Adaptation via Differentiable Reduced-Order Simulation with Vision Feedback** | 将视觉反馈反向传播至可微降阶物理仿真器的在线 Real-to-Sim 自适应系统。 | [PDF](https://arxiv.org/abs/2609.09828) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Any Time, Any Space: A World-State-Centric Framework for Agentic Video Generation (ATAS)** | 将剧本编译为带空间和事件时间引用的镜头请求，检索配准场景与事件记忆，并在检查通过后将生成观测写入记忆。 | [PDF](https://arxiv.org/abs/2610.20571) |
| `2026` | **Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning** | Code as Worlds 通过提出、实例化、执行、渲染和验证的循环，发现可执行物理表示。 | [PDF](https://arxiv.org/abs/2608.27549) |

</details>


<a id="papers-sec-6-2"></a>

#### 6.2 · 世界编辑与存取档一致性

*比较编辑范围、未受影响状态的保留和序列化。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | NanoRelive 将实拍场景存储为可编辑解析 Gaussian 代理与紧凑 scene tokens，通过单步神经精修实现 43 FPS 实时视角切换、时刻回看与基于代理的物体编辑。 | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness (CEVR)** | 提出代码作为可执行视觉表示（CEVR）与 Image-to-Code-to-Image 编码智能体 harness，在显式对象、灯光与相机场景程序层实现可验证、可纠错的逼真图像生成。 | [PDF](https://arxiv.org/abs/2612.27210) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | 由视觉工具辅助的 LLM 智能体将场景布局与铰接角色动作编写为可持久保留的 3D 可执行程序并驱动视频渲染，后续局部编辑直接修改同一程序重渲；附 ComplexMotionIndoors 基准。 | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | 将编码智能体与参考视频模型围绕可验证可编辑 3D 场景程序耦合：把平面图编译为 Depth-UV-Front（DUVF）proxy 视频，配合区域路由参考条件与按持久 3D ID 缓存的对象级回访记忆。 | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | 发布 HiDream-O1-Video 与可编程世界模型 HiDream-A1：后者由编码智能体构建并修改可执行环境（实体状态、物理参数与行为规则），以语义推演引导视频扩散并结合实体锚定 World Memory，同时提出覆盖 38 类 1,064 回合的 API World Bench。 | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds** | Seoul Drive Model 将真实首尔街景与可编程交通动力学仿真结合，由 LLM 智能体把 what-if 场景需求编译为信号灯与车流规则并驱动街景视频生成。 | [PDF](https://arxiv.org/abs/2612.11222) |
| `2026` | **ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies** | ProxyEditor 通过重建局部可执行 3D proxy 指定目标几何与运动修改，实现任务无关且时空一致的视频编辑。 | [PDF](https://arxiv.org/abs/2612.10888) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | ST-CWM（Spatiotemporal Code World Model）以统一的可编辑任务规则契约同时约束机器人物理仿真与视频渲染，防止渲染过程篡改触发动作的时空事件条件。 | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | PAGen 将具身导航策略执行反馈纳入 Agentic 3D 场景生成闭环，结合难度感知结构化规划、标准/先知轨迹对比诊断与约束局部编辑，在 HM3D 与 HSSD 上提升策略性能与生成效率。 | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining** | 无需重训练即可对无限扩散世界进行可复现局部编辑的框架。 | [PDF](https://arxiv.org/abs/2612.05581) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | 由 MLLM 维护并修订全景世界状态，图像生成提出局部编辑，验证过程控制编辑是否被接受。 | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs** | BlenderFORGE 基于隔离的确定性 Blender 沙箱导出结构化状态并计算多轮强化学习奖励，训练开源多模态模型编写 bpy 代码精确编辑三维场景。 | [PDF](https://arxiv.org/abs/2611.10768) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | 分层规划预测区域与地块的类型化规格，固定过程生成器将其编译成场景；持久记录保留对象身份、边界约束和编辑，以支持流式加载与重访。 | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **CityCode: Building Agent-Operable 3D Cities from Sparse Aerial Observations** | 从每个区域一张航拍图构建可供 agent 操作的参数化 3D 城市，以带实体身份、版本化校验更新的代码状态持久保存。 | [PDF](https://arxiv.org/abs/2610.18342) |
| `2026` | **World Editing: Intervening on Executable Worlds at Increasing Depth (World Editing / IGMWorld)** | 在外观、实体和规则层面编辑可执行世界，以 IGMWorld / IGMBench 检查目标行为及无关行为的保持性。 | [PDF](https://arxiv.org/abs/2610.02331) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **SceneCode: Executable World Programs for Editable Indoor Scenes with Articulated Objects** | SceneCode 构建可编辑的室内世界程序，包含关节物体、仿真导出与持久场景组织。 | [PDF](https://arxiv.org/abs/2605.19587) |
| `2026` | **HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds** | 结合全景生成、轨迹规划、记忆视图扩展与三维合成；支持多视角重建及 WorldLens 的交互式 3DGS 渲染。 | [PDF](https://arxiv.org/abs/2604.14268) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | 面向多人共享关卡的扩散游戏引擎，读取去噪器中间特征预测增量位姿更新。 | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | 持久三维神经世界模型，结合历史像素潜变量与动作预测体素世界状态更新，缓解纯帧历史遗忘。 | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **Marble: A Multimodal World Model** | 官方发布介绍多模态三维世界生成、编辑与扩展，可导出 Gaussian splats 和网格；这些资产本身不意味着可执行动力学。 | [Project](https://worldlabs.ai/blog/marble-world-model) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing** | 评测对 Blender 程序的指令驱动编辑，用渲染检查暴露“代码可运行但几何结果错误”的问题。 | [PDF](https://arxiv.org/abs/2610.38231) |
| `2026` | **Code4Scene: Benchmarking Coding Agents for Constructing and Editing 3D Scenes** | Code4Scene 基于 170 个 Unreal Engine 任务直接检查引擎原生场景的任务完成度、物理合法性与非编辑区保持度，评测三维构建与精确编辑。 | [PDF](https://arxiv.org/abs/2609.36777) |

</details>


<a id="papers-sec-6-3"></a>

#### 6.3 · 实时操控与双时间尺度执行

*收录公开的实时运行系统；流式生成本身不代表实时交互。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **COMET: Compositional Memory for Temporally Consistent World Models** | COMET 从历史观测构建对应不同空间成分的组合式记忆，按目标机位与动作预测目标视角记忆并通过内存注意力注入 DiT 主干，兼顾局部细节与长程重访的全局空间一致性。 | [PDF](https://arxiv.org/abs/2612.28018) |
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | 面向自演化代码世界模型的智能体框架（AuraWorld）：从单张参考图出发，编码智能体构建带验证任务代理的可执行世界，并在多轮迭代中审查修复 proxy-video 对以持续微调世界专属视频扩散渲染适配器。 | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | 基于持久可执行代码世界的多智能体长视频生成框架（WorldMax）：将条件划分为粗 proxy 视频（几何/运动）、参考图（静态外观）与文本（语义）三通道，并依据 3D 前景重叠确定性推导镜头并行/串行依赖。 | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | JiT-World 将后台编码智能体的按需场景/NPC 程序构建与四步因果流式视频渲染器通过遮挡感知 2D 包围盒相连：引擎在用户到达前异步生成 3D 盒世界与可执行的 NPC 交互程序，投影为 2D 盒条件并结合相机位姿检索的历史片段渲染，且直接用真实视频追踪的 2D 盒轨迹训练，无需配对 3D 网格资产。 | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | 面向自动驾驶的智能体世界模型（DriveVerse）：在共享 harness 中集成 VLM 子智能体、交通执行层与可控多视角视频生成器，结合内层闭环交互与外层经验引导精修，并发布 90 个 Waymo 冲突场景的 DriveVerse Benchmark。 | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | CS:WM 提出面向多智能体环境的协同代码世界模型，将多智能体并发交互的可执行动力学与各观测者视角的视觉渲染解耦，在部分可观测条件下保持跨视角因果一致性。 | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **WorldScape 3.0: Reality-Grounded Agentic World Models for Open-Ended Interaction** | 面向开放式交互的现实锚定智能体世界模型。 | [PDF](https://arxiv.org/abs/2612.15307) |
| `2026` | **Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming** | 融合实时视频交互、在线编辑与代码驱动游戏机制的世界模型系统。 | [PDF](https://arxiv.org/abs/2612.05429) |
| `2026` | **FastCWM: Streaming Code World Models That Learn from Their Own Renders** | 通过蒸馏渲染反馈修复实现块边界免重启实时操控的流式代码世界模型。 | [PDF](https://arxiv.org/abs/2612.01144) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | 面向 code-to-video 的程序级 4D 状态验证与自改进框架（VideoRSI）：执行 3D 场景程序核查 2D VLM 判官难以发现的时空错误，并驱动拒绝采样微调与验证门控的 harness 自进化。 | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | Zing-1.0 由可执行引擎按世界规则解析玩家动作并生成代理视频，交由与仿真更新同步的分块因果流式渲染器生成可玩画面。 | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | 游戏引擎决定事件何时发生、结果如何以及相机状态，视频模型绘制交互细节。同一套游戏机制可以呈现出多种视觉效果。 | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | 显式三维状态神经世界模型：用神经网络实时更新三维占据网格与实体状态，并投射深度/语义图驱动扩散渲染器（显式状态 ≠ 执行代码）。 | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | 生成式渲染器把上游参考视频、目标首帧和提示转换为增强视频；状态和规则由上游程序维护。官方还提供从提示生成可玩游戏的 skill 与工作台。 | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | 编码智能体把玩家要求写成游戏代码与规则；引擎维护持久状态，因果视频模型根据低模画面生成细节视图。 | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | 编码智能体联合构建对象结构与规则，支持保留未受影响状态的运行时编辑，并结合执行状态与对象纹理记忆进行渲染。 | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | three.js 游戏引擎维护地图、规则和状态，并根据玩家输入推进；语义帧连接引擎和流式 MiniMax-H3 渲染器，构成执行式模拟与生成外观分离的系统。 | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector 利用视觉情境估计和显式玩法规则，控制游戏视频生成。 | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie 将持久的游戏引擎状态与规则，连接到由白盒观测驱动的交互式神经渲染器。 | [PDF](https://arxiv.org/abs/2608.27168) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Genie 4 is now available** | 支持实时文本操控与原生音频的交互世界产品发布；内部状态与动力学架构尚未公开。 | [Project](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) |
| `2026` | **Streaming Code World Model (Streaming CWM)** | CWM 的因果流式实现：报告配置中单 H200 用 5.1 秒生成 0.71 秒视频块，尚非实时交互。 | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |
| `2026` | **Hy-Nomas: Towards Free-form Interactive World Generation** | 用于实时操控与闭环编辑能力对照的自由交互世界生成系统。 | [PDF](https://arxiv.org/abs/2610.36729) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | 结合因果视频世界建模、交互控制与 agent 调度，支持持续探索；其视频生成机制与可执行场景程序需分别讨论。 | [PDF](https://arxiv.org/abs/2607.07534) |
| `2025` | **Introducing Odyssey-2: A General-Purpose World Model** | 官方发布的因果自回归视频世界模型，可用实时文本操控；作为交互视频对照，内部状态实现未完整披露。 | [Project](https://odyssey.systems/introducing-odyssey-2) |

</details>

[↑ 返回总览](#contents)

<a id="papers-sec-07"></a>

### Sec 7 · 评测与基准

*基准测试哪个环节，使用什么条件和指标？*

[7.1 功能评测体系](#papers-sec-7-1) · [7.2 评测陷阱与未覆盖问题](#papers-sec-7-2)


<a id="papers-sec-7-1"></a>

#### 7.1 · 功能评测体系

*同时收录独立基准和系统论文内部的评测；同一来源可跨评测层级。*

##### B1 · 可执行 3D／代码构建与世界编辑

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language** | DriveMirror 评测编码智能体从视频与语言构建可执行 Blender 动态驾驶场景的能力，重点检验自车与交通参与者运动分离、交互保真以及视锥外轨迹合理性。 | [PDF](https://arxiv.org/abs/2612.29442) |
| `2026` | **3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?** | 评测编码智能体能否构建单一可支撑多类活动的功能性 3D 仿真世界：涵盖 49 个整屋场景、14,219 个物体、471 项公开任务与 36,871 项隐藏交互测试，对比人工验证参考世界检验执行结果。 | [PDF](https://arxiv.org/abs/2612.25847) |
| `2026` | **4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling** | 面向视觉接地可执行 4D 世界建模的编码智能体评测基准（4DCodeArena）：包含 158 项 Blender 任务（79 图生 + 79 视频续写），通过 4,233 项封闭原子检查分离“世界构建”与“世界状态转移”。 | [PDF](https://arxiv.org/abs/2612.22564) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | 发布 HiDream-O1-Video 与可编程世界模型 HiDream-A1：后者由编码智能体构建并修改可执行环境（实体状态、物理参数与行为规则），以语义推演引导视频扩散并结合实体锚定 World Memory，同时提出覆盖 38 类 1,064 回合的 API World Bench。 | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **CAESR-Bench: Benchmarking Coding Agents for Executable Scene Replication** | 评测编码智能体构建目标场景可执行数字副本的能力（CAESR-Bench）：覆盖 15 领域 60 项任务，不依赖主观/LLM 裁判，纯以可执行定量测试分测重建、仿真、控制与诊断四大维度。 | [PDF](https://arxiv.org/abs/2612.19738) |
| `2026` | **Code Any Shape: Feedforward 3D Program Generation from a Single Image** | 提出通用几何语言 GeoFunc、61.7 万规模数据集 CAS-600K 与 CAS-Bench，结合 SFT 与分层执行奖励 RL 训练 VLM 单次前馈生成图像对齐的通用 3D 程序，以约 1/200 成本追平迭代式 Agent。 | [PDF](https://arxiv.org/abs/2612.11712) |
| `2026` | **SceneWright: Benchmarking Coding Agents on Multi-View Procedural 3D Modeling of Outdoor Scenes** | SceneWright 构建 50 个带精确度量 Blender 真值的户外程序化场景（共 100 项稀疏视角与密集视频任务），直接对照真值评测编码智能体的布局、语义、几何与外观重建精度。 | [PDF](https://arxiv.org/abs/2611.40692) |
| `2026` | **Asset4D-Bench: Benchmarking Coding Agents for Editable 3D and 4D Reconstruction** | Asset4D-Bench 通过 114 项条件评测编码智能体从图像/视频参考重建可编辑 Blender 3D/4D 场景及物体运动与交互关系的能力，并独立重开工程对照原生参考状态打分。 | [PDF](https://arxiv.org/abs/2611.33728) |
| `2026` | **3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games** | 3D GameDev Arena 包含 14 类共 108 个超长程从零构建三维网页游戏任务，联合代码功能验收、智能体试玩与人类盲测偏好评估编码智能体。 | [PDF](https://arxiv.org/abs/2611.24073) |
| `2026` | **VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender** | 用 242 个任务评估可执行 Blender 场景。Scene Check 重跑代码核对隐藏的 4D 场景事实，Screen Check 再检查这些事实能否在预览视频中看出来。 | [PDF](https://arxiv.org/abs/2611.15789) |
| `2026` | **Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds** | 用 145 个任务评估编码 agent 构建物体、场景和交互世界的能力。开放世界任务区分局部机关是否可用，以及依赖通行空间和持久状态的完整活动能否完成。 | [PDF](https://arxiv.org/abs/2611.09017) |
| `2026` | **VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions** | 评测编码智能体执行程序化视频编辑及控制非目标退化的综合基准。 | [PDF](https://arxiv.org/abs/2611.38660) |
| `2026` | **ReWorldBench: Evaluating Code-Based Reconstruction and Editing of Realistic 3D Scenes** | 评测基于代码的真实三维场景重建与编辑在结构及物理合法性上的表现。 | [PDF](https://arxiv.org/abs/2611.36206) |
| `2026` | **3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing** | 评测对 Blender 程序的指令驱动编辑，用渲染检查暴露“代码可运行但几何结果错误”的问题。 | [PDF](https://arxiv.org/abs/2610.38231) |
| `2026` | **UnityBench-Mini3D: Evaluating LLM Agents for 3D Game Development in Unity** | 用 Unity 项目和确定性的里程碑测试评测编码智能体对场景结构、组件配置和运行时行为的处理。 | [PDF](https://arxiv.org/abs/2610.35980) |
| `2026` | **BlenderWorld: Benchmarking Visual Agents for 3D Creation from Real-World References** | 通过多模态任务要求、渲染视图和任务评分细则，评估智能体创建的可编辑 Blender 场景。 | [PDF](https://arxiv.org/abs/2610.23986) |
| `2026` | **PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation** | PhySimCode 评测多模态大模型从物理运动视频反推控制规律、定量参数并重新生成可执行仿真代码的能力。 | [PDF](https://arxiv.org/abs/2610.15722) |
| `2026` | **ExeWorldBench: Benchmarking Code-Based Executable 3D World Modeling** | 评估单个机制、多阶段组合机械系统以及意图驱动的可执行三维世界合成。 | [PDF](https://arxiv.org/abs/2610.15166) |
| `2026` | **WorldBench: Evaluating LLMs on Three.js Voxel World Generation** | 评测 LLM 编写的 Three.js 体素世界；评判器既探索运行中的世界、又阅读代码，只有两者一致时才计为证据。 | [PDF](https://arxiv.org/abs/2610.10622) |
| `2026` | **WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?** | WorldSolver 评测 LLM 编码智能体识别物理模型并编写可执行数值求解器以模拟复杂动态物理演化的能力。 | [PDF](https://arxiv.org/abs/2610.08720) |
| `2026` | **Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos** | Video2World 从几何、动力学和功能三个方面，评价具身视频到交互世界的重建。 | [PDF](https://arxiv.org/abs/2610.04432) |
| `2026` | **Spec2Game: Can LLMs Generate Complete Playable Games from Detailed Specifications?** | 评测根据详细游戏规格（含受控规则变体）生成完整 Pygame 项目的能力，区分可执行性与规则是否被忠实实现。 | [PDF](https://arxiv.org/abs/2610.04253) |
| `2026` | **World Editing: Intervening on Executable Worlds at Increasing Depth (World Editing / IGMWorld)** | 在外观、实体和规则层面编辑可执行世界，以 IGMWorld / IGMBench 检查目标行为及无关行为的保持性。 | [PDF](https://arxiv.org/abs/2610.02331) |
| `2026` | **PhysCodeGym: Benchmarking Coding Agents for Physically Verifiable 4D Reconstruction** | 在形变、断裂与支撑物理干预下评测编码智能体 4D 代码重建能力的基准。 | [PDF](https://arxiv.org/abs/2610.17288) |
| `2026` | **4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes** | 评测编码智能体从视觉输入逆向合成可执行 4D 动态场景代码的基准。 | [PDF](https://arxiv.org/abs/2610.03715) |
| `2026` | **Code4Scene: Benchmarking Coding Agents for Constructing and Editing 3D Scenes** | Code4Scene 基于 170 个 Unreal Engine 任务直接检查引擎原生场景的任务完成度、物理合法性与非编辑区保持度，评测三维构建与精确编辑。 | [PDF](https://arxiv.org/abs/2609.36777) |
| `2026` | **GameLogicBench: Evaluating Coding Agents on Runtime Game Logic with Tick-Level State Assertions** | GameLogicBench 在多种可复现情景下，以逐仿真 tick 的状态检查验证 Godot 游戏规则。 | [PDF](https://arxiv.org/abs/2609.21562) |
| `2026` | **WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis** | WorldCoder-Bench 通过隐藏的运行时行为合同，评价具有物理依据的三维世界构建。 | [PDF](https://arxiv.org/abs/2606.01869) |
| `2026` | **3DCodeBench: Benchmarking Agentic Procedural 3D Modeling Via Code** | 面向智能体程序化三维代码建模与几何有效性的评测基准。 | [PDF](https://arxiv.org/abs/2606.01057) |
| `2026` | **VoxelCodeBench: Benchmarking 3D World Modeling Through Code Generation** | VoxelCodeBench 在 Unreal Engine 中执行体素世界生成代码，从符号理解、几何构建与多物体组合评测超越语法可执行性的三维空间正确性。 | [PDF](https://arxiv.org/abs/2604.02580) |

##### B2 · 结构到视频的渲染保真度

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | 由视觉工具辅助的 LLM 智能体将场景布局与铰接角色动作编写为可持久保留的 3D 可执行程序并驱动视频渲染，后续局部编辑直接修改同一程序重渲；附 ComplexMotionIndoors 基准。 | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization** | 通过多层次三维预演评测智能体视频生成与布局遵循度的基准。 | [PDF](https://arxiv.org/abs/2612.02018) |
| `2026` | **ClayBench: Evaluating Text-to-Clay-to-Video Generation** | ClayBench 面向“文本→粘土 3D 代理（T2C）→视频渲染（C2V）”两阶段管线构建解耦评测基准，分离上游编码智能体 4D 布局失误与下游视频渲染保真失败。 | [PDF](https://arxiv.org/abs/2611.40848) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | ProxyGenBench 通过 60 个场景的 312 项用例系统评测代理引导视频生成的三项协同要求——结构保持、细节补全/伪影修正与多模态条件绑定，揭示 proxy 精细度过高反可能削弱补全能力的权衡。 | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | SimPWM 用无参规则物理仿真器维护机械臂与物体 3D proxy 再由视频模型渲染，并通过冻结仿真物体的反事实扰动检验视频渲染器是否真正遵循底层仿真状态。 | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **WorldDraft: If Code Builds the World, Can Video Models Just Render It?** | 由 48 组可执行 4D 世界构造 432 个配对案例。固定动力学，改变代理精细度与外观提示，分别测运动和相机轨迹的保持程度、目标外观的实现程度。 | [PDF](https://arxiv.org/abs/2611.16217) |
| `2026` | **VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender** | 用 242 个任务评估可执行 Blender 场景。Scene Check 重跑代码核对隐藏的 4D 场景事实，Screen Check 再检查这些事实能否在预览视频中看出来。 | [PDF](https://arxiv.org/abs/2611.15789) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark** | 把编码智能体生成的游戏 blockout 渲染成保持实体、布局和时序一致的高质量视频；属于 renderer 相邻工作。 | [PDF](https://arxiv.org/abs/2610.31466) |
| `2026` | **RenderBench: Benchmarking Render-to-Real Video Transfer with Reconstructed Digital Twins** | RenderBench 将可编辑三维数字孪生与代理渲染同真实目标视频配对，按物体、可见性、关节与运动定位代理到真实视频迁移的失真。 | [PDF](https://arxiv.org/abs/2610.08684) |
| `2026` | **PROWBench: Do Video Models Render What the Program Specifies?** | PROWBench 将渲染视频中的事件与可执行程序规格及事件日志进行对齐比较。 | [PDF](https://arxiv.org/abs/2610.02205) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Proxy2World 通过跨模态流匹配从带位姿 RGBD 视频学习轻量代理条件生成，并提出 ProxyBench 评测不同场景与运动下的结构遵循度。 | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2023` | **VBench: Comprehensive Benchmark Suite for Video Generative Models** | 从 16 个维度系统评测视频生成模型质量与一致性的综合基准。 | [PDF](https://arxiv.org/abs/2311.17982) |

##### B3 · 持久性、重访一致性与因果动力学

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence** | WorldAtlas 构建面向世界智能的大规模统一世界生成评测基准，综合检验生成世界在跨视角与跨时间状态持久性、物理动力学一致性及相机/动作控制响应上的表现。 | [PDF](https://arxiv.org/abs/2612.29238) |
| `2026` | **LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models** | LotusTea-Bench 在 1,947 个样本与 53 类任务上评测动作条件视频世界模型的交互诱发状态记忆，通过两阶段评估将目标重现失败与历史状态恢复错误解耦（15 组 VWM 配置最高记忆分低于 55）。 | [PDF](https://arxiv.org/abs/2612.28941) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | CSVR 维护持久 3D 代码仿真并向每个机位投影粗着色 RGB 视频，驱动因果 LTX-2.5 渲染器单卡 H800 达 24 FPS 实时输出，系统对比了着色 RGB/白模/结构 proxy 精度与视锥外动作后切视角的一致性。 | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | 将小说到电影生成重构为“可执行世界演化 + 相机观测”：由动态世界图编译统一时间线 3D 模拟器输出各机位 proxy 观测以锚定多镜头外观生成，并提出六维世界持久性评测基准 SceneWorldBench。 | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation** | TrajPhysBench 先在物理仿真器中编写每个测试用例再生成提示词，使纯文本提示也具备精确物理轨迹族真值，用于捕捉多模态大模型裁判难以发现的运动物理错误。 | [PDF](https://arxiv.org/abs/2612.06538) |
| `2026` | **WBench-Long: Benchmarking Interactive World Models from Minute to Hour** | 评测分钟至小时级长时程交互世界模型的基准，揭示 2 分钟到 10 分钟的一致性急剧衰减。 | [PDF](https://arxiv.org/abs/2612.05396) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | 利用法线、实例图、世界／相机记忆和实例级注意力缓存，将持久外观记忆与代码世界几何对齐，并提出 CodeMemBench。 | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **SceneMemBench: A Benchmark for Scene Memory in Interactive Video World Models** | SceneMemBench 基于 33 个 Unreal 场景的 600 条受控轨迹与 60 条完整展开，分别诊断交互视频世界模型的已见视角回忆与新视角场景恢复能力，将记忆误差与轨迹漂移解耦。 | [PDF](https://arxiv.org/abs/2611.31803) |
| `2026` | **PhyCoVE: Benchmarking Physical Counterfactual Video Editing across Diverse Material Dynamics** | PhyCoVE 构建 533 个覆盖刚体、弹性与流体力学的物理反事实视频编辑评测样本（仿真部分由编码智能体调用对应物理求解器生成），发现前沿模型仅能复现约七分之一的物理变化。 | [PDF](https://arxiv.org/abs/2611.29184) |
| `2026` | **Eidetic Code World Model (Paintress)** | Paintress 将可执行几何 proxy 与共享度量坐标系下的 3D Gaussian 外观记忆耦合，分离写入与读出路径以消除回看时的纹理漂移，并提出 Expedition-33 外观保持基准。 | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **Non-penetrating World Models (NoPeBench)** | 提出 NoPeBench 评测交互式视频世界模型是否遵守障碍物碰撞约束而不穿模，并提出基于冻结 DiT 隐状态检测并修正不安全动作的轻量框架 NoPeWorld。 | [PDF](https://arxiv.org/abs/2611.27963) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | WorldRuler 用可执行三维规则图组织用户自定义规则、依赖与跨存取档物体状态，并与视频生成及感知反馈构成闭环。 | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Model** | StrideWorld 以运动前固定的真实初始几何和单步动作步幅为参照，揭示交互视频世界模型在相机漫游与组合路径下的场景形变与失速。 | [PDF](https://arxiv.org/abs/2611.24408) |
| `2026` | **SciWorldBench: Do Video World Models Really Understand Scientific Experiments?** | SciWorldBench 通过仅改动单一实验条件却产生互斥结果的成对科学实验评测视频世界模型，要求成对视频全部符合科学规律才算通过，暴露模型依赖表面视觉先验的问题。 | [PDF](https://arxiv.org/abs/2611.20899) |
| `2026` | **The Flip Test: Video World Models Fail to Learn the World State (FlipTest)** | 用近乎相同的初始帧、配对对照及密集参数扫描，测试视频预测能否在物理结果刚好翻转的边界上随之改变。 | [PDF](https://arxiv.org/abs/2611.19822) |
| `2026` | **LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction** | 面向长时程交互轨迹评测世界持久性与可导航性的基准。 | [PDF](https://arxiv.org/abs/2611.36088) |
| `2026` | **WorldProbe: When Video World Models Fall Apart under Long-Horizon Spatial Exploration** | 用目标条件多模态 agent 在线调整相机动作，探测视频世界模型的长时空间一致性。 | [PDF](https://arxiv.org/abs/2610.39721) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | 编码智能体把用户规则写成 Box World Engine，由持久属性和状态变量驱动神经视频渲染，并提出成对状态控制评测。 | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **WMEval: Evaluating Interactive World Models Grounded on Physical Simulations** | 以 Unity 物理仿真为真值，对交互式世界模型进行感知、状态和物理因果层面的对齐评测。 | [PDF](https://arxiv.org/abs/2610.33894) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | 编码智能体生成有类型的游戏定义；运行时先执行语义与空间状态规则，再调用冻结视频渲染器，之后接收与规则兼容的视觉反馈。 | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Execution Before Memory: Diagnosing Memory Failures in Video World Models** | 提出 MIST 评测将“指令要求的隐藏状态改变是否实际发生”与“后续帧是否记住该结果”解耦，指出视频世界模型的许多记忆失败实为执行缺失。 | [PDF](https://arxiv.org/abs/2610.23542) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | 编码智能体与轻量引擎维护可扩展世界状态表，生成粗粒度视觉条件，并纳入新出现的对象以支持持续交互。 | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Programmable World Model** | Programmable World Model 将包含非视觉事实的持久引擎状态，编译为视频生成控制信号。 | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **OPIS: An Input-Grounded Benchmark for Multi-Object Memory in Video World Models** | 面向视频世界模型多物体记忆与持久性的输入对齐评测基准。 | [PDF](https://arxiv.org/abs/2609.35052) |
| `2026` | **Training Object Permanence in World Models (WROP)** | 评测并训练交互世界模型物体恒存性与遮挡保持能力的工作与基准。 | [PDF](https://arxiv.org/abs/2609.28654) |
| `2026` | **Do Video Generators Track the World Across Segments? A Benchmark and Method for World-State Reasoning in Video Continuation (StateBench)** | 评测视频续写中跨片段世界状态追踪与推理能力的基准。 | [PDF](https://arxiv.org/abs/2609.03673) |
| `2026` | **Can Video World Models Track Unobserved World States? (Visual Shell Game)** | 通过动作条件“三杯猜球”视频测试与置换群状态追踪分析，检验视频世界模型能否在长交换序列与视野外演化中维护可修订的隐藏世界状态。 | [PDF](https://arxiv.org/abs/2608.30692) |
| `2026` | **WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models** | 从动作、视觉、物理和记忆评测长时交互世界模型，并在协议中处理动作与轨迹混杂。 | [PDF](https://arxiv.org/abs/2606.31672) |
| `2026` | **Current World Models Lack a Persistent State Core (WRBench)** | WRBench 将移开镜头作为可观测性干预，在 23 个模型的 9,600 段视频上检验视野外物理事件是否随时间持续演化而非停滞在离开瞬间。 | [PDF](https://arxiv.org/abs/2606.20545) |
| `2026` | **WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation** | 以 case 级和 turn 级测量，从多个互补维度评估多轮交互视频世界模型。 | [PDF](https://arxiv.org/abs/2605.25874) |
| `2026` | **World Action Verifier: Self-Improving World Models via Forward-Inverse Asymmetry** | 利用正逆向不对称性区分视觉状态合理性与动作可达性的验证框架。 | [PDF](https://arxiv.org/abs/2604.01985) |
| `2026` | **Out of Sight, Out of Mind? Evaluating State Evolution in Video World Models (StEvo-Bench)** | 评测视频世界模型中视野外状态演化与隐含动力学追踪能力的基准。 | [PDF](https://arxiv.org/abs/2603.13215) |
| `2026` | **WorldBench: Benchmarking Physical Understanding of World Models by Isolating Physics Concepts (WorldBench (Phys.))** | 通过 469 段视频隔离检验单一物理概念理解能力的物理世界模型基准。 | [PDF](https://arxiv.org/abs/2601.21282) |
| `2025` | **LoopNav: Benchmarking Spatial Consistency in World Models** | 评测交互式世界模型在闭环重访历史视角时的空间一致性（评测对照）。 | [PDF](https://arxiv.org/abs/2505.22976) |
| `2025` | **WorldScore: A Unified Evaluation Benchmark for World Generation** | 统一评测世界生成可控性、相机重投影与时空一致性的基准。 | [PDF](https://arxiv.org/abs/2504.00983) |
| `2025` | **VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness** | 在 VBench 基础上新增 18 项物理、常识与可控性内在忠实度维度的评测套件。 | [PDF](https://arxiv.org/abs/2503.21755) |
| `2025` | **VideoPhy-2: A Challenging Action-Centric Physical Commonsense Evaluation in Video Generation** | 面向高难度动作交互场景的视频模型物理常识评测基准。 | [PDF](https://arxiv.org/abs/2503.06800) |
| `2025` | **Do generative video models understand physical principles? (Physics-IQ)** | 基于 396 组多视角真实物理录像对比检验视频模型物理规律理解的基准。 | [PDF](https://arxiv.org/abs/2501.09038) |
| `2024` | **VideoPhy: Evaluating Physical Commonsense for Video Generation** | 评测文生视频模型物理常识遵循与语义一致性的基准。 | [PDF](https://arxiv.org/abs/2406.03520) |

##### B4 · 下游具身效用

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | RehearseBot 通过多智能体将观测场景重建为带形式化任务规范的可重置物理沙箱，在真实执行前预演程序、检查安全约束并以快慢同步抑制漂移，在 ManiGuard 上将安全成功率从 11.7% 提升至 68.3%。 | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | PhysHow 让编码智能体根据文本操作指南编写仿真场景、带安全约束的子目标与物理交互规则，并基于仿真诊断迭代修订直至通过自动化物理 fail-to-pass 检验，产出 500 个高有效率环境（PhysHow-Studio）并显著提升真机策略表现。 | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | 面向自动驾驶的智能体世界模型（DriveVerse）：在共享 harness 中集成 VLM 子智能体、交通执行层与可控多视角视频生成器，结合内层闭环交互与外层经验引导精修，并发布 90 个 Waymo 冲突场景的 DriveVerse Benchmark。 | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model** | EleNav 用代码世界模型生成动态电梯社交导航仿真世界训练动作策略，并在实机部署阶段预测行人运动以在执行前修正不安全动作，在 Unitree A2-W 真机电梯大厅实测成功率达 93.3%（56/60）。 | [PDF](https://arxiv.org/abs/2612.07016) |
| `2026` | **RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds?** | 评测编码智能体从单张照片重建物理交互 3D 世界的保真度（RIFT）：基于 88 个真实激光扫描房间的 100 项任务，在 MuJoCo/Isaac Sim/SAPIEN 上评测外观、结构、交互与 Franka 机器人接触操作可用性。 | [PDF](https://arxiv.org/abs/2611.41314) |
| `2026` | **DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering** | DemoFoundry 结合编码智能体与生成式渲染合成逼真机器人演示：智能体既构建真值-proxy 视频对训练渲染器，又编写可执行物理仿真程序输出 proxy 视频并转译为写实观测。 | [PDF](https://arxiv.org/abs/2611.34671) |
| `2026` | **WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions** | 以配对真实执行评估动作条件机器人世界模型，覆盖状态正确性、交互空间对齐、局部交互保真及多视角动作一致性。 | [PDF](https://arxiv.org/abs/2610.18826) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten 将程序定义的仿真后端连接到共享实时渲染器，并复用 agent 的文字技能手册。 | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Scaling Robot Policy Evaluation via Discrete Diffusion World Model (dWorldEval)** | 通过离散扩散世界模型联合预测画面与任务进度的机器人策略评测框架。 | [PDF](https://proceedings.mlr.press/v306/li26hi.html) |
| `2026` | **RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies** | 将并行仿真与标准化真机操作评测对齐的统一具身基准。 | [PDF](https://arxiv.org/abs/2607.04434) |
| `2026` | **DiscoverPhysics: Benchmarking LLMs for Out-of-the-Box Scientific Thinking** | 评测大语言模型在未知物理环境中发现物理规律与检验科学假设的基准。 | [PDF](https://arxiv.org/abs/2605.26087) |
| `2026` | **RoboWM-Bench: A Benchmark for Evaluating World Models in Robotic Manipulation** | 对照仿真执行结果系统评测机器人操作世界模型的基准。 | [PDF](https://arxiv.org/abs/2604.19092) |
| `2026` | **ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence** | 评测前沿智能体交互式探索与未知环境规则发现能力的基准。 | [PDF](https://arxiv.org/abs/2603.24621) |
| `2026` | **WorldArena: A Unified Benchmark for Evaluating Perception and Functional Utility of Embodied World Models** | 联合评测具身世界模型在视频生成、物理仿真与策略评估三重角色下表现的统一基准。 | [PDF](https://arxiv.org/abs/2602.08971) |
| `2025` | **Pseudo-Simulation for Autonomous Driving (NAVSIM v2)** | 衔接开环数据集与响应式闭环评测的自动驾驶伪仿真基准。 | [PDF](https://arxiv.org/abs/2506.04218) |
| `2025` | **WorldGym: World Model as An Environment for Policy Evaluation** | 在动作条件视频世界模型内运行闭环策略并与真机评测相关联的基准。 | [PDF](https://arxiv.org/abs/2506.00613) |
| `2024` | **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** | 面向开环规划评测的数据驱动非响应式自动驾驶基准。 | [PDF](https://arxiv.org/abs/2406.15349) |
| `2024` | **Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving** | 基于 220 条 CARLA 交互路线的端到端闭环自动驾驶评测基准。 | [PDF](https://arxiv.org/abs/2406.03877) |
| `2024` | **Evaluating Real-World Robot Manipulation Policies in Simulation (SIMPLER)** | 通过校准显式仿真器对齐真机机器人策略排序（Pearson r 与 MMRV）的基准。 | [PDF](https://arxiv.org/abs/2405.05941) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models (StateAliasBench)** | StateAliasBench 配对可见 GUI 条件相同、未来却不同的案例，诊断隐藏转移状态。 | [PDF](https://arxiv.org/abs/2609.32679) |
| `2025` | **Text2World: Benchmarking Large Language Models for Symbolic World Model Generation** | Text2World 以多样化域和执行指标评价文本到 PDDL 世界模型的生成。 | [PDF](https://arxiv.org/abs/2502.13092) |

</details>


<a id="papers-sec-7-2"></a>

#### 7.2 · 评测陷阱与未覆盖问题

*检查评判器分歧、预算匹配、反馈冲突与系统性能报告。*

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence** | WorldAtlas 构建面向世界智能的大规模统一世界生成评测基准，综合检验生成世界在跨视角与跨时间状态持久性、物理动力学一致性及相机/动作控制响应上的表现。 | [PDF](https://arxiv.org/abs/2612.29238) |
| `2026` | **LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models** | LotusTea-Bench 在 1,947 个样本与 53 类任务上评测动作条件视频世界模型的交互诱发状态记忆，通过两阶段评估将目标重现失败与历史状态恢复错误解耦（15 组 VWM 配置最高记忆分低于 55）。 | [PDF](https://arxiv.org/abs/2612.28941) |
| `2026` | **TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation** | TrajPhysBench 先在物理仿真器中编写每个测试用例再生成提示词，使纯文本提示也具备精确物理轨迹族真值，用于捕捉多模态大模型裁判难以发现的运动物理错误。 | [PDF](https://arxiv.org/abs/2612.06538) |
| `2026` | **Real2SimLab: A Unified Platform for Real-to-Simulation Transfer** | Real2SimLab 为 Real-to-Sim 迁移提供统一评测与防污染数据生成平台，运行智能体根据视频编写的仿真程序并调用各基准原生评分器，覆盖 47 个编码智能体与 6 个基准。 | [PDF](https://arxiv.org/abs/2611.34849) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | ProxyGenBench 通过 60 个场景的 312 项用例系统评测代理引导视频生成的三项协同要求——结构保持、细节补全/伪影修正与多模态条件绑定，揭示 proxy 精细度过高反可能削弱补全能力的权衡。 | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **SceneMemBench: A Benchmark for Scene Memory in Interactive Video World Models** | SceneMemBench 基于 33 个 Unreal 场景的 600 条受控轨迹与 60 条完整展开，分别诊断交互视频世界模型的已见视角回忆与新视角场景恢复能力，将记忆误差与轨迹漂移解耦。 | [PDF](https://arxiv.org/abs/2611.31803) |
| `2026` | **StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Model** | StrideWorld 以运动前固定的真实初始几何和单步动作步幅为参照，揭示交互视频世界模型在相机漫游与组合路径下的场景形变与失速。 | [PDF](https://arxiv.org/abs/2611.24408) |
| `2026` | **Events, Not Pixels: Where World Models Get the Return Wrong** | 在匹配预算下用真实转移替换部分想象转移诊断回报误差；对所测模型，奖励或终止事件比视觉误差大的帧更影响回报。 | [PDF](https://arxiv.org/abs/2610.29435) |
| `2026` | **WorldBench: Evaluating LLMs on Three.js Voxel World Generation** | 评测 LLM 编写的 Three.js 体素世界；评判器既探索运行中的世界、又阅读代码，只有两者一致时才计为证据。 | [PDF](https://arxiv.org/abs/2610.10622) |
| `2026` | **When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models** | 说明 LLM 合成的代码世界模型即使通过转移准确率检验，仍可能因少数关键动力学出错而在博弈中失败；主张以对规划是否够用、而非预测准确率作为验收标准。 | [PDF](https://arxiv.org/abs/2607.14169) |
| `2026` | **ScratchWorld: Evaluating If World Models Compute Executable Consequences** | ScratchWorld 利用可回放验证的 Scratch 转移与变化字段指标，评价可执行后果。 | [PDF](https://arxiv.org/abs/2606.31689) |
| `2026` | **WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models** | 从动作、视觉、物理和记忆评测长时交互世界模型，并在协议中处理动作与轨迹混杂。 | [PDF](https://arxiv.org/abs/2606.31672) |
| `2026` | **WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation** | 以 case 级和 turn 级测量，从多个互补维度评估多轮交互视频世界模型。 | [PDF](https://arxiv.org/abs/2605.25874) |

<details>
<summary>机制、评测与范围对照</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models (StateAliasBench)** | StateAliasBench 配对可见 GUI 条件相同、未来却不同的案例，诊断隐藏转移状态。 | [PDF](https://arxiv.org/abs/2609.32679) |

</details>

[↑ 返回总览](#contents)

<a id="papers-retained"></a>

### 保留来源与后续补查

其他来源继续保留为背景和后续补查材料，相关综述仍列在下一栏目；不删主库条目。

<details>
<summary>195 条保留来源</summary>

| 年份 | 论文 | 核心机制与简介 | 链接 |
|---|---|---|:-:|
| `2026` | **A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models** | 综述引用文献（09-challenges）：A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models。 | [PDF](https://arxiv.org/abs/2612.08422) |
| `2026` | **DominoPlanner: Making Physical Dynamics Programmable in Video Generation** | 将显式可编程物理动力学规划与视频生成耦合，实现物理过程可控的视频世界合成。 | [PDF](https://arxiv.org/abs/2612.02403) |
| `2026` | **MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds** | MeshAxiom 是面向可编程世界的智能体原生 3D 基础栈：其基于 60 万个低面数 Unreal 资产训练的 MeshAxiom-Base 按指定面数预算直接生成显式低模网格，使编码智能体能够检查修复网格、绑定骨骼、精修材质，并将资产复用于装配体与动画场景程序。 | [PDF](https://arxiv.org/abs/2611.36484) |
| `2026` | **Neural Rendering Compiler: Generative Video Models as Programmable Renderers (NeurCo)** | Neural Rendering Compiler（NeurCo）先自动探测冻结视频模型的能力手册，再将对象、约束、事件与相机的中间表示编译为模型特定执行策略，将视频模型抽象为可编程渲染器（附 VComBench）。 | [PDF](https://arxiv.org/abs/2611.34680) |
| `2026` | **Lab2Sim: Agentic Generation of Interactive Laboratory Equipment from Operation Videos** | Lab2Sim 通过四智能体协作从操作视频生成可编辑 Blender 实验器材并集成物理属性、内部腔体与铰接机构，在 RoboTwin 中复现可交互实验室仿真环境。 | [PDF](https://arxiv.org/abs/2611.33705) |
| `2026` | **Playfulness as Feedback for Agentic Game Development (Play2Evolve)** | Play2Evolve 提出初始化—修复—演化三阶段递归游戏开发框架，利用自动试玩反馈改进玩法与功能，并将视频生成模型产出的动静态素材融入可执行游戏代码。 | [PDF](https://arxiv.org/abs/2611.33457) |
| `2026` | **EmbodiedStudio: A Task-Driven Simulation Generation Platform for Embodied Learning and Evaluation** | EmbodiedStudio 让编码智能体在闭环仿真反馈与独立审查下联合编写并调试场景、任务、机器人行为与状态化评分程序，产出可复现的具身学习仿真环境。 | [PDF](https://arxiv.org/abs/2611.32534) |
| `2026` | **CodeWAM: A Code World Action Model for End-to-End Autonomous Driving** | CodeWAM 用可执行代码推演候选规划下的自车运动状态，并与学习式视觉场景模型联合评估端到端驾驶未来后果。 | [PDF](https://arxiv.org/abs/2611.32483) |
| `2026` | **MAGPIE: Agentic Multi-Reference Image Generation via Executable Scene Construction** | MAGPIE 让编码智能体编写并校验可执行 Blender 3D proxy 场景以显式规划多参考主体布局，再以 proxy 渲染结果作为视觉计划引导图像生成器合成最终画面。 | [PDF](https://arxiv.org/abs/2611.32462) |
| `2026` | **CodeHOI: Code with Agents for Physically Plausible 4D Hand-Object Interaction** | CodeHOI 通过物体、手物交互与评测多智能体将多材质 4D 手物交互编写为调用物理求解器的可执行程序并校验物理规律，同时发布含 100 项任务的 CodeHOI-Bench。 | [PDF](https://arxiv.org/abs/2611.31976) |
| `2026` | **VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments** | VeriWorld 在具备可执行动作与确定性验证器的交互式三维环境中对比视觉、结构化与联合输入，揭示感知到结构的推理鸿沟与协议敏感性。 | [PDF](https://arxiv.org/abs/2611.30226) |
| `2026` | **GameAnything: From Any Inspirations to Playable Game Worlds** | GameAnything 将多模态灵感转化为现有游戏的可玩世界扩展，集成编码智能体、独立试玩评论器、持久开发状态与经验记忆，并配套 GameAnything-Bench。 | [PDF](https://arxiv.org/abs/2611.29238) |
| `2026` | **3DCodeFactory: Scaling Training Data for 3D Code Agents** | 3DCodeFactory 从纯文本自动构建视觉锚点、建模规范、功能评分标准与 5,045 条多轮交互 3D 场景编程轨迹（3DCodeFactory-Data），大幅提升开源模型在 BlenderWorld 与 3DCodeBench 上的表现。 | [PDF](https://arxiv.org/abs/2611.28783) |
| `2026` | **From Point Clouds to Engineering Models: Benchmarking Agentic 3D Reconstruction in the Built Environment (S2Bench)** | S2Bench 将建筑场景级 Scan-to-BIM 形式化为 128 个真实点云扫描的 agentic 3D 编程重建基准，检验编码智能体在实时 CAD/BIM 内核中满足语义与工程约束的能力。 | [PDF](https://arxiv.org/abs/2611.28197) |
| `2026` | **Beyond Appearance: Evidence-Guided Programmatic 3D Scene Reconstruction with Agentic Lighting Reasoning (LightHarness)** | LightHarness 在免训练的 image-to-code 程序化 3D 场景重建中引入几何/本征光照线索与光照推理记忆（Lighting Reasoning Memory），解耦几何、材质与光源误差以支持重打光与编辑。 | [PDF](https://arxiv.org/abs/2611.24565) |
| `2026` | **ABSClaw: From Invented Worlds to Reality-Grounded Social Simulation** | ABSClaw 将自然语言需求编译为基于人口普查、地理与真实网络数据及 26 种原子状态转移操作的可执行社会仿真世界，并提出含 193 项任务的 ABSBench。 | [PDF](https://arxiv.org/abs/2611.24517) |
| `2026` | **SceneAgent: A Multi-Agent Framework for Portable Game Scene Generation (SceneAgent (portable game scenes))** | 用持久化的 SceneContext 保存构建中的游戏场景。构建 agent 可跨引擎复用布局技能，由适配器转换坐标、绑定资产并导出场景。 | [PDF](https://arxiv.org/abs/2611.17821) |
| `2026` | **OCTAVE: A Capability-Resolved Benchmark for End-to-End HTML5 Game Generation** | 针对 180 个 HTML5 游戏任务设置 1,800 条要求，通过静态源代码评判显式功能以及游戏系统间的深层关联。 | [PDF](https://arxiv.org/abs/2611.17681) |
| `2026` | **Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning** | 在 44 个情境中评估生成的部分可观测随机博弈模型，分别检验模型能否合法执行、结构与参考模型是否吻合，以及语义是否忠实。 | [PDF](https://arxiv.org/abs/2611.14419) |
| `2026` | **PhysOPSD: Code as Privilege for Physically Plausible Video Generation** | PhysOPSD 将 PhysOPSD-Engine 生成的可执行物理仿真代码作为特权物理上下文，结合共享噪声下的受控参数变体对视频生成模型做在线自蒸馏，仅 3K 样本显著改善物理合理性。 | [PDF](https://arxiv.org/abs/2611.12411) |
| `2026` | **How Many Exposures Does a World Model Need? Learning Mechanics in Unseen Games at Test Time (MechEval)** | 提出基于 ARC-AGI-3 程序定义游戏的 MechEval 评测（覆盖 20 款游戏的 69 种机制），量化世界模型在测试时掌握未见规则所需的暴露次数，并构建测试时更新基线 WARC。 | [PDF](https://arxiv.org/abs/2611.12324) |
| `2026` | **Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines** | Spatial Harness 将视觉场景表示成物理引擎中的显式可执行世界状态，由推理器执行视角变换并借助引擎测量与诊断视图支撑 VLM 空间推理。 | [PDF](https://arxiv.org/abs/2611.11344) |
| `2026` | **WorldFoundry: Towards Unified Infrastructure for World Intelligence** | WorldFoundry 构建覆盖视频、3D/4D、具身动作与交互世界系统的统一开源评测基础设施，登记 270 个模型、74 个基准与 62 项指标，并将执行就绪度与评测结论分离留痕。 | [PDF](https://arxiv.org/abs/2611.10771) |
| `2026` | **MKD2World: A Typed Spatial MarkDown World Model For Web Agents** | MKD2World 将桌面网页序列化为编码元素类型、坐标框与控件状态的 Typed Spatial Markdown，用于动作条件下一状态预测以辅助网页智能体决策。 | [PDF](https://arxiv.org/abs/2611.06544) |
| `2026` | **WebHarbor: Docking Real Websites for Evolving GUI Agent Environments** | 编码 agent 根据新任务扩展容器化的网站副本，由人工核对界面与业务流程。共提供 153 个可执行网站环境。 | [PDF](https://arxiv.org/abs/2611.03634) |
| `2026` | **Creating Hybrid Interactive Narrative Systems with LLM: From Formal Description to Evaluation** | 叙事事件写成带前置条件与效果的操作。三种叙事管理器在同一组事实和目标上行动，生成的故事轨迹可以按规划序列比较。 | [PDF](https://arxiv.org/abs/2611.02807) |
| `2026` | **PROWL-2: Fidelity-Gated Exploration for Multi-Agent World-Model Dual Curricula** | 综述引用文献（09-challenges）：PROWL-2: Fidelity-Gated Exploration for Multi-Agent World-Model Dual Curricula。 | [PDF](https://prowl.odyssey.ml/PROWL-2.pdf) |
| `2026` | **Counterfactual Debugging the World Model Transfer Gap** | 综述引用文献（07-evaluation）：Counterfactual Debugging the World Model Transfer Gap。 | [PDF](https://mingxuan.me/assets/papers/ctf_debugging.pdf) |
| `2026` | **CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning** | 通过智能体强化学习将视觉观测编码为可执行程序表示，连接视觉感知与逆向世界程序构建。 | [PDF](https://arxiv.org/abs/2611.40817) |
| `2026` | **Swerve, Don't Wait: In-Flight Action Response for Interactive World Models** | 综述引用文献（09-challenges）：Swerve, Don't Wait: In-Flight Action Response for Interactive World Models。 | [PDF](https://arxiv.org/abs/2611.40351) |
| `2026` | **Temporally Abstract Bisimulation in Learned World Models** | 综述引用文献（02-foundations）：Temporally Abstract Bisimulation in Learned World Models。 | [PDF](https://arxiv.org/abs/2611.38427) |
| `2026` | **Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation** | 综述引用文献（08-applications, 09-challenges）：Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation。 | [PDF](https://arxiv.org/abs/2611.31098) |
| `2026` | **SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction** | 综述引用文献（01-introduction, 09-challenges）：SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction。 | [PDF](https://arxiv.org/abs/2611.26994) |
| `2026` | **RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop** | 综述引用文献（08-applications, 09-challenges）：RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop。 | [PDF](https://arxiv.org/abs/2611.23855) |
| `2026` | **FastFrames: Video Generation at Interactive Latency** | 综述引用文献（09-challenges）：FastFrames: Video Generation at Interactive Latency。 | [PDF](https://arxiv.org/abs/2611.23226) |
| `2026` | **Interactive World Simulation with Cosmos for Physical AI** | 综述引用文献（08-applications）：Interactive World Simulation with Cosmos for Physical AI。 | [PDF](https://arxiv.org/abs/2611.06627) |
| `2026` | **Wave Forcing: Towards Speed-of-Light Streaming Video Generation** | 综述引用文献（09-challenges）：Wave Forcing: Towards Speed-of-Light Streaming Video Generation。 | [PDF](https://arxiv.org/abs/2611.00859) |
| `2026` | **Beyond Plausible Prediction: Safety Sufficiency in Web World Models (SafeWebWorld)** | SafeWebWorld 在五大网页安全域检验 Web 世界模型的“安全充分性”，揭示即使 86.1% 的预测语义合理，仍常缺失支撑执行/询问/拦截授权决策的关键信息。 | [PDF](https://arxiv.org/abs/2610.40798) |
| `2026` | **DyCraft: An Agentic System for Long-Horizon 4D Scene Generation** | DyCraft 将长程 4D 动画场景代码生成分解为静态 3D 场景构建、可逐帧独立验证的 3D 关键帧分镜以及局部运动编写，大幅减少穿模与物理支撑错误。 | [PDF](https://arxiv.org/abs/2610.40754) |
| `2026` | **Fight World Model: Customizable Combat through Visual Interaction Proxies** | 将可执行的战斗状态和规则解析与视频渲染分开，用绑定身份和时间的交互代理保持攻击、受击与生命状态一致。 | [PDF](https://arxiv.org/abs/2610.40607) |
| `2026` | **Gym-Anything for Robotics: Scaling physical simulations with digital agents** | 把仿真创建视为编码智能体任务，构建并审计 RoboWorld 物理仿真环境；作为 3D/模拟器构建支撑工作收录。 | [PDF](https://arxiv.org/abs/2610.40565) |
| `2026` | **Algebraic World Model: From Exploration to Proofs** | 通过可执行 Python 假设、类型化规则和 Lean 证明探索未知游戏中的可达性与不可达性。 | [PDF](https://arxiv.org/abs/2610.40503) |
| `2026` | **Wizard: Manipulate Any World in Real Time via Agentic Control** | 用骨架和几何代理结合显式游戏状态，支持实时、可泛化的视频世界控制；摘要未证明代码是世界表示。 | [PDF](https://arxiv.org/abs/2610.40339) |
| `2026` | **Cinematize from Unreal: Agentic Choreography for Controllable World Simulation (CineU)** | 把 Unreal 工程作为可检查的持久世界，利用智能体生成代码执行并验证操作，通过几何约束、时间线和局部修复完成世界编排。 | [PDF](https://arxiv.org/abs/2610.38468) |
| `2026` | **Learning to Code the World: Harness Evolution for Compositional 3D Reconstruction (SceneEvolve)** | 用可执行代码表示组合式 3D 场景，并在固定模型和执行后端的条件下演化重建 harness。 | [PDF](https://arxiv.org/abs/2610.37046) |
| `2026` | **VibeVideoBench: Evaluating Multimodal Agents on Code-Driven Video Generation** | VibeVideoBench 在无生成视频模型的沙箱中评测多模态智能体纯靠编写代码渲染音视频的 239 个任务，结合程序规格检查与细粒度准则打分。 | [PDF](https://arxiv.org/abs/2610.35864) |
| `2026` | **PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds** | 由 VLM 提出可执行物理世界，确定性物理引擎验证反事实分支并生成可验证的训练任务。 | [PDF](https://arxiv.org/abs/2610.34921) |
| `2026` | **SceneAgent: An Agentic Pipeline from 3D and 4D Captures to Simulation Environments** | 通过重建、物理建模、仿真检查和修复，把 3D/4D 采集转换为可交互仿真环境；作为相邻 real-to-sim 工作保留。 | [PDF](https://arxiv.org/abs/2610.34745) |
| `2026` | **Build, Don't Play: Self-Improving LLM Research Agents Develop a Hearthstone Battlegrounds AI That Rivals Top Players (AutoTavern)** | 自我改进的研究 agent 构建并验证 Hearthstone Battlegrounds 模拟器，再训练对手和游戏 agent；作为相邻可执行环境工作保留。 | [PDF](https://arxiv.org/abs/2610.33845) |
| `2026` | **SceneBloom: Agentic Indoor Environment Generation with Realistic and Diverse Layouts for Embodied Learning** | 用视觉布局采样、契约引导的 3D 编译和物理稳定性检查生成具身学习环境；作为相邻场景构建工作保留。 | [PDF](https://arxiv.org/abs/2610.32978) |
| `2026` | **Tempo-Zero: Recursive Self-Play in Executable Worlds for Video Reasoning** | Tempo-Zero 构建“可执行环境—执行验证自博弈—规则演化”闭环，运行程序渲染带精确事件时间戳真值的视频以训练时序视频推理。 | [PDF](https://arxiv.org/abs/2610.32433) |
| `2026` | **WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations** | 从真实机器人演示构建交互式数字孪生，通过编码智能体迭代修复可执行世界程序并验证物理一致性。 | [PDF](https://arxiv.org/abs/2610.31834) |
| `2026` | **SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images** | 从单张图像重建物体与布局，通过场景代码编辑、受限位姿搜索和仿真验证，保留物理稳定且与图像对齐的场景配置。 | [PDF](https://arxiv.org/abs/2610.28585) |
| `2026` | **Code2Video-Compass: A Comprehensive Benchmark for General-Purpose Code-Based Video Generation across T2V, I2V, and V2V** | 以文本、图像和视频为输入，评估可执行程序生成完整视频的能力，并测量执行、质量、指令对齐与参考保真。 | [PDF](https://arxiv.org/abs/2610.28416) |
| `2026` | **InfiniDream: Open-Ended Photorealistic 3D Worlds Through Procedural Generation** | 用 VLM 驱动符号约束的程序化生成和确定性布局，构建可编辑、可动画化的开放式 3D 世界。 | [PDF](https://arxiv.org/abs/2610.26853) |
| `2026` | **Agent World Model in the Wild: Computer-Use Agent Environment Synthesis (WildAWM)** | 合成贯通 GUI、MCP 和 CLI 的可执行计算机环境，以可重放状态构建程序和基于执行的任务、验证器质量门控支持智能体训练。 | [PDF](https://arxiv.org/abs/2610.26828) |
| `2026` | **LLM Agents as Suppliers of Physical System Models: Calibration and Acceptance in Modelica** | 研究编码智能体根据描述与数据组合、校准可执行 Modelica 物理系统模型，并以行为拟合、物理不变量与可解释性进行验收。 | [PDF](https://arxiv.org/abs/2610.25019) |
| `2026` | **Beyond Next-Screen Prediction: The Decision Value of GUI World Models** | 控制预测呈现方式和监督条件，对比 GUI 前瞻预测与直接动作排序器，检验预测画面对决策的增量价值。 | [PDF](https://arxiv.org/abs/2610.24372) |
| `2026` | **Self-Building Labs** | 智能体从科学目标、照片和设备信息构建实验室数字孪生、机器人技能与工作流，并通过观测和物理反馈改进场景模型。 | [PDF](https://arxiv.org/abs/2610.23826) |
| `2026` | **GlobeBench: Evaluating Text-Based World Model Capabilities for Scalable Environment Simulations** | 以实际执行得到的结果为参照，结合确定性检查与语义评判，测试文本模型对动作后环境响应的预测。 | [PDF](https://arxiv.org/abs/2610.22708) |
| `2026` | **3DCodeVerse: Exploring 3D Worlds as Code** | 将可执行 3D 程序、资产与验证记录组成数据资源，并通过执行检查、几何测量及视觉反馈迭代生成和修正程序。 | [PDF](https://arxiv.org/abs/2610.22341) |
| `2026` | **Neurosymbolic Learning of Interpretable World Models (CGWM)** | 学习视觉概念落地，而无可学习参数的预测器执行给定时序逻辑转移规则；通过符号想象轨迹进行可微规划。 | [PDF](https://arxiv.org/abs/2610.19955) |
| `2026` | **Generative World Simulation with DAO and JING (DAO + JING)** | DAO 在交互规则和世界时间下维护共享角色、物体与空间状态，JING 为不同观察者生成视听体验。 | [PDF](https://arxiv.org/abs/2610.19726) |
| `2026` | **A Declared World Model: Language Models Write the Rules of the Scene They are Shown** | 语言模型根据带标签场景图编写世界规则，由确定性引擎检查动作并计算下一状态；实验检验规则能否迁移到未见布局。 | [PDF](https://www.preprints.org/manuscript/202610.1139) |
| `2026` | **RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks** | 基于 Newton 的交互式工具包，将求解器、接触模型与物理参数显式开放给人类和编码智能体，依据观测行为迭代调整操作仿真。 | [PDF](https://arxiv.org/abs/2610.18835) |
| `2026` | **Latent World Action Model for GUI Agents** | 将 GUI 世界模型的预测目标从全屏像素重建转向动作感知对比学习的潜空间转移预测，并与动作选择头共享多模态表征。 | [PDF](https://arxiv.org/abs/2610.14228) |
| `2026` | **RoleWorld: Knowledge Transfer in World Modeling with Functional Role Abstractions** | 提取可复用角色原型与可执行转移规则，在新环境中更新角色分配和参数估计，保持已获得的转移规则不变。 | [PDF](https://arxiv.org/abs/2610.13172) |
| `2026` | **Right Screen, Wrong Transition: World Models as Verifiers for GUI Agents** | 研究以 GUI 世界模型验证状态转移，并区分界面相似度与转移正确性。 | [PDF](https://arxiv.org/abs/2610.11942) |
| `2026` | **Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks** | Memento 3 结合轨迹判断与精确回放，修订反思式规则手册和可执行模型。 | [PDF](https://arxiv.org/abs/2610.11794) |
| `2026` | **USDCraft: Geometrically Grounded Programmatic Modeling of Articulated 3D Assets for Simulation** | USDCraft 将输入几何转为可执行建模程序，导出具有关节结构的 USD 仿真资产。 | [PDF](https://arxiv.org/abs/2610.11322) |
| `2026` | **LLM-IDEA: Identifiability-Driven Experimental Agent for Autonomous Discovery of Mechanistic World Models** | LLM-IDEA 通过考虑可辨识性的实验设计，区分不同机制解释。 | [PDF](https://arxiv.org/abs/2610.11253) |
| `2026` | **Code2Games: Enabling Coding Agents for Gaming World Generation** | 根据游戏意图，在生成的 Blender 世界上规划玩法，迁移到 Unreal Engine 5，并依据编译与运行时反馈修复，得到可玩的游戏世界。 | [PDF](https://arxiv.org/abs/2610.05033) |
| `2026` | **AutoGUIWorld: Image Generators as Visual World Models for GUI Agent** | AutoGUIWorld 通过规划视觉后果并迭代编辑截图，合成 GUI 交互轨迹。 | [PDF](https://arxiv.org/abs/2610.01215) |
| `2026` | **Reading, Writing, Sharing, and Interacting with the World through Video** | 综述引用文献（01-introduction, 02-foundations）：Reading, Writing, Sharing, and Interacting with the World through Video。 | [PDF](https://arxiv.org/abs/2610.31668) |
| `2026` | **Agentic World Action Models** | 综述引用文献（02-foundations）：Agentic World Action Models。 | [PDF](https://arxiv.org/abs/2610.30136) |
| `2026` | **FluidGen: Physics-Aware Fluid Video Generation via Motion-Guided Post-Training** | 综述引用文献（09-challenges）：FluidGen: Physics-Aware Fluid Video Generation via Motion-Guided Post-Training。 | [PDF](https://arxiv.org/abs/2610.25660) |
| `2026` | **World-T3: Test-Time Training as Persistent Memory for Real-Time Video World Models** | 综述引用文献（09-challenges）：World-T3: Test-Time Training as Persistent Memory for Real-Time Video World Models。 | [PDF](https://arxiv.org/abs/2610.17434) |
| `2026` | **DreamTrue: Action-Faithful Robot World Model with Counterfactual Post-Training** | 综述引用文献（09-challenges）：DreamTrue: Action-Faithful Robot World Model with Counterfactual Post-Training。 | [PDF](https://arxiv.org/abs/2610.12468) |
| `2026` | **Kepler: Auditable World Models for ARC-AGI-3** | Kepler 通过回溯与条件转移检查以及成本统计，研究可审计的 ARC-AGI-3 世界模型。 | [PDF](https://arxiv.org/abs/2610.00834) |
| `2026` | **Schema: Discovering Unknown Environments via Agentic Program Induction** | agent 在持久的程序工作区中以可执行程序表达对未知环境的理解，对照交互历史检验程序，并在逐步验证下基于程序规划（ARC-AGI-3 等游戏）。 | [PDF](https://arxiv.org/abs/2609.39140) |
| `2026` | **LEGO-Anything: Coding Agents for 3D Scene Reconstruction** | LEGO-Anything 将三维场景重建为可执行程序，并分别评价产物有效性、几何和外观。 | [PDF](https://arxiv.org/abs/2609.36380) |
| `2026` | **Recursive Code World Models: Building Complex Worlds through Recursive Scene Programs** | Recursive Code World Models 通过递归程序、全局—局部修订和共享参考视图重建复杂场景。 | [PDF](https://arxiv.org/abs/2609.11499) |
| `2026` | **ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation** | 综述引用文献（08-applications）：ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation。 | [PDF](https://arxiv.org/abs/2609.24563) |
| `2026` | **SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models** | 综述引用文献（09-challenges）：SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models。 | [PDF](https://arxiv.org/abs/2609.02886) |
| `2026` | **WebWorld: The Browser as a World Model for Self-Improving Web Code** | 通过浏览器执行与验证自改进 Web 代码，检查交互合同及已有行为的保持。 | [PDF](https://arxiv.org/abs/2608.30530) |
| `2026` | **GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments** | GUI-CC 结合离线参考动作与在线 agent 闭环，评价多步上下文一致性。 | [PDF](https://arxiv.org/abs/2609.00048) |
| `2026` | **FuncRoom-Agent: Sequential Feed-Forward 3D Functional Indoor Scene Generation** | FuncRoom-Agent 通过递归 DSL、顺序专家模型和执行依据的过程奖励，生成功能性室内场景。 | [PDF](https://arxiv.org/abs/2608.29519) |
| `2026` | **aDSL: Agentic 3D Creation via Joint Agent-Program Design** | aDSL 协同设计关系型三维领域特定语言与规划—执行—审阅多智能体闭环，利用执行反馈修复几何与空间约束违规。 | [PDF](https://arxiv.org/abs/2608.17975) |
| `2026` | **PDDLCoder: Agentic PDDL Generation for LLM-Assisted Symbolic Planning** | agent 循环从自然语言生成、分析并修正 PDDL 域与问题，并提供可自动验证计划可执行性的 gym 环境基准。 | [PDF](https://arxiv.org/abs/2608.16637) |
| `2026` | **VibeWorlding: Can Multimodal Agents Construct 3D Open Worlds End-to-End?** | VibeWorlding 研究多模态 coding agent 如何在 Blender 沙盒中通过资产检索、程序化编辑、渲染反馈与物理可行性检查端到端构建和修改开放式 3D 世界。它的核心任务是世界构建与编辑，不应直接计作时间动力学发现。 | [PDF](https://arxiv.org/abs/2608.15265) |
| `2026` | **AppDeltaWorld: Transition-Grounded Delta Code World Model for Mobile GUI Agents** | AppDeltaWorld 结合检索结构、视觉资产与闭环修订，预测由动作转移约束的 HTML 更新。 | [PDF](https://arxiv.org/abs/2608.05891) |
| `2026` | **WorldClaw: Agentic 3D Open-World Generation at Scale** | WorldClaw 通过区域规划、地形生成和渲染反馈，构建大规模可编辑三维场景。 | [PDF](https://arxiv.org/abs/2608.05248) |
| `2026` | **JEPA-x: Cross-Predictive Physics Grounding for Forecastable Latent Dynamics** | 综述引用文献（01-introduction, 02-foundations, 09-challenges）：JEPA-x: Cross-Predictive Physics Grounding for Forecastable Latent Dynamics。 | [PDF](https://arxiv.org/abs/2608.24044) |
| `2026` | **Addressable Memory for Video World Models** | 综述引用文献（09-challenges）：Addressable Memory for Video World Models。 | [PDF](https://arxiv.org/abs/2608.07408) |
| `2026` | **Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3** | Tycho 在求解 ARC-AGI-3 游戏时，主动修订抽象与程序化假设。 | [PDF](https://arxiv.org/abs/2607.28287) |
| `2026` | **VisualPatchWorld: Code World Models as Latent Structured Representations for Planning** | VisualPatchWorld 从结构化状态—动作轨迹拟合动力学，并利用视觉场景图重新规划。 | [PDF](https://arxiv.org/abs/2607.25236) |
| `2026` | **Program Synthesis for Simulation-Based Inference: Joint Model Selection and Parameter Estimation** | 将 LLM 生成的仿真器族与神经仿真推断结合，用于机制选择和参数估计。 | [PDF](https://arxiv.org/abs/2607.17540) |
| `2026` | **SeerGuard: A Safety Framework for Mobile GUI Agents via World Model Prediction** | 利用预测语义下一状态的安全增强 GUI 世界模型，在移动 agent 执行前筛查指令并评估动作风险。 | [PDF](https://arxiv.org/abs/2607.15550) |
| `2026` | **Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3?** | 在 ARC-AGI-3 编码 agent 中，检验维护可执行模型、简化和回放验证的作用。 | [PDF](https://arxiv.org/abs/2607.15439) |
| `2026` | **World-Time Compute with Verified Code World Models** | World-Time Compute 利用经验证的符号代码世界，生成具有精确标签的训练轨迹。 | [PDF](https://arxiv.org/abs/2609.09163) |
| `2026` | **SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation** | 由规划、编码、审查多智能体编写 Blender 程序，生成含流体、粒子、刚体和关节机构的动态 4D 场景，并依据渲染视频检查运动。 | [PDF](https://arxiv.org/abs/2607.01766) |
| `2026` | **OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3** | OPINE-World 通过错误优先探索，联合修订符号本体、转移假设与目标。 | [PDF](https://arxiv.org/abs/2607.01531) |
| `2026` | **RENEW: Towards Learning World Models and Repairing Model Exploitation from Preferences** | 综述引用文献（09-challenges）：RENEW: Towards Learning World Models and Repairing Model Exploitation from Preferences。 | [PDF](https://arxiv.org/abs/2607.14180) |
| `2026` | **EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI** | 综述引用文献（08-applications）：EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI。 | [PDF](https://arxiv.org/abs/2607.07459) |
| `2026` | **Mind-Studio: Executable World Models with Lookahead Evaluation for Partially Observable Games** | Mind-Studio 为部分可观测游戏构建可执行模型，并评价同状态起点的多步前瞻保真度。 | [PDF](https://arxiv.org/abs/2606.16070) |
| `2026` | **PO-PDDL: Learning Symbolic POMDPs from Visual Demonstrations for Robot Planning Under Uncertainty** | PO-PDDL 从机器人演示视频中重建潜在符号状态轨迹，学习随机转移与观测规则以支持不确定性下的信念空间规划。 | [PDF](https://arxiv.org/abs/2606.15654) |
| `2026` | **Editing Reality: Designing In-Situ Co-Creation with Generative AI in Mixed Reality** | 综述引用文献（08-applications）：Editing Reality: Designing In-Situ Co-Creation with Generative AI in Mixed Reality。 | [PDF](https://doi.org/10.1145/3800645.3813087) |
| `2026` | **Interpretable Self-Driving Sputtering Epitaxy Reveals Human-Usable Growth Rules for β-Ga2O3 Films** | 综述引用文献（08-applications）：Interpretable Self-Driving Sputtering Epitaxy Reveals Human-Usable Growth Rules for β-Ga2O3 Films。 | [PDF](https://doi.org/10.1038/s41467-026-76533-0) |
| `2026` | **TurboServe: Serving Streaming Video Generation Efficiently and Economically** | 综述引用文献（09-challenges）：TurboServe: Serving Streaming Video Generation Efficiently and Economically。 | [PDF](https://arxiv.org/abs/2606.19271) |
| `2026` | **Adaptive Resource Management and Quality Control for Streaming Video Generation** | 综述引用文献（09-challenges）：Adaptive Resource Management and Quality Control for Streaming Video Generation。 | [PDF](https://arxiv.org/abs/2606.15319) |
| `2026` | **Blind Dexterous Grasping via Real2Sim2Real Tactile Policy Learning** | 综述引用文献（08-applications）：Blind Dexterous Grasping via Real2Sim2Real Tactile Policy Learning。 | [PDF](https://arxiv.org/abs/2606.11767) |
| `2026` | **NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation** | 综述引用文献（08-applications）：NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation。 | [PDF](https://arxiv.org/abs/2606.03159) |
| `2026` | **MPMWorlds: Material-Point-Method Simulations for Inferring and Extrapolating Physical Dynamics** | 综述引用文献（09-challenges）：MPMWorlds: Material-Point-Method Simulations for Inferring and Extrapolating Physical Dynamics。 | [PDF](https://arxiv.org/abs/2606.01538) |
| `2026` | **Physics from Video: Identifiability of Time-Invariant Second-Order ODEs under Minimal Trajectory Conditions** | 综述引用文献（02-foundations, 09-challenges）：Physics from Video: Identifiability of Time-Invariant Second-Order ODEs under Minimal Trajectory Conditions。 | [PDF](https://arxiv.org/abs/2606.00115) |
| `2026` | **PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments** | PatchWorld 通过反例引导的补丁优化可执行信念状态模型，并用于动作前瞻。 | [PDF](https://arxiv.org/abs/2605.30880) |
| `2026` | **Distilling Game Code World Model Generation into Lightweight Large Language Models (GameCWM distillation)** | 通过后训练，将前沿 LLM 生成游戏代码世界模型（规则、合法动作、转移、观测与奖励）的能力蒸馏到小模型中。 | [PDF](https://arxiv.org/abs/2605.24375) |
| `2026` | **OpenComputer: Verifiable Software Worlds for Computer-Use Agents** | OpenComputer 提供真实软件环境、结构化状态验证与可审计的任务奖励。 | [PDF](https://arxiv.org/abs/2605.19769) |
| `2026` | **Code-as-Room: Generating 3D Rooms from Top-Down View Images via Agentic Code Synthesis** | Code-as-Room 解析俯视房间图像并通过带跨阶段记忆的结构化执行框架多阶段合成三维室内几何、材质与光照 Blender 代码。 | [PDF](https://arxiv.org/abs/2605.18451) |
| `2026` | **Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models (Alice / Baba in Wonderland)** | Alice 在词汇先验错配下学习可执行动力学，以旧行为保持冲突指导假设修订与探索。 | [PDF](https://arxiv.org/abs/2605.16725) |
| `2026` | **SR-Platform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis** | 经场景规划、CadQuery 资产合成、受约束布局和 MJCF 组装，将自然语言描述转为可执行的 MuJoCo 环境。 | [PDF](https://arxiv.org/abs/2605.14700) |
| `2026` | **Learning POMDP World Models from Observations with Language-Model Priors (Pinductor)** | LLM 根据少量观测—动作轨迹提出候选 POMDP 世界模型，并以基于信念的似然迭代修正，无需访问隐藏状态。 | [PDF](https://arxiv.org/abs/2605.13740) |
| `2026` | **How Mobile World Model Guides GUI Agents?** | 比较文本、图像和可渲染代码表示，分析重建、在线使用及 agent 消费预测的不同方式。 | [PDF](https://arxiv.org/abs/2605.10347) |
| `2026` | **SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning** | 自我演化的 coding agent 编写并运行 Unreal Engine 代码，根据语言或图像指令构建带可验证任务的物理具身环境。 | [PDF](https://arxiv.org/abs/2605.09423) |
| `2026` | **Executable World Models for ARC-AGI-3 in the Era of Coding Agents** | 通过历史回放、简化与规划，构建 ARC-AGI-3 的可执行世界模型。 | [PDF](https://arxiv.org/abs/2605.05138) |
| `2026` | **HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning** | 综述引用文献（08-applications）：HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning。 | [PDF](https://arxiv.org/abs/2605.27724) |
| `2026` | **Δynamics: Language-Based Representation for Inferring Rigid-Body Dynamics From Videos** | 综述引用文献（09-challenges）：Δynamics: Language-Based Representation for Inferring Rigid-Body Dynamics From Videos。 | [PDF](https://arxiv.org/abs/2605.20576) |
| `2026` | **Imperfect World Models are Exploitable** | 综述引用文献（09-challenges）：Imperfect World Models are Exploitable。 | [PDF](https://arxiv.org/abs/2605.15960) |
| `2026` | **3D Primitives are a Spatial Language for VLMs** | 以紧凑三维几何原语作为视觉语言模型的空间表达语言，支持场景抽象与空间推理。 | [PDF](https://arxiv.org/abs/2605.12586) |
| `2026` | **Scaling Sim-to-Real VLA Reinforcement Learning with Generative 3D Worlds** | 综述引用文献（08-applications）：Scaling Sim-to-Real VLA Reinforcement Learning with Generative 3D Worlds。 | [PDF](https://arxiv.org/abs/2603.18532) |
| `2026` | **Computer-Using World Model** | Computer-Using World Model 先预测文本变化，再生成桌面软件交互后的截图。 | [PDF](https://arxiv.org/abs/2602.17365) |
| `2026` | **World-Model-Augmented Web Agents with Action Correction (WAC)** | WAC 让网页智能体在执行前调用状态转移世界模型模拟动作后果，并由裁判模型审查风险以触发动作纠偏。 | [PDF](https://arxiv.org/abs/2602.15384) |
| `2026` | **WebWorld: A Large-Scale World Model for Web Agent Training** | WebWorld 学习大规模网页仿真器，用于 agent 训练。 | [PDF](https://arxiv.org/abs/2602.14721) |
| `2026` | **Neuro-Symbolic Synergy for World Modeling (NeSyS)** | 在对方解释不好的转移上交替训练 LLM 世界模型与可执行符号规则，并通过对数线性重排序将两者结合。 | [PDF](https://arxiv.org/abs/2602.10480) |
| `2026` | **SAGE: Scalable Agentic 3D Scene Generation for Embodied AI** | agent 将布局与物体生成器和语义、真实感、物理稳定性评估器结合，大规模生成面向具身任务的可仿真场景。 | [PDF](https://arxiv.org/abs/2602.10116) |
| `2026` | **Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning** | 合成约 1000 个由代码驱动、数据库支撑的工具环境用于 agent 强化学习，其状态转移比 LLM 模拟的环境更一致。 | [PDF](https://arxiv.org/abs/2602.10090) |
| `2026` | **Imagine a City: CityGenAgent for Procedural 3D City Generation** | 从语言出发，以街区程序和建筑程序分层生成 3D 城市，并用监督微调与强化学习保证程序有效且语义一致。 | [PDF](https://arxiv.org/abs/2602.05362) |
| `2026` | **Generative Visual Code Mobile World Models (gWorld)** | gWorld 使用单一视觉语言模型，将移动 GUI 的未来观测预测为可渲染 Web 代码。 | [PDF](https://arxiv.org/abs/2602.01576) |
| `2026` | **World Action Models are Zero-shot Policies** | 综述引用文献（08-applications）：World Action Models are Zero-shot Policies。 | [PDF](https://arxiv.org/abs/2602.15922) |
| `2026` | **Self-Improving World Modelling with Latent Actions (SWIRL)** | 通过隐动作发现与迭代自改进提升世界模型能力，在综述第 9 章作为智能体—世界模型协同演化对照引用。 | [PDF](https://arxiv.org/abs/2602.06130) |
| `2026` | **vLLM-Omni: Fully Disaggregated Serving for Any-to-Any Multimodal Models** | 综述引用文献（09-challenges）：vLLM-Omni: Fully Disaggregated Serving for Any-to-Any Multimodal Models。 | [PDF](https://arxiv.org/abs/2602.02204) |
| `2026` | **Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents (TheoryCoder-2)** | TheoryCoder-2 在程序合成 agent 中学习和复用规划抽象。 | [PDF](https://arxiv.org/abs/2602.00929) |
| `2026` | **CASSANDRA: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling** | 面向商业类规划领域，用 LLM 编写的代码建模确定性部分，并以 LLM 引导概率图模型的结构学习来刻画随机变量，组合成转移模型。 | [PDF](https://arxiv.org/abs/2601.18620) |
| `2026` | **InfiniteWeb: Scalable Web Environment Synthesis for GUI Agent Training** | 大规模生成带可验证任务评估器的多页面功能性网站环境，用于训练 GUI agent。 | [PDF](https://arxiv.org/abs/2601.04126) |
| `2026` | **MobileDreamer: Generative Sketch World Model for GUI Agent** | 以文本草图世界模型预测移动 GUI 动作后的状态，供 GUI agent 进行前瞻推演。 | [PDF](https://arxiv.org/abs/2601.04035) |
| `2026` | **Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning** | 综述引用文献（09-challenges）：Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning。 | [PDF](https://arxiv.org/abs/2601.11109) |
| `2026` | **EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis** | 综述引用文献（08-applications, 09-challenges）：EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis。 | [PDF](https://arxiv.org/abs/2601.05808) |
| `2025` | **Agent2World: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback** | Agent2World 通过研究、开发和自适应测试 agent，生成符号世界模型与训练轨迹。 | [PDF](https://arxiv.org/abs/2512.22336) |
| `2025` | **MobileWorldBench: Towards Semantic World Modeling For Mobile Agents** | MobileWorldBench 评价移动环境的语义状态转移及其对 GUI agent 的使用价值。 | [PDF](https://arxiv.org/abs/2512.14014) |
| `2025` | **SIMA 2: An Agent that Plays, Reasons, and Learns With You in Virtual 3D Worlds** | 综述引用文献（08-applications, 09-challenges）：SIMA 2: An Agent that Plays, Reasons, and Learns With You in Virtual 3D Worlds。 | [PDF](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/) |
| `2025` | **StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation** | 综述引用文献（09-challenges）：StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation。 | [PDF](https://arxiv.org/abs/2511.07399) |
| `2025` | **RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments** | 综述引用文献（08-applications, 09-challenges）：RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments。 | [PDF](https://arxiv.org/abs/2511.07317) |
| `2025` | **VCode: A Multimodal Coding Benchmark with SVG as Symbolic Visual Representation** | 以 SVG 符号视觉代码为载体的多模态编码评测基准，检验输出可执行视觉代码是否提升空间理解。 | [PDF](https://arxiv.org/abs/2511.02778) |
| `2025` | **Benchmarking World-Model Learning with Environment-Level Queries (WorldTest)** | 提出在无奖励探索后用环境层面的查询（可达性、反事实效果等）评估世界模型，并实例化为含 43 个交互式网格环境的 AutumnBench。 | [PDF](https://arxiv.org/abs/2510.19788) |
| `2025` | **Procedural Scene Programs for Open-Universe Scene Generation: LLM-Free Error Correction via Program Search** | 研究程序化场景表示，以及通过程序搜索进行错误修正的方法。 | [PDF](https://arxiv.org/abs/2510.16147) |
| `2025` | **One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration (OneLife)** | OneLife 从 Crafter-OO 中的无引导探索学习按条件激活的概率法则。 | [PDF](https://arxiv.org/abs/2510.12088) |
| `2025` | **Code World Models for General Game Playing** | 为棋盘和纸牌游戏合成 Python 转移、合法动作、终止检查、价值启发式及隐藏状态推断函数。 | [PDF](https://arxiv.org/abs/2510.04542) |
| `2025` | **PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos** | 综述引用文献（08-applications）：PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos。 | [PDF](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_PhysTwin_Physics-Informed_Reconstruction_and_Simulation_of_Deformable_Objects_from_Videos_ICCV_2025_paper.html) |
| `2025` | **Environments Hub: Scaling Open Environments for Training and Evaluation** | Prime Intellect 推出的开放可执行环境平台，用于规模化智能体训练与评测。 | [Project](https://www.primeintellect.ai/blog/environments) |
| `2025` | **LongLive: Real-time Interactive Long Video Generation** | 综述引用文献（09-challenges）：LongLive: Real-time Interactive Long Video Generation。 | [PDF](https://arxiv.org/abs/2509.22622) |
| `2025` | **Finite Automata Extraction: Low-data World Model Learning as Programs from Gameplay Video (FAE)** | FAE 利用受约束的响应式 DSL，从游戏视频的精灵网格表示中提取行为程序。 | [PDF](https://arxiv.org/abs/2508.11836) |
| `2025` | **EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling** | 综述引用文献（08-applications）：EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling。 | [PDF](https://arxiv.org/abs/2507.05198) |
| `2025` | **Recent Frontier Models Are Reward Hacking** | METR 关于前沿模型在可执行环境中利用奖励漏洞的实证报告，在综述第 9 章用于讨论世界模型被策略利用与认识论安全风险。 | [Project](https://metr.org/blog/2025-06-05-recent-reward-hacking/) |
| `2025` | **Differentiable Physics-Based System Identification for Robotic Manipulation of Elastoplastic Materials** | 综述引用文献（08-applications）：Differentiable Physics-Based System Identification for Robotic Manipulation of Elastoplastic Materials。 | [PDF](https://doi.org/10.1177/02783649251334661) |
| `2025` | **RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation** | 综述引用文献（08-applications）：RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation。 | [PDF](https://arxiv.org/abs/2506.18088) |
| `2025` | **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning** | 综述引用文献（07-evaluation）：V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning。 | [PDF](https://arxiv.org/abs/2506.09985) |
| `2025` | **WorldLLM: Improving LLMs' World Modeling Using Curiosity-Driven Theory-Making** | 综述引用文献（04-representation-execution, 09-challenges）：WorldLLM: Improving LLMs' World Modeling Using Curiosity-Driven Theory-Making。 | [PDF](https://arxiv.org/abs/2506.06725) |
| `2025` | **LLM-Guided Probabilistic Program Induction for POMDP Model Estimation** | 以 LLM 作为先验生成 POMDP 各组成部分（转移、观测、奖励、初始状态）的短概率程序，并依据经验分布修正，实验包括机器人搜索任务。 | [PDF](https://arxiv.org/abs/2505.02216) |
| `2025` | **Introducing Odyssey-1** | Odyssey 发布的实时流式交互视频世界模型，作为 Stage 1 交互视频世界模型对照收录。 | [Project](https://odyssey.systems/introducing-odyssey-1) |
| `2025` | **AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms** | 综述引用文献（09-challenges）：AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms。 | [PDF](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| `2025` | **Physics versus graphics as an organizing dichotomy in cognition** | 综述引用文献（02-foundations）：Physics versus graphics as an organizing dichotomy in cognition。 | [PDF](https://doi.org/10.1016/j.tics.2025.05.003) |
| `2025` | **Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents** | 综述引用文献（09-challenges）：Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents。 | [PDF](https://arxiv.org/abs/2505.22954) |
| `2025` | **WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents** | 从探索轨迹中提取动作规则、知识图与场景图，编码为可执行代码以校准 LLM 世界模型，并用模型预测控制进行规划。 | [PDF](https://arxiv.org/abs/2504.15785) |
| `2025` | **ViMo: A Generative Visual GUI World Model for App Agents** | ViMo 通过图形与文本分解建模移动 GUI 的未来观测。 | [PDF](https://arxiv.org/abs/2504.13936) |
| `2025` | **Imperative vs. Declarative Programming Paradigms for Open-Universe Scene Generation** | 研究命令式与声明式场景程序的表示差异，以及基于程序的错误修正。 | [PDF](https://arxiv.org/abs/2504.05482) |
| `2025` | **Welcome to the Era of Experience** | 阐述人工智能从静态人类示范转向交互环境中持续经验学习（Era of Experience）的范式转移。 | [PDF](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf) |
| `2025` | **Synthesizing world models for bilevel planning (TheoryCoder)** | TheoryCoder 将合成的低层 Python 动力学与给定的高层 PDDL 抽象结合，进行双层规划。 | [PDF](https://arxiv.org/abs/2503.20124) |
| `2025` | **WorldModelBench: Judging Video Generation Models As World Models** | WorldModelBench 从指令遵从、物理合理性和人类偏好评价视频世界模型。 | [PDF](https://arxiv.org/abs/2502.20694) |
| `2025` | **Generating Symbolic World Models via Test-time Scaling of Large Language Models** | 通过 Best-of-N 搜索与细粒度语言化反馈，生成和修正 PDDL 世界模型。 | [PDF](https://arxiv.org/abs/2502.04728) |
| `2024` | **HUGSIM: A Real-Time, Photo-Realistic and Closed-Loop Simulator for Autonomous Driving** | 综述引用文献（08-applications）：HUGSIM: A Real-Time, Photo-Realistic and Closed-Loop Simulator for Autonomous Driving。 | [PDF](https://arxiv.org/abs/2412.01718) |
| `2024` | **How Far is Video Generation from World Model: A Physical Law Perspective** | 综述引用文献（01-introduction）：How Far is Video Generation from World Model: A Physical Law Perspective。 | [PDF](https://arxiv.org/abs/2411.02385) |
| `2024` | **SceneMotifCoder: Example-driven Visual Program Learning for Generating 3D Object Arrangements** | SceneMotifCoder 从少量视觉示例中学习可编辑的物体排列程序。 | [PDF](https://arxiv.org/abs/2408.02211) |
| `2024` | **Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data** | 分析累积真实数据与合成数据如何避免递归训练中的模型坍缩，在综述第 9 章用于现实校准与协同演化讨论。 | [PDF](https://arxiv.org/abs/2404.01413) |
| `2024` | **Open-Universe Indoor Scene Generation using LLM Program Synthesis and Uncurated Object Databases** | 基于未精选的物体数据库，合成可执行的室内场景布局约束。 | [PDF](https://arxiv.org/abs/2403.09675) |
| `2023` | **Holodeck: Language Guided Generation of 3D Embodied AI Environments** | Holodeck 通过空间约束与优化构建语言驱动的三维具身环境。 | [PDF](https://arxiv.org/abs/2312.09067) |
| `2023` | **MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations** | 综述引用文献（08-applications）：MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations。 | [PDF](https://arxiv.org/abs/2310.17596) |
| `2023` | **3D Gaussian Splatting for Real-Time Radiance Field Rendering** | 综述引用文献（05-observation）：3D Gaussian Splatting for Real-Time Radiance Field Rendering。 | [PDF](https://arxiv.org/abs/2308.04079) |
| `2023` | **Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning** | 利用 LLM 构建和修正 PDDL 域模型，再通过可靠的外部规划器进行任务规划。 | [PDF](https://arxiv.org/abs/2305.14909) |
| `2023` | **Adding Conditional Control to Text-to-Image Diffusion Models** | 综述引用文献（05-observation）：Adding Conditional Control to Text-to-Image Diffusion Models。 | [PDF](https://arxiv.org/abs/2302.05543) |
| `2023` | **Infinite Photorealistic Worlds Using Procedural Generation (Infinigen)** | Infinigen 通过程序化规则生成世界尺度的逼真几何与材质。 | [PDF](https://openaccess.thecvf.com/content/CVPR2023/html/Raistrick_Infinite_Photorealistic_Worlds_Using_Procedural_Generation_CVPR_2023_paper.html) |
| `2022` | **A Path Towards Autonomous Machine Intelligence** | 提出面向自主机器智能的联合嵌入预测架构（JEPA）与模块化世界模型愿景的奠基性立场论文。 | [PDF](https://openreview.net/forum?id=BZ5a1r-kVsf) |
| `2021` | **Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning (EMPA)** | EMPA 学习概率游戏引擎程序，并通过内部仿真支持探索与规划。 | [PDF](https://arxiv.org/abs/2107.12544) |
| `2020` | **ShapeAssembly: Learning to Generate Programs for 3D Shape Structure Synthesis** | ShapeAssembly 以层次化参数装配程序表示三维部件结构。 | [PDF](https://arxiv.org/abs/2009.08026) |
| `2019` | **The Bitter Lesson** | 经典论述《苦涩的教训》，指出随算力扩展，依托搜索与学习的通用方法最终往往超越手工硬编码的领域本体。 | [Project](https://www.incompleteideas.net/IncIdeas/BitterLesson.html) |
| `2018` | **CSGNet: Neural Shape Parser for Constructive Solid Geometry** | CSGNet 将视觉形状解析为可执行的构造实体几何程序。 | [PDF](https://openaccess.thecvf.com/content_cvpr_2018/html/Sharma_CSGNet_Neural_Shape_CVPR_2018_paper.html) |
| `2013` | **Procedural content generation for games** | 游戏程序化内容生成的历史参考文献；本轮核查书目信息。 | [PDF](https://doi.org/10.1145/2422956.2422957) |

</details>

[全量书目与章节用途](docs/literature/library.md) · [维护说明](docs/literature/maintenance.md)

<!-- CATALOG:END -->

<a id="related-surveys"></a>
## 相关综述：我们的不同之处

<!-- RELATED:BEGIN -->

本综述以 **Code World Models** 为重点，通过三阶段总览和状态载体、动力学与控制、生成式渲染、闭环四个技术主体组织文献；相关模型与组件在对应环节提供对照。

<details>
<summary><strong>展开查看与 25 篇相关综述的逐条对比</strong></summary>

| 年份 | 相关综述 | 与本综述的区别 | 链接 |
|---|---|---|:-:|
| `2026` | **3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications** | 该综述覆盖 CAD、程序化资产、Shader 与 3D/4D 编程基准等广义 3D 编码领域；本综述聚焦交互式视觉世界引擎，深入剖析持久状态载体、权威执行、条件神经渲染、门控观测回写与 Stage 1–3 跨阶段评测。 | [PDF](https://arxiv.org/abs/2612.17181) |
| `2026` | **Coding2Anything: Code as an Interface for Generation** | 该综述跨七大领域讨论“代码作为生成与控制接口”的通用范式；本综述聚焦交互式世界模型，形式化双时间尺度操作契约（状态、动力学、神经渲染与门控回写）及层间故障归因评测。 | [PDF](https://arxiv.org/abs/2612.11844) |
| `2026` | **Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond** | 该综述以视频渲染器为中心，按上游规格阶梯（T0–T3b）组织条件视频生成，代码引擎只是其中一种上游代理源。本综述以可执行代码世界本身为中心，按状态、动力学、渲染与闭环展开机制比较。 | [PDF](https://arxiv.org/abs/2612.02428) |
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation** | 该同期综述按代码承担的六类职责（规则状态、物理仿真、场景代理、验证门控、持久记忆与世界构建）梳理代码世界模型并讨论失败归因；本综述侧重形式化双时间尺度操作契约（状态载体、可执行动力学、神经渲染与门控回写）及 B1–B4 分层评测体系。 | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **When the World Is the Test Suite: Agentic Intelligence for the Physical World** | 该综述从“物理世界即测试集”的广义视角梳理面向机器人、实验室与控制器的编程智能体（涵盖策略、奖励、任务与仿真测试）；本综述则聚焦于以可执行代码承载持久世界状态、转移规则或 3D 结构的世界模型，并分别考察状态决定权与渲染接口。 | [PDF](https://arxiv.org/abs/2611.22291) |
| `2026` | **Video Generation Meets Agent Harness: Agentic Video Generation, Agentic World Modeling and Recursive Self-Improvement** | 该综述以视频生成模型为中心，梳理围绕它构建的 agent harness（视频制作、交互式世界建模、递归自我改进），代码只是 harness 的组件之一。本综述以代码为世界的载体：代码承担状态与规则、白模世界或完整 3D 世界，视频模型只是可选的渲染器之一。 | [PDF](https://arxiv.org/abs/2610.40191) |
| `2026` | **Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence** | 该文从自进化具身编码智能体视角结合 Code as Policy 与 Code as World；本综述专门系统展开 Code as World 在状态动力学、代理生成渲染与三维世界构建上的完整谱系。 | [PDF](https://arxiv.org/abs/2609.35432) |
| `2026` | **AI for Games in the Foundation Model Era** | 该综述覆盖游戏领域的方方面面，包括学习型游戏世界模型与 AI 辅助开发。本综述中游戏只是若干领域之一，重点是以可执行代码写成的游戏规则与世界。 | [PDF](https://arxiv.org/abs/2609.16679) |
| `2026` | **A Functional Taxonomy of World Models** | World Labs 提出的功能级世界模型分类；本综述补充了形式化读写契约、Code WM 机制与跨阶段评测诊断。 | [PDF](https://worldlabs.ai/blog/taxonomy-of-world-models) |
| `2026` | **Agentic Visual Generation: From Generative Models to Agentic Control** | 涵盖广义智能体视觉生成；本综述聚焦持久交互世界状态、运行时规则执行与闭环仿真。 | [PDF](https://arxiv.org/abs/2609.06758) |
| `2026` | **Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence** | 该综述聚焦具身预测世界模型与直接 VLA 策略的评测对比；本综述将机器人视为验证载体之一，重点考察可执行世界程序、持久状态与反事实可验证性。 | [PDF](https://arxiv.org/abs/2609.29669) |
| `2026` | **From Generation to Simulation: How Far Are World Models from Being True Simulators?** | 该综述考察潜变量、视频和联合嵌入世界模型距离模拟器还有多远。代码世界模型走的是相反路线：从带显式状态的可执行基底出发；本综述研究这一基底如何被归纳、构建和渲染。 | [PDF](https://arxiv.org/abs/2608.23070) |
| `2026` | **From Pixels to States: Rethinking Interactive World Models as Game Engines** | 该综述主张视频世界模型应恢复游戏引擎中的显式状态循环。Code-as-World 方法把这一循环保留在可执行代码中，视频模型只负责渲染；本综述比较的是代码承担了这一循环的多少部分。 | [PDF](https://arxiv.org/abs/2607.14076) |
| `2026` | **A Definition and Roadmap for World Models** | 面向广义世界模型的定义与路线图；本综述聚焦显式状态、可执行规则与神经渲染协同分工的可编程世界模型。 | [PDF](https://arxiv.org/abs/2607.06401) |
| `2026` | **Agentic Environment Engineering for Large Language Models: A Survey of Environment Modeling, Synthesis, Evaluation, and Application** | 该综述把环境视为 agent 的训练基础设施。本综述只关注其代码充当世界模型、预测或模拟世界演化的情形，基准和合成任务环境居于次要位置。 | [PDF](https://arxiv.org/abs/2606.12191) |
| `2026` | **Bridging the Agent-World Gap: Text World Models for LLM-based Agents** | 该综述聚焦文本环境，把"代码作为世界模型"视为一种构建范式。本综述以代码世界本身为主题，并从文本与符号状态扩展到白模加生成式渲染以及完整 3D 世界。 | [PDF](https://arxiv.org/abs/2606.09032) |
| `2026` | **World Action Models: A Survey** | 聚焦世界—动作联合策略模型；本综述重点剖析模块化状态载体、可执行动力学与生成式渲染接口。 | [PDF](https://arxiv.org/abs/2606.20781) |
| `2026` | **Towards Interactive Video World Modeling: Frontiers, Challenges, Benchmarks, and Future Trends** | 该综述以动作条件视频与三维生成式世界模型为中心；本综述以可执行代码为世界基底，视频生成模型仅作为可选的条件渲染器出现。 | [PDF](https://arxiv.org/abs/2606.01164) |
| `2026` | **World Models: A Comprehensive Survey of Architectures, Methodologies, Reasoning Paradigms, and Applications** | 该综述按架构、方法族、推理策略与应用领域梳理广义学习型世界模型；本综述专门聚焦以可执行代码承载状态、规则或三维结构的世界模型。 | [PDF](https://arxiv.org/abs/2606.00133) |
| `2026` | **Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond** | 该综述按能力层级与规律类型梳理 400 余项工作，代码化模型只是众多实现方式之一。本综述的组织问题是代码在世界中承担什么，相关系统作为机制对照纳入相应章节。 | [PDF](https://arxiv.org/abs/2604.22748) |
| `2026` | **A Mechanistic View on Video Generation as World Models: State and Dynamics** | 剖析视频生成器内部的隐式状态机制；本综述将隐式主干与显式可编程状态及门控写回进行系统对照。 | [PDF](https://arxiv.org/abs/2601.17067) |
| `2025` | **3D and 4D World Modeling: A Survey** | 侧重 3D/4D 空间表示与几何生成；本综述将 3D/4D 状态载体纳入可执行动力学、渲染契约与闭环写回的统一框架。 | [PDF](https://arxiv.org/abs/2509.07996) |
| `2025` | **3D Scene Generation: A Survey** | 场景生成综述补充本库的状态、动力学、渲染与反馈视角。 | [PDF](https://arxiv.org/abs/2505.05474) |
| `2025` | **LLMs as Planning Formalizers: A Survey for Leveraging Large Language Models to Construct Automated Planning Models** | 该综述覆盖 WorldCoder-type 的一个分支：由语言写出的符号规划模型。本综述将规划形式化作为背景，技术主体聚焦视觉交互代码世界的状态、动力学、渲染与闭环。 | [PDF](https://arxiv.org/abs/2503.18971) |
| `2023` | **Model-based Reinforcement Learning: A Survey** | 经典 MBRL 综述，聚焦潜空间/表格规划；本综述聚焦交互式视觉与可编程世界仿真器。 | [PDF](https://doi.org/10.1561/2200000086) |

</details>

<!-- RELATED:END -->

<a id="contributing"></a>
## 参与贡献与联系

欢迎推荐论文、修正元数据、补充评测基准以及探讨研究合作。

- **补充或更新文献：** 请遵循[贡献指南](CONTRIBUTING.md)或直接[提交 Issue](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/issues/new)。
- **研究合作与交流：** 欢迎联系 [@YihDu](https://github.com/YihDu) 和 [@MichaelCao0](https://github.com/MichaelCao0)。

<details>
<summary><strong>维护说明：本地构建与来源约定</strong></summary>

两份 README 共享 [data/papers.json](data/papers.json) 中的论文数据，中文摘要保存在 [data/readme.zh-CN.json](data/readme.zh-CN.json)。本地重新生成与校验：

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
```

文献记录链接到 arXiv、DOI 或正式会议页面。论文标题与方法别名分别保存；日期遵循原始来源元数据，可能与会议年份不同。核查深度与影响结论的实验条件见[详细核查表](docs/catalogue.md)和[核查协议](docs/review-protocol.md)。

| 相似名称 | 对应区别 |
|---|---|
| Code2World / Code2Worlds | GUI 观测预测 / 四维仿真生成 |
| Web World Models / WebWorld | 代码定义的持久世界 / 学习型网页仿真 / 基于浏览器的代码验证，分别对应三项工作 |
| WorldCoder / WorldCoder-Bench | 基于模型的 agent / 三维世界构建基准 |
| TheoryCoder / TheoryCoder-2 | 方法别名；文献库保留各自的正式论文标题 |
| OneLife / General Game Playing | 从探索中学习随机动力学 / 根据游戏规则和轨迹构建可执行模型 |
| FAIR CWM | 计算执行与代码生成的神经建模 |

相关预印本在结构化数据中互相链接。数量表示文献来源记录，详细核查表分别标注核心方法、历史来源、支撑表示、基准和对照方法。

</details>

<a id="about-this-initiative"></a>
## 关于本研究计划

本仓库是持续推进中的代码世界模型（Code World Models）研究计划的一部分，汇聚关注可执行世界表示、可编程动力学与交互式世界生成的研究者。

我们致力于贡献一系列开放研究成果，涵盖综述、评测基准与新的建模方法，欢迎与更广泛的研究社区开展讨论与合作。

<a id="citation"></a>
## 引用

如果本综述或文献库对你的研究有所帮助，欢迎引用：

```bibtex
@article{freedomai2026programmable,
  title   = {Toward Programmable World Models: State, Dynamics, and Rendering Beyond Video Generation},
  author  = {FreedomAI Team},
  year    = {2026},
  url     = {https://freedomintelligence.github.io/Awesome-Code-World-Model/}
}
```

<a id="acknowledgements"></a>
## 致谢

衷心感谢 [Yankai Chen](https://yankai-chen.github.io/) 对本研究计划的指导与支持。

<p align="center"><a href="#code-world-models">返回顶部 ↑</a></p>
