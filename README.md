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
  <strong>Toward Programmable World Models</strong> · <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">Project Page ↗</a> · <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/">Interactive Atlas ↗</a> · <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
</p>

<!-- BADGES:BEGIN -->

[![Project Page](https://img.shields.io/badge/Project%20Page-Live-18181b?style=flat-square&labelColor=000000)](https://freedomintelligence.github.io/Awesome-Code-World-Model/) [![Interactive Atlas](https://img.shields.io/badge/Interactive%20Atlas-522%20Sources-18181b?style=flat-square&labelColor=000000)](https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/) [![Survey PDF coming soon](https://img.shields.io/badge/Survey%20PDF-Coming%20Soon-27272a?style=flat-square&labelColor=000000)](#research-series) [![GitHub stars](https://img.shields.io/github/stars/FreedomIntelligence/Awesome-Code-World-Model?style=flat-square&logo=github&labelColor=000000&color=27272a)](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/stargazers) [![PRs welcome](https://img.shields.io/badge/PRs-Welcome-27272a?style=flat-square&labelColor=000000)](CONTRIBUTING.md)

<!-- BADGES:END -->

</div>

<a id="motivation"></a>
<a id="research-series"></a>
<a id="upcoming-releases"></a>
## Our Series of Work

Coherent video frames alone do not guarantee that off-screen changes persist or constrain future actions. **Programmable world models** externalize selected state variables and transition rules into executable programs, physics solvers, or native 3D/4D spatial substrates while retaining neural generators for visual synthesis. Through a two-timescale operational contract, we organize the field across **Stage 1** implicit neural/video models, **Stage 2** **Code World Models** (our primary focus), and the forward-looking **Stage 3** horizon of learnable, reality-calibrated programmable worlds.

> [!NOTE]
> **Our Mission** — Despite rapid progress, code world modeling remains fragmented, with ad-hoc interfaces across coding agents, executable state engines, and renderers that rarely adapt cleanly across settings. Through this series of open works, we aim to establish a coherent research foundation with **unified, adaptive interfaces and principled standards** for the field.

| Work | Focus | Status |
|---|---|---|
| **01&nbsp;·&nbsp;Survey** | Three-stage evolution; state, dynamics, rendering, and closed-loop mechanisms; evaluation and shared literature. | [Interactive&nbsp;Hub&nbsp;↗](https://freedomintelligence.github.io/Awesome-Code-World-Model/survey/)<br>Survey&nbsp;PDF&nbsp;*(coming&nbsp;soon)* |
| **02&nbsp;·&nbsp;Benchmarks** | Standardized evaluation for executable dynamics, state fidelity, and renderable world simulation. | `In Progress` |
| **03&nbsp;·&nbsp;Open&nbsp;Models** | Open modeling methods, post-training recipes, and executable world model checkpoints. | `In Progress` |

> **Collaborate & Contribute:** We welcome paper recommendations, PRs, and research collaborations. Contact [@YihDu](https://github.com/YihDu) and [@MichaelCao0](https://github.com/MichaelCao0), or open an issue on [GitHub](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/issues).

<a id="contents"></a>
<a id="taxonomy"></a>
## Taxonomy & Navigation

<p align="center">
  <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">
    <img src="assets/taxonomy-overview.png" alt="Survey Taxonomy of Programmable and Code World Models across State Substrates (§3), Dynamics &amp; Control (§4), Generative Rendering (§5), Closing the Loop (§6), and Downstream Applications (§8)" width="96%">
  </a>
  <br>
  <em>Representative systems and components grouped by their primary interface (§3–§6) and downstream deployment (§8) in the survey. Explore all 10 paper figures and the interactive atlas on the <a href="https://freedomintelligence.github.io/Awesome-Code-World-Model/">Project Page ↗</a>.</em>
</p>

<!-- NAVIGATION:BEGIN -->

[Full library](docs/literature/library.md) · [Mechanism matrix](docs/literature/code-wm-matrix.md) · [Repository review](docs/literature/repo-check.md) · [Manuscript alignment](docs/literature/tex-alignment.md) · [LLM summary (`llms.txt`)](llms.txt) · [Full LLM dossier](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt)

| Repository Part | Focus | Core Question | Sources |
|---|---|---|---:|
| **[Sec 2 · Foundations and Paradigm Evolution](#papers-sec-02)** | Three-stage overview | How do end-to-end video models, Code WMs, and emerging decoupled components relate? | **51** |
| **[Sec 3 · World State Substrates](#papers-sec-03)** | State substrates | What persists beyond the current frame, and at what granularity? | **75** |
| **[Sec 4 · World Dynamics and Control](#papers-sec-04)** | Execution & authority | Who computes action consequences, and which state is authoritative? | **89** |
| **[Sec 5 · Generative Neural Rendering](#papers-sec-05)** | Conditioning & appearance | How does world state constrain appearance over time? | **97** |
| **[Sec 6 · Closing the Loop](#papers-sec-06)** | Feedback, editing & steering | What can observations and live edits change in a running world? | **68** |
| **[Sec 7 · Evaluation and Benchmarks](#papers-sec-07)** | B1–B4 evaluation | Which layer does a benchmark test, under what conditions? | **105** |

The agreed Sec 2–7 outline is retained. Repository entries are organized by their actual contributions; comparisons are labeled separately. Counts are unique within each part and include its comparisons.

<!-- NAVIGATION:END -->

<!-- FRAMEWORK:BEGIN -->

### Survey Framework: Three-Stage Allocation, Two-Timescale Contract & Evaluation

**What is a Code World Model (CWM)?** Within **Programmable World Models**, Code World Models (Stage 2—e.g., CWM, PWM, BoxWorld, State World Models, Oneira, WorldRuler, Matrix-Game 4.0) execute explicit programs, typed state tables, or 3D proxy engines authoritatively before conditional neural rendering. Sec 2 formalizes the two-timescale operational contract (`s̃_{t+1} ~ F_{k(t)}(s_t, a_t)` → `c_{t+1} = Π(s̃_{t+1}, v_{t+1})` → `o_{t+1} = R_θ(c_{t+1}, h_t, r_t)` → `s_{t+1} = Γ(s̃_{t+1}, Φ(o_{t+1}); F_{k(t)})`, with outer slow rule revision `M`).

| Stage | State &amp; Dynamics Allocation | Primary Bottleneck |
|---|---|---|
| **Stage 1 · Implicit Neural** | Frame history / latents; implicit backbone transitions (e.g., Genie 4, DreamDojo, GameNGen) | Off-screen evolution &amp; non-editable entity state (82.5% → 19.4% consistency drop on WBench-Long) |
| **Stage 2 · Code WMs (Focus)** | Executable code / proxies; deterministic program or engine rules (e.g., CWM, PWM, State World Models, WorldRuler, Matrix-Game 4.0) | Automated authoring brittleness &amp; proxy appearance leakage (raises rule compliance 32% → 92% on WorldState-Bench) |
| **Stage 3 · Learnable (Outlook)** | Shared explicit 3D/4D or entity state; learned dynamics + online calibration (e.g., PlayGen2, MASS, UniState, PointWorld, PRIO) | Unified closed-loop state authority across open worlds |

Stage 3 frames a forward-looking architectural horizon rather than a single completed open-world system; individual prototypes demonstrate specific pillars.

| Technical section | Key interfaces &amp; comparisons |
|---|---|
| Sec 3 · World State Substrates | Explicit schemas &amp; proxies, native 3D/4D spatial substrates, commitment granularity, off-screen persistence |
| Sec 4 · World Dynamics and Control | Program/engine execution, learned 3D/4D dynamics, MLLM controllers, authoritative state ownership |
| Sec 5 · Generative Neural Rendering | Conditioning interfaces `Π`, 3D appearance memory `r_t`, causal streaming routes, proxy leakage invariance |
| Sec 6 · Closing the Loop | Observation writeback gating `Γ`, localized editing &amp; save/load consistency, live two-timescale steering `M` |

Sec 7 audits benchmarks across **three evidence channels**—**Channel 1** Observation Frames (`o_t`), **Channel 2** Runtime / Edit / Writeback Checks (`s_t, F_k, Γ, M`), and **Channel 3** Closed-Loop Policy &amp; External Trials (`π`)—paired with a **fault-attribution rule** and a **6-item minimal cross-stage reporting checklist** (catalogued below under facets **B1–B4**).

Detailed comparisons: [Code WM mechanism matrix](docs/literature/code-wm-matrix.md) · Machine-readable data: [`data/papers.json`](data/papers.json), [`papers.bib`](papers.bib), [`llms.txt`](llms.txt), [Full `llms-full.txt`](https://freedomintelligence.github.io/Awesome-Code-World-Model/llms-full.txt) · Coverage review: [repository review](docs/literature/repo-check.md).

<!-- FRAMEWORK:END -->

<a id="paper-collection"></a>
## Paper Collection

<!-- CATALOG:BEGIN -->

**522 library sources** · updated through **2026-12-19** · **304** sources organized into the repository parts. [Full library](docs/literature/library.md).

The repository list includes systems, components, benchmarks, and clearly marked comparisons. Per-entry checks and pending bibliographic updates are in the [repository review](docs/literature/repo-check.md).

<a id="papers-sec-02"></a>

### Sec 2 · Foundations and Paradigm Evolution

*How do end-to-end video models, Code WMs, and emerging decoupled components relate?*

[2.1 Problem Formulation, Behavioral Probes, and Scope](#papers-sec-2-1) · [2.2 From End-to-End Video Models to Code World Models and Beyond](#papers-sec-2-2) · [2.3 Two-Timescale Engine Formulation](#papers-sec-2-3)


<a id="papers-sec-2-1"></a>

#### 2.1 · Problem Formulation, Behavioral Probes, and Scope

*Define state, transitions, observations, and inclusion boundaries.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation (Code World Models Survey)** | Survey of code world models coupling executable representations with generative video, organizing the field around six responsibilities assigned to code, comparing trade-offs against learned-transition models, and mapping benchmarks to failure attribution. | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **From Pixels to States: Rethinking Interactive World Models as Game Engines** | Reviews interactive game world models through the game-engine loop of action, state and observation, and releases a state-annotated Black Myth: Wukong gameplay data engine. | [PDF](https://arxiv.org/abs/2607.14076) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | Combines causal video world modeling with interactive controls and an agent harness for longer world exploration; the video generator remains distinct from an executable scene program. | [PDF](https://arxiv.org/abs/2607.07534) |
| `2025` | **Introducing Odyssey-2: A General-Purpose World Model** | Official announcement of a causal autoregressive video world model steered by live text prompts; retained as an interactive-video comparator with undisclosed internal state. | [Project](https://odyssey.systems/introducing-odyssey-2) |
| `2024` | **Genie: Generative Interactive Environments** | Learns a latent action space and action-conditioned video dynamics from unlabelled video, providing an early generative interactive-environment baseline. | [PDF](https://arxiv.org/abs/2402.15391) |
| `2024` | **Video generation models as world simulators (Sora)** | Technical report on scaling diffusion transformers over spacetime video patches, documenting qualitative simulation capabilities alongside failures of physical interactions and object-state consistency. | [Project](https://openai.com/index/video-generation-models-as-world-simulators/) |
| `2023` | **Mastering Diverse Domains through World Models (DreamerV3)** | Canonical latent world model that compresses observations into learned recurrent latent states for imagination-based policy learning across diverse domains. | [PDF](https://arxiv.org/abs/2301.04104) |
| `2018` | **World Models (World Models (Ha & Schmidhuber))** | Foundational latent world model compressing observations via a VAE and predicting future latent transitions with a recurrent MDN-RNN. | [PDF](https://arxiv.org/abs/1803.10122) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model (PlaySmith)** | Builds persistent visual observers, executable predictors and rollout-based controllers from interaction with browser games; its dynamics contribution is distinct from generative rendering. | [PDF](https://arxiv.org/abs/2611.35702) |
| `2026` | **Do We Still Need Reinforcement Learning When We Can Read the World Model?** | Studies coding agents that inspect readable environment source code to directly synthesize and iteratively refine executable decision policies, matching or outperforming task-specific RL with far fewer interactions. | [PDF](https://arxiv.org/abs/2611.34656) |
| `2026` | **Interactive Neural Computers** | Interactive Neural Computers studies persistent modular memory in a neural desktop/GUI simulator, including memory transplantation; it is a scope comparator for spatial worlds. | [PDF](https://arxiv.org/abs/2611.32811) |
| `2026` | **Twin: Playing an Unknown Game with a Test-Time Digital Twin** | Twin builds a test-time digital twin and checks historical transitions before choosing actions in unknown games. | [PDF](https://arxiv.org/abs/2608.14490) |
| `2026` | **Code2World: A GUI World Model via Renderable Code Generation** | Code2World learns next-GUI code generation with AndroidCode, visual revision, and render-aware learning. | [PDF](https://arxiv.org/abs/2602.09856) |
| `2025` | **Web World Models** | Web World Models uses typed web state and code-defined rules as the substrate for persistent, generative worlds. | [PDF](https://arxiv.org/abs/2512.23676) |
| `2025` | **CWM: An Open-Weights LLM for Research on Code Generation with World Models (Meta FAIR CWM)** | Open-weights LLM trained on Python execution traces to reason about software execution; included for terminology disambiguation against interactive Code World Models. | [PDF](https://arxiv.org/abs/2510.02387) |
| `2025` | **PoE-World: Compositional World Modeling with Products of Programmatic Experts** | PoE-World composes programmatic experts into a stochastic world model for prediction and planning. | [PDF](https://arxiv.org/abs/2505.10819) |
| `2025` | **Text2World: Benchmarking Large Language Models for Symbolic World Model Generation** | Text2World evaluates text-to-PDDL world-model generation with diverse domains and execution-based criteria. | [PDF](https://arxiv.org/abs/2502.13092) |
| `2024` | **Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents (WebDreamer)** | Uses an LLM directly as an world model to simulate natural-language web-page outcomes of candidate actions before committing irreversible steps. | [PDF](https://arxiv.org/abs/2411.06559) |
| `2024` | **Can Language Models Serve as Text-Based World Simulators? (ByteSized32-State-Prediction)** | paradigm anchor: tests prompted LLMs directly predicting JSON state transitions across 32 text games, revealing arithmetic and multi-step constraint drift without code execution. | [PDF](https://arxiv.org/abs/2406.06485) |
| `2024` | **Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search (GIF-MCTS)** | GIF-MCTS searches executable Python world models using descriptions, offline transitions, and execution feedback. | [PDF](https://arxiv.org/abs/2405.15383) |
| `2024` | **WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment** | WorldCoder synthesizes Python transition and reward models from interaction, coupling model consistency with optimistic planning. | [PDF](https://arxiv.org/abs/2402.12275) |
| `2023` | **Reasoning with Language Model is Planning with World Model (RAP)** | paradigm anchor: repurposes a prompted LLM directly as a symbolic world model predicting textual next states inside Monte Carlo Tree Search without an executable program. | [PDF](https://arxiv.org/abs/2305.14992) |
| `2020` | **Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model (MuZero)** | Value-equivalent latent world model planning without pixel observation decoding. | [PDF](https://doi.org/10.1038/s41586-020-03051-4) |
| `2019` | **Learning Latent Dynamics for Planning from Pixels (PlaNet)** | Foundational latent-dynamics world model planning directly in compact recurrent state spaces from pixels. | [PDF](https://proceedings.mlr.press/v97/hafner19a.html) |
| `1998` | **Planning and Acting in Partially Observable Stochastic Domains (POMDP)** | Foundational formulation of belief-state planning under partial observability. | [PDF](https://doi.org/10.1016/S0004-3702(98)00023-X) |
| `1991` | **Dyna, an Integrated Architecture for Learning, Planning, and Reacting** | Classic architecture uniting direct real-world interaction with internal model-based simulated planning. | [PDF](https://doi.org/10.1145/122344.122377) |

</details>


<a id="papers-sec-2-2"></a>

#### 2.2 · From End-to-End Video Models to Code World Models and Beyond

*Stage 1 supplies context; Stage 2 Code WMs are the focus; Stage 3 describes a target design and maturing components.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes). | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation (Code World Models Survey)** | Survey of code world models coupling executable representations with generative video, organizing the field around six responsibilities assigned to code, comparing trade-offs against learned-transition models, and mapping benchmarks to failure attribution. | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **Astraverse: Programming Worlds** | Programmable world demonstration combining structured code interfaces with interactive generative simulation. | [PDF](https://research.google/conferences-and-events/google-at-neurips-2026-atlanta/) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Code2Worlds: Empowering Coding LLMs for 4D World Generation** | Code2Worlds generates object and scene programs for 4D simulation, using Blender dynamics and visual motion feedback. | [PDF](https://arxiv.org/abs/2602.11757) |
| `2024` | **Diffusion Models Are Real-Time Game Engines (GameNGen)** | frame-space neural game engine simulating DOOM in real time via an action-conditioned diffusion model over recent frame history without explicit code state. | [PDF](https://arxiv.org/abs/2408.14837) |
| `2024` | **GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning** | Offline precursor: GPT writes Blender physics scripts to pre-render depth and edge sequences that guide single-clip text-to-video diffusion. | [PDF](https://openaccess.thecvf.com/content/CVPR2024W/CVPM/html/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.html) |
| `2024` | **SceneCraft: An LLM Agent for Synthesizing 3D Scene as Blender Code** | SceneCraft translates scene blueprints into Blender code and refines them with rendered visual feedback. | [PDF](https://arxiv.org/abs/2403.01248) |
| `2023` | **Combining Functional and Automata Synthesis to Discover Causal Reactive Programs (AutumnSynth)** | AutumnSynth alternates transition-function synthesis and automata synthesis to recover reactive programs with latent state. | [PDF](https://doi.org/10.1145/3571249) |
| `2017` | **Game Engine Learning from Video** | Learns executable game-engine rules from video and evaluates future-state prediction and agent training. | [PDF](https://www.ijcai.org/proceedings/2017/518) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Genie 4 is now available** | Official product announcement for interactive world generation with live text steering and native audio; internal state and dynamics architecture are not disclosed. | [Project](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) |
| `2026` | **Atlas: A World Model for Spatial Intelligence** | Spatial-intelligence world model unifying persistent 3D structure with interactive visual generation. | [PDF](https://worldlabs.ai/blog/atlas) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS separates a learned authoritative typed-state updater from view rendering. Its matched comparison uses multiplayer Snake, with additional cross-game and scaling studies. | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos** | Generalist robot world model pretrained on large-scale human videos with distilled streaming inference. | [PDF](https://proceedings.mlr.press/v306/gao26q.html) |
| `2025` | **RTFM: A Real-Time Frame Model** | Real-time frame model indexing posed historical frames for view-consistent interactive rendering. | [PDF](https://worldlabs.ai/blog/rtfm) |
| `2025` | **Genie 3: A new frontier for world models** | Interactive general-purpose video world model sustaining multi-minute real-time navigation and prompting. | [PDF](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) |

</details>


<a id="papers-sec-2-3"></a>

#### 2.3 · Two-Timescale Engine Formulation

*Separate fast state execution and rendering from slower semantic edits.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | An executable engine resolves player actions under world rules and emits proxy video to a block-causal streaming renderer synchronized with simulation updates. | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | A generative renderer maps upstream reference video, a target first frame and a prompt to enhanced video. The upstream program maintains state and rules. Released tooling also includes a prompt-to-playable-game skill and workbench. | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | A three.js game engine maintains maps, rules and state, advancing on player inputs. Semantic frames connect it to a streaming MiniMax-H3 renderer. The demonstrated system separates executable simulation from generated appearance. | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Roblox Reality Hybrid Architecture: Democratizing Photorealistic Multiplayer Gaming (Roblox Hybrid)** | Industrial hybrid multiplayer architecture pairing an authoritative game engine with photorealistic neural rendering. | [PDF](https://about.roblox.com/newsroom/2026/04/roblox-reality-hybrid-architecture-democratizing-photorealistic-multiplayer-gaming) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Streaming Code World Model (Streaming CWM)** | A causal streaming CWM implementation: a 0.71-second video chunk takes 5.1 seconds on one H200 in the reported setup. Streaming here does not imply real-time interaction. | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |

</details>

[↑ Back to overview](#contents)

<a id="papers-sec-03"></a>

### Sec 3 · World State Substrates

*What persists beyond the current frame, and at what granularity?*

[3.1 Symbolic Tables, Bounding Boxes, and Whitebox Proxies](#papers-sec-3-1) · [3.2 Native 3D, 4D, and Multimodal Spatial Representations](#papers-sec-3-2) · [3.3 Commitment Granularity and Off-Screen Persistence](#papers-sec-3-3)


<a id="papers-sec-3-1"></a>

#### 3.1 · Symbolic Tables, Bounding Boxes, and Whitebox Proxies

*Compare state fields and executable scene representations, including construction interfaces.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **MosaicPFN: Behavioral Operator Tables for Agent World Modeling** | Prior-data fitted network that represents each object's finite local transition rule as a behavioral operator table, inferring interaction graphs and reusable per-object rules from partial traces in one forward pass. | [PDF](https://arxiv.org/abs/2612.28765) |
| `2026` | **Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness (CEVR)** | Explores code as an executable visual representation (CEVR) via an Image-to-Code-to-Image coding-agent harness that builds and verifies explicit objects, lights, and cameras in structured scene programs to bridge the photorealism gap. | [PDF](https://arxiv.org/abs/2612.27210) |
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | Multi-agent long-form video generation framework backed by a persistent executable code world: divides conditioning into coarse proxy video (geometry/kinematics), reference images (static appearance), and text (semantics), and deterministically derives parallel vs. sequential shot dependencies from 3D foreground overlap. | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | Couples a coding agent with a reference-to-video model around a verified editable 3D scene program compiled from 2D floor plans into Depth-UV-Front (DUVF) proxy videos, paired with region-routed reference conditioning and persistent 3D-ID object revisit memory. | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | Reformulates novel-to-film generation as coupled world execution and camera observation: compiles a dynamic world graph of evolving entity states into a unified-timeline 3D simulator producing camera-specific proxy observations for video synthesis, alongside the six-dimension SceneWorldBench persistence benchmark. | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | Agentic world model (JiT-World) where background coding agents author 3D boxes and NPC interaction programs on demand ahead of the user, while a world engine projects occlusion-aware 2D boxes to a 4-step DMD streaming video renderer trained on 2D box tracks from real videos with pose-retrieved past clips. | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic** | Automatically generates 3D interactive appliance assets equipped with physically executable control logic (operating modes and assembly-state dependencies) grounded in user manuals and product images. | [PDF](https://arxiv.org/abs/2612.20635) |
| `2026` | **Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning** | Reconstructs a shared 3D world of scene geometry, human motion, and cameras from edited multi-shot films by pairing a VLM-authored programmable world with object-identity and setting-direction geometric constraints, point-cloud alignment, and video inpainting. | [PDF](https://arxiv.org/abs/2612.16144) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | Controls video generation using compact visual programs in a domain-specific language (DSL) compiled and rasterized into previewable, editable control videos encoding identity, location, motion, timing, stacking order, and camera movement for a LoRA-adapted video diffusion transformer. | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | Reconstructs all 1,006 ScanNet++ real-world multi-view captures into physically interactive editable part-based scene programs (objects, parts, joints, physical properties) via orchestrated MLLM agents with part-aware geometric alignment and observation-grounded physical refinement. | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **Code Any Shape: Feedforward 3D Program Generation from a Single Image** | Trains a vision-language model via SFT and hierarchical execution-grounded RL on 617K image-3D-code triplets (GeoFunc language, CAS-600K) to generate general-purpose editable 3D programs in a single forward pass, matching agent loops at ~200x lower cost. | [PDF](https://arxiv.org/abs/2612.11712) |
| `2026` | **HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation** | Code-centric multi-agent image-to-3D scene generation framework where Arranger, Modeler, and Refiner agents predict and visually refine executable Blender Python layout code with object identities and 3D transforms, optimized via GRPO rewards for executability and spatial alignment. | [PDF](https://arxiv.org/abs/2612.11499) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | Policy-in-the-loop agentic 3D scene generation combining difficulty-aware structured scene planning, execution-grounded rollout diagnosis (standard vs. oracle), and constrained local scene editing to improve embodied navigation training efficiency. | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **CodeV: Taming Video Generation via Agentic Coding** | Hierarchical coding-agent framework that constructs and verifies spatiotemporal 3D clay proxies to tame complex layouts, camera motion, and multi-entity dynamics for downstream video generation. | [PDF](https://arxiv.org/abs/2612.07890) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | Factorized Coactive Code World Model for multi-agent environments that separates executable multi-agent dynamics from per-observer visual synthesis to preserve causal consistency under concurrent actions and partial observability. | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory** | Driving video world model conditioned on a code-defined blocks world specifying both traffic participants and static scene geometry, paired with instance-level memory that associates cached tokens with specific entities across long rollouts. | [PDF](https://arxiv.org/abs/2612.04169) |
| `2026` | **Mundo: Towards Customizable World Models** | Images are reconstructed into an editable 3D proxy. A scene program specifies objects and physical parameters; scripts and usually MuJoCo evolve state. Proxy frames condition a video renderer together with context views. | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **SemProxy: Semantic 3D Proxies for Controllable Agentic 3D Modeling** | Introduces labeled 3D bounding-box semantic proxies serialized as text and rendered views (via ProxyStudio) so users can interactively steer coding agents during object- and scene-level 3D modeling without extra training. | [PDF](https://arxiv.org/abs/2611.34414) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **VideoCoS: When Do Executable World States Help Video Reasoning and Generation?** | Reconstructs executable Blender skeletons to analyze when explicit world states improve video reasoning and counterfactual generation. | [PDF](https://arxiv.org/abs/2611.35375) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **NeoWorld-3: From Pixels to Code-Defined Physical Worlds** | Reconstructs editable geometry programs from visual evidence through hierarchical coding agents, differentiable parameter fitting and articulation/physics checks. | [PDF](https://arxiv.org/abs/2610.27690) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **CityCode: Building Agent-Operable 3D Cities from Sparse Aerial Observations** | Builds agent-operable, parameterized 3D cities from one aerial image per region, kept as persistent code-based state with entity identities and versioned, validated updates. | [PDF](https://arxiv.org/abs/2610.18342) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten connects program-defined simulation backends to a shared real-time renderer and reusable agent playbooks. | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR coordinates executable whitebox world construction with a generative Artist for open-ended visual worlds. | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **D3D-GEN: Robot-Aware Domain-Grounded Interactive 3D World Generation for Social Robotics** | Uses domain-grounded retrieval, scene planning and robot-aware construction to produce interactive 3D environments for social-robotics simulators. | [PDF](https://arxiv.org/abs/2608.11876) |
| `2026` | **SceneCode: Executable World Programs for Editable Indoor Scenes with Articulated Objects** | SceneCode builds editable indoor world programs with articulated objects, simulation exports, and persistent scene organization. | [PDF](https://arxiv.org/abs/2605.19587) |


<a id="papers-sec-3-2"></a>

#### 3.2 · Native 3D, 4D, and Multimodal Spatial Representations

*Spatial-state methods and representation components; their dynamics mechanisms differ.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **COMET: Compositional Memory for Temporally Consistent World Models** | Constructs compositional spatial memories from historical observations and predicts target-view memories injected via memory attention into a DiT backbone to preserve local detail and global consistency across long-horizon revisits. | [PDF](https://arxiv.org/abs/2612.28018) |
| `2026` | **MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds** | Reconstruction-native world model unifying panoramic initialization, semantic reasoning, exploratory navigation, geometric-memory view expansion, and outlier-corrected 3D Gaussian Splatting for persistent real-time navigable 3D worlds. | [PDF](https://arxiv.org/abs/2612.27264) |
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | Stores captured scenes as an editable analytic Gaussian proxy plus compact scene tokens so one-step neural refinement delivers 43 FPS real-time interactive camera changes, moment revisits, and proxy-driven object editing. | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation** | Scales simulation-ready articulated 3D assets for robot manipulation by having a coding model write each asset as a program while a physics simulator verifies operability and provides quantitative feedback for iterative repair. | [PDF](https://arxiv.org/abs/2612.10470) |
| `2026` | **Building New York City with Agents (Building NYC with Agents)** | Equips coding agents with a structured domain harness and hierarchical building SDK to reconstruct real-world city buildings from maps and imagery into executable articulated 3D digital twins with semantic parts, operable joints, and interior floors, using harness evolving to distill frontier skills to low-cost agents. | [PDF](https://arxiv.org/abs/2612.07444) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | Turns a single real image into action-controllable robot interaction videos by simulating task-relevant objects in a physics engine and rendering them with a foundation video model grounded by 3D anchors, entity-centric memory, and cross-view attention. | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **PhysVerse: Deformable Simulation-Ready 4D World Modeling from Monocular Videos** | Deformable simulation-ready 4D world modeling reconstructed from monocular video. | [PDF](https://arxiv.org/abs/2612.04049) |
| `2026` | **PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds** | Predicts an object configuration-space representation from static geometry, then uses it for physics-based interactive dynamics rather than invoking a neural predictor at every simulation step. | [PDF](https://arxiv.org/abs/2611.25500) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **AEON: Unifying Video and 3D World Models** | Decodes generative video latents into renderable 4D Gaussian representations through a reconstruction decoder and domain adapter; explicit geometry alone does not establish a physical transition law. | [PDF](https://arxiv.org/abs/2610.28631) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState: combines prescribed 6-DoF object-motion interventions with video-generated physical responses whose updated geometry and latents write back into persistent 3D memory. | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Holo4D: Holistic 4D Reconstruction as Geometric Control for Video Diffusion** | Uses holistic 4D scene reconstruction as dense geometric conditioning for controllable video diffusion. | [PDF](https://arxiv.org/abs/2610.25276) |
| `2026` | **DepthWorld: 3D World Model for Robot Manipulation** | Generates multi-view RGB and depth for robot manipulation using a video-diffusion backbone and calibrated 3D reconstruction; geometry prediction is not an executable contact model. | [PDF](https://arxiv.org/abs/2610.08780) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | Predicts articulated 3D world states, converts them to geometry with a parameter-free graphics bridge, and delegates appearance to a video renderer. | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **Latent Spatial Memory for Video World Models (Mirage)** | Stores and queries compressed latent spatial memory tensors to improve viewpoint revisit consistency in video world models. | [PDF](https://arxiv.org/abs/2606.09828) |
| `2026` | **HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds** | Combines panorama generation, trajectory planning, memory-based view expansion and 3D composition; reconstructs multi-view inputs and supports interactive 3DGS rendering through WorldLens. | [PDF](https://arxiv.org/abs/2604.14268) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | Conditions video trajectory re-rendering on compressed 3D scene latents from large 4D reconstruction models to avoid propagating explicit point-cloud noise. | [PDF](https://arxiv.org/abs/2601.14674) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | Maintains an updatable 3D spatial point-cloud memory from generated frames and retrieves camera-aligned views to condition long-horizon video generation. | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **Marble: A Multimodal World Model** | Official release describes multimodal 3D world generation, editing and expansion, with exportable Gaussian splats and meshes; these assets do not imply an executable dynamics model. | [Project](https://worldlabs.ai/blog/marble-world-model) |
| `2025` | **HunyuanWorld 1.0: Generating Immersive, Explorable, and Interactive 3D Worlds from Words or Pixels** | Generates explorable 3D worlds from text or images through panoramic scene generation and structured 3D reconstruction; distinct from the later HY-World 2.0 paper. | [PDF](https://arxiv.org/abs/2507.21809) |
| `2023` | **PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics** | Integrates continuum-mechanics MPM physics directly into 3D Gaussian Splatting substrates. | [PDF](https://arxiv.org/abs/2311.12198) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **World-R0: A Unified Representation for World Modeling** | Uses a causal encoder and asymmetric distillation for unified video, action and 3D representations; representation unification does not by itself supply executable world rules. | [PDF](https://arxiv.org/abs/2611.37003) |

</details>


<a id="papers-sec-3-3"></a>

#### 3.3 · Commitment Granularity and Off-Screen Persistence

*Distinguish persistent geometry, rule facts, appearance memory, and off-screen evolution.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **PhyState: From RGB to Physics-Grounded 4D Latent World Models** | Forecasts physics-grounded 4D futures from single RGB frames in a compact 4D-supervised latent space, decoding future 3D point tracks, velocities, and collisions rather than pixels for downstream MPC. | [PDF](https://arxiv.org/abs/2612.28870) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | Separates explicit world state evolution from visual generation via an executable world program that advances entity states with world time even during observation interruptions, bridging evolved states as proxy conditions to a frozen video generator with a dual-level program/observation verifier. | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | Aligns persistent appearance memory with code-world geometry using normal and instance maps, world/camera memory and instance-specific attention caches; introduces CodeMemBench. | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | A few-step causal video renderer that stores generated appearance features directly on object mesh surfaces and retrieves them via rasterization on revisit, transferring zero-shot to coding-agent worlds at 720p 40 FPS. | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | Maintains multi-agent 3D state independently of generated RGB, combining motion priors with learned scene-conditioned corrections before visual synthesis. | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **Eidetic Code World Model (Paintress)** | Couples an executable geometric proxy with an independently parameterized 3D Gaussian appearance memory (separating confidence-gated writing from refined reading) to retain generated visual appearance across camera revisits, paired with the Expedition-33 benchmark. | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | Combines agent-level planning with spatial memory and generated video chunks, using geometric alignment and occlusion-aware history retrieval for world interaction. | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | Hierarchical planning predicts typed regional and tile specifications; fixed procedural generators compile them, while persistent records retain identities, boundary contracts and edits across streaming revisits. | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState: combines prescribed 6-DoF object-motion interventions with video-generated physical responses whose updated geometry and latents write back into persistent 3D memory. | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | Shares an explicit reconstructed 3D map across driving agents, conditions video with geometric control maps, and progressively updates memory from selected rollout keyframes. | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **WorldWeave: Growing Persistent Geometric Worlds for Video Generation** | WorldWeave maintains a persistent geometric prior for video generation. Its current scope is static geometry; dynamic interactions remain future work. | [PDF](https://arxiv.org/abs/2609.34221) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **ActWorld: From Explorable to Interactive World Model via Action-Aware Memory** | Uses action-aware memory to extend visually explorable world models toward interaction while retaining learned video-state evolution. | [PDF](https://arxiv.org/abs/2606.17730) |
| `2026` | **Latent Spatial Memory for Video World Models (Mirage)** | Stores and queries compressed latent spatial memory tensors to improve viewpoint revisit consistency in video world models. | [PDF](https://arxiv.org/abs/2606.09828) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | Maintains an updatable 3D spatial point-cloud memory from generated frames and retrieves camera-aligned views to condition long-horizon video generation. | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **WorldMem: Long-term Consistent World Simulation with Memory** | Retrieves memory frames using pose and timestamp states to improve revisits and long-term scene consistency; stored visual history is distinct from executable world rules. | [PDF](https://arxiv.org/abs/2504.12369) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Write, Evolve, Read: Streaming Cameras into a Persistent World State for 4D Occupancy Forecasting (PersistWorld)** | Maintains scene-anchored 3D occupancy memory through write, evolve and read operations for driving-scene forecasting; distinct from the PERSIST video-generation paper. | [PDF](https://arxiv.org/abs/2611.30573) |
| `2026` | **OmniPersist: Persistent Dynamic World Modeling via Coupled Panoramic Evolution** | Coupled panoramic world modeling targeting persistent off-screen scene evolution. | [PDF](https://arxiv.org/abs/2611.32473) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS separates a learned authoritative typed-state updater from view rendering. Its matched comparison uses multiplayer Snake, with additional cross-game and scaling studies. | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **LiveWorld: Simulating Out-of-Sight Dynamics in Generative Video World Models** | Simulates out-of-sight dynamics inside generative video world models. | [PDF](https://arxiv.org/abs/2603.07145) |
| `2022` | **SlotFormer: Unsupervised Visual Dynamics Simulation with Object-Centric Models** | Object-centric latent transformer baseline for unsupervised visual dynamics simulation. | [PDF](https://arxiv.org/abs/2210.05861) |

</details>

[↑ Back to overview](#contents)

<a id="papers-sec-04"></a>

### Sec 4 · World Dynamics and Control

*Who computes action consequences, and which state is authoritative?*

[4.1 Programmatic and Engine Execution in Code World Models](#papers-sec-4-1) · [4.2 Learned 3D and 4D Physical Dynamics](#papers-sec-4-2) · [4.3 MLLM Controllers and Hierarchical Control](#papers-sec-4-3) · [4.4 Authoritative State Ownership](#papers-sec-4-4)


<a id="papers-sec-4-1"></a>

#### 4.1 · Programmatic and Engine Execution in Code World Models

*Program acquisition, engine extension, simulation construction, and execution.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **MosaicPFN: Behavioral Operator Tables for Agent World Modeling** | Prior-data fitted network that represents each object's finite local transition rule as a behavioral operator table, inferring interaction graphs and reusable per-object rules from partial traces in one forward pass. | [PDF](https://arxiv.org/abs/2612.28765) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | Represents scene layout and articulated actor motion as an executable 3D program authored by a vision-tool-aided LLM agent and retained across localized edits before neural video rendering; introduces the ComplexMotionIndoors benchmark. | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | Multi-agent framework that reconstructs observed robot scenes into resettable physical sandboxes grounded by formal task specifications to rehearse programs, check safety constraints, synchronize poses/physics via fast-slow updates, and promote verified repairs into reusable skills. | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | Reformulates novel-to-film generation as coupled world execution and camera observation: compiles a dynamic world graph of evolving entity states into a unified-timeline 3D simulator producing camera-specific proxy observations for video synthesis, alongside the six-dimension SceneWorldBench persistence benchmark. | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents** | Agentic code-execution gym for classical mechanics where models write Python physics simulations verified automatically against closed-form physical laws without human labels, enabling verifier-filtered rollouts to train a 7B coder matching frontier models. | [PDF](https://arxiv.org/abs/2612.23406) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes). | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | Separates explicit world state evolution from visual generation via an executable world program that advances entity states with world time even during observation interruptions, bridging evolved states as proxy conditions to a frozen video generator with a dual-level program/observation verifier. | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic** | Automatically generates 3D interactive appliance assets equipped with physically executable control logic (operating modes and assembly-state dependencies) grounded in user manuals and product images. | [PDF](https://arxiv.org/abs/2612.20635) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | Grounds written procedural guides into verified executable simulation environments (PhysHow-Studio, 500 environments) where coding agents author scenes, safety-constrained subgoals, and physical interaction rules until passing automated physical fail-to-pass checks. | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery** | Converts monocular real videos into physically grounded executable simulations via agentic algorithm discovery that jointly estimates geometry, object poses, camera parameters, and latent physical properties across diverse scenes. | [PDF](https://arxiv.org/abs/2612.16566) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | Reconstructs all 1,006 ScanNet++ real-world multi-view captures into physically interactive editable part-based scene programs (objects, parts, joints, physical properties) via orchestrated MLLM agents with part-aware geometric alignment and observation-grounded physical refinement. | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation** | Code-centric multi-agent image-to-3D scene generation framework where Arranger, Modeler, and Refiner agents predict and visually refine executable Blender Python layout code with object identities and 3D transforms, optimized via GRPO rewards for executability and spatial alignment. | [PDF](https://arxiv.org/abs/2612.11499) |
| `2026` | **Programmatic Discovery of Physical Dynamics (AutoSim)** | Introduces programmatic regression and AutoSim, where coding agents write, execute, and iteratively revise readable physical simulation programs against empirical measurements, achieving lowest median terminal error on 9 of 20 physical datasets. | [PDF](https://arxiv.org/abs/2612.11280) |
| `2026` | **Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds** | Programmable driving world model grounding both the streets and dynamic traffic of Seoul by coupling an LLM agent that compiles what-if requests into traffic/signal simulation with street-grounded generative video rendering. | [PDF](https://arxiv.org/abs/2612.11222) |
| `2026` | **RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation** | Scales simulation-ready articulated 3D assets for robot manipulation by having a coding model write each asset as a program while a physics simulator verifies operability and provides quantitative feedback for iterative repair. | [PDF](https://arxiv.org/abs/2612.10470) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | Spatiotemporal Code World Model (ST-CWM) that drives both robot simulation and video rendering from a single bounded editable task specification so visual synthesis preserves the spatial and temporal events triggering each robot action. | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model** | Uses a code world model both to generate diverse dynamic elevator social-navigation training worlds and at deployment time to predict pedestrian motion and correct unsafe actions before execution on a real wheeled-legged robot. | [PDF](https://arxiv.org/abs/2612.07016) |
| `2026` | **Code-As-Policy Towards Agentic Generative Intelligence (Code-As-Policy Generative)** | Training-free framework in which coding MLLMs compile explicit scene states and state-transition programs to steer downstream generative models. | [PDF](https://arxiv.org/abs/2612.06940) |
| `2026` | **Building New York City with Agents (Building NYC with Agents)** | Equips coding agents with a structured domain harness and hierarchical building SDK to reconstruct real-world city buildings from maps and imagery into executable articulated 3D digital twins with semantic parts, operable joints, and interior floors, using harness evolving to distill frontier skills to low-cost agents. | [PDF](https://arxiv.org/abs/2612.07444) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | Factorized Coactive Code World Model for multi-agent environments that separates executable multi-agent dynamics from per-observer visual synthesis to preserve causal consistency under concurrent actions and partial observability. | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis** | Orchestrated coding agents synthesize reusable task-and-motion-planning (TAMP) programs—task models, predicate tests, motion samplers, and trajectory checkers—from language and simulator state to generate demonstrations without further LLM calls. | [PDF](https://arxiv.org/abs/2612.00846) |
| `2026` | **Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use** | Physical coding model trained via reinforcement learning for generalizable, native robot-use code generation. | [PDF](https://arxiv.org/abs/2612.15470) |
| `2026` | **Mundo: Towards Customizable World Models** | Images are reconstructed into an editable 3D proxy. A scene program specifies objects and physical parameters; scripts and usually MuJoCo evolve state. Proxy frames condition a video renderer together with context views. | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | Program-level 4D state verifier for code-to-video generation that executes each 3D scene program to check object and camera spatiotemporal constraints invisible to 2D VLM judges, driving rejection-sampling fine-tuning and verifier-gated harness evolution. | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation** | Function-Aligned Neural Engine (FANE) for rule-consistent video game simulation, aligning neural interactive video generation with explicit game-rule functions to preserve playable rule consistency. | [PDF](https://arxiv.org/abs/2611.37049) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | An explicit traffic simulator projects HD maps and 3D boxes to seven cameras, while a causal diffusion renderer synthesizes surround video through staged distillation. | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **TelePhysica: Agentic Reconstruction of Physically Interactive Scenes** | Reconstructs visual meshes and executable physical models from a photograph, checks equilibrium, then simulates interventions such as reversing an applied force. Simulated trajectories can also guide video synthesis. | [PDF](https://arxiv.org/abs/2611.18078) |
| `2026` | **BWM-Forge: Agentic World Programming for Embodied Intelligence** | Multi-agent world-programming framework where coding agents construct editable Blender scene programs specifying objects, robot motion, and cameras to emit structural proxy videos refined by a generative video model, with experience reuse across tasks. | [PDF](https://arxiv.org/abs/2611.16221) |
| `2026` | **Video-Coder: Reinforcing Agentic Coding for Video Generation** | Trains a code-driven video generation agent via SFT and harness-native RL (annealing from execution rewards to video rewards) to autonomously write and execute dynamic 3D scene programs producing Draft Videos that condition downstream video generators. | [PDF](https://arxiv.org/abs/2611.09894) |
| `2026` | **Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents** | Writes an executable world program before predicting transitions for robot code agents. | [PDF](https://arxiv.org/abs/2611.36808) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation** | Compiles generated visual scenes into MuJoCo-compatible worlds with physical attributes and refines executable dynamics using simulator feedback. | [PDF](https://arxiv.org/abs/2610.17651) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten connects program-defined simulation backends to a shared real-time renderer and reusable agent playbooks. | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **EMPIRIC: Experiment-Driven Learning of Residual World Models for Robot Planning** | EMPIRIC learns residual code that extends a physics engine with missing forces, constraints, and hidden state. | [PDF](https://arxiv.org/abs/2609.35047) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR coordinates executable whitebox world construction with a generative Artist for open-ended visual worlds. | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning** | Code as Worlds discovers executable physical representations through propose, instantiate, execute, render, and verify loops. | [PDF](https://arxiv.org/abs/2608.27549) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie combines persistent game-engine state and rules with a whitebox-conditioned interactive neural renderer. | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **D3D-GEN: Robot-Aware Domain-Grounded Interactive 3D World Generation for Social Robotics** | Uses domain-grounded retrieval, scene planning and robot-aware construction to produce interactive 3D environments for social-robotics simulators. | [PDF](https://arxiv.org/abs/2608.11876) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | Offline Code-as-CoT pipeline: coding agent synthesizes Blender simulation drafts up front for bidirectional video diffusion rather than interactive step-by-step action response. | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction** | ChronoAgentic constructs PyChrono simulation programs using planning, coding, visual review, and trajectory checks. | [PDF](https://arxiv.org/abs/2605.14398) |
| `2026` | **Code2Worlds: Empowering Coding LLMs for 4D World Generation** | Code2Worlds generates object and scene programs for 4D simulation, using Blender dynamics and visual motion feedback. | [PDF](https://arxiv.org/abs/2602.11757) |
| `2025` | **PhysGen3D: Crafting a Miniature Interactive World from a Single Image** | Crafts miniature interactive 3D scenes from a single image and renders deformed meshes through Mitsuba3 PBR compositing. | [PDF](https://arxiv.org/abs/2503.20746) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model (PlaySmith)** | Builds persistent visual observers, executable predictors and rollout-based controllers from interaction with browser games; its dynamics contribution is distinct from generative rendering. | [PDF](https://arxiv.org/abs/2611.35702) |
| `2026` | **Twin: Playing an Unknown Game with a Test-Time Digital Twin** | Twin builds a test-time digital twin and checks historical transitions before choosing actions in unknown games. | [PDF](https://arxiv.org/abs/2608.14490) |
| `2025` | **PoE-World: Compositional World Modeling with Products of Programmatic Experts** | PoE-World composes programmatic experts into a stochastic world model for prediction and planning. | [PDF](https://arxiv.org/abs/2505.10819) |
| `2024` | **Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search (GIF-MCTS)** | GIF-MCTS searches executable Python world models using descriptions, offline transitions, and execution feedback. | [PDF](https://arxiv.org/abs/2405.15383) |
| `2024` | **WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment** | WorldCoder synthesizes Python transition and reward models from interaction, coupling model consistency with optimistic planning. | [PDF](https://arxiv.org/abs/2402.12275) |

</details>


<a id="papers-sec-4-2"></a>

#### 4.2 · Learned 3D and 4D Physical Dynamics

*Spatial dynamics models, followed by explicit comparisons with typed-state and hybrid physics methods.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Hybrid Analytic Differentiability for Physics Simulation** | Introduces hybrid analytic differentiability for GPU-batched MuJoCo Warp, combining implicit differentiation of converged constraint solves (constant memory) with autodiff and custom analytic tree derivatives without altering forward dynamics. | [PDF](https://arxiv.org/abs/2612.29429) |
| `2026` | **PhyState: From RGB to Physics-Grounded 4D Latent World Models** | Forecasts physics-grounded 4D futures from single RGB frames in a compact 4D-supervised latent space, decoding future 3D point tracks, velocities, and collisions rather than pixels for downstream MPC. | [PDF](https://arxiv.org/abs/2612.28870) |
| `2026` | **Programmatic Discovery of Physical Dynamics (AutoSim)** | Introduces programmatic regression and AutoSim, where coding agents write, execute, and iteratively revise readable physical simulation programs against empirical measurements, achieving lowest median terminal error on 9 of 20 physical datasets. | [PDF](https://arxiv.org/abs/2612.11280) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | Maintains multi-agent 3D state independently of generated RGB, combining motion priors with learned scene-conditioned corrections before visual synthesis. | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds** | Predicts an object configuration-space representation from static geometry, then uses it for physics-based interactive dynamics rather than invoking a neural predictor at every simulation step. | [PDF](https://arxiv.org/abs/2611.25500) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **PaletteSim: Fast Multi-Engine Neural Simulation** | Fast multi-engine neural simulation bridging heterogeneous physics backends for interactive dynamics. | [PDF](https://arxiv.org/abs/2611.38697) |
| `2026` | **AEON: Unifying Video and 3D World Models** | Decodes generative video latents into renderable 4D Gaussian representations through a reconstruction decoder and domain adapter; explicit geometry alone does not establish a physical transition law. | [PDF](https://arxiv.org/abs/2610.28631) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | Predicts articulated 3D world states, converts them to geometry with a parameter-free graphics bridge, and delegates appearance to a video renderer. | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **PhysCoRe: Physics-Corrected Residual World Models for Material-Aware Deformable Dynamics** | Physics-corrected residual world models combining analytical solvers with learned residuals for deformable dynamics. | [PDF](https://arxiv.org/abs/2607.20653) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | Editable multiplayer diffusion game engine reading intermediate denoiser features to predict incremental pose updates across shared levels. | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **WonderPlay: Dynamic 3D Scene Generation from a Single Image and Actions** | Generates dynamic 3D scenes from a single image and actions by pairing physics simulation with video priors. | [PDF](https://arxiv.org/abs/2505.18151) |
| `2025` | **PhysDreamer: Physics-Based Interaction with 3D Objects via Video Generation** | Distills physical material properties into 3D Gaussians from video priors for interactive object dynamics. | [PDF](https://link.springer.com/chapter/10.1007/978-3-031-72627-9_22) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **World Models as Native Latent Action Models (NativeLAM / PAWlicy)** | Learns inverse and forward latent-action dynamics within a video diffusion backbone for action representation and policy transfer; retained as a robotics comparison. | [PDF](https://arxiv.org/abs/2611.30898) |
| `2026` | **From Pixels to Executable Physics: Behavior-Grounded World Models for Embodied Action Consequence Prediction (DR-WM)** | Combines RGB scene reconstruction and behavior-calibrated terrain contact priors with physics simulation, using simulated motion and geometry to guide a video world model. | [PDF](https://arxiv.org/abs/2610.17630) |
| `2026` | **DepthWorld: 3D World Model for Robot Manipulation** | Generates multi-view RGB and depth for robot manipulation using a video-diffusion backbone and calibrated 3D reconstruction; geometry prediction is not an executable contact model. | [PDF](https://arxiv.org/abs/2610.08780) |
| `2026` | **EMPIRIC: Experiment-Driven Learning of Residual World Models for Robot Planning** | EMPIRIC learns residual code that extends a physics engine with missing forces, constraints, and hidden state. | [PDF](https://arxiv.org/abs/2609.35047) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS separates a learned authoritative typed-state updater from view rendering. Its matched comparison uses multiplayer Snake, with additional cross-game and scaling studies. | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation** | Couples explicit game state variables and visual latents via bidirectional joint attention for mechanics-consistent neural game generation. | [PDF](https://arxiv.org/abs/2607.26754) |
| `2026` | **ActWorld: From Explorable to Interactive World Model via Action-Aware Memory** | Uses action-aware memory to extend visually explorable world models toward interaction while retaining learned video-state evolution. | [PDF](https://arxiv.org/abs/2606.17730) |
| `2026` | **PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation** | Scales 3D point-based world models for in-the-wild robotic manipulation dynamics. | [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Huang_PointWorld_Scaling_3D_World_Models_for_In-The-Wild_Robotic_Manipulation_CVPR_2026_paper.pdf) |
| `2026` | **LaWM: Learning Physics from Real Video with Least Action World Models for Long-Horizon Consistency** | Least-action world model learning physical consistency directly from real video. | [PDF](https://arxiv.org/abs/2605.08279) |

</details>


<a id="papers-sec-4-3"></a>

#### 4.3 · MLLM Controllers and Hierarchical Control

*Separate semantic instruction handling from per-step state updates.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | Agentic driving world model coupling VLM subagents, a traffic execution layer, and a controllable multi-view video generator inside an inner closed-loop interaction cycle and an outer experience-guided scenario-refinement loop; introduces the 90-scenario Waymo-grounded DriveVerse Benchmark. | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **Apollo World: Building Driveable Worlds at Scale** | Separates goal-conditioned traffic-agent evolution from causal multi-view camera and LiDAR generation, using structured scene conditions for driving world simulation. | [PDF](https://arxiv.org/abs/2611.36445) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | Uses MLLMs to maintain and revise panoramic world state, with image generation proposing local edits and verification controlling their acceptance. | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | Combines agent-level planning with spatial memory and generated video chunks, using geometric alignment and occlusion-aware history retrieval for world interaction. | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | Hierarchical planning predicts typed regional and tile specifications; fixed procedural generators compile them, while persistent records retain identities, boundary contracts and edits across streaming revisits. | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten connects program-defined simulation backends to a shared real-time renderer and reusable agent playbooks. | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Code Plans, Diffusion Renders: Open-Ended Generative World Modeling (CoDeR)** | CoDeR coordinates executable whitebox world construction with a generative Artist for open-ended visual worlds. | [PDF](https://arxiv.org/abs/2609.26458) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **PAN 2: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning** | Joint conceptual and perceptual world model integrating multimodal reasoning with sensory simulation. | [PDF](https://arxiv.org/abs/2611.38268) |
| `2026` | **Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene** | Builds reusable executable renderers, dynamics, perception and planning programs from supplied domain rules and one practice scene; execution and reconstruction checks refine programs before reuse. | [PDF](https://arxiv.org/abs/2610.19234) |

</details>


<a id="papers-sec-4-4"></a>

#### 4.4 · Authoritative State Ownership

*Trace conflict resolution when executable state and generated observations disagree.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | Multi-agent framework that reconstructs observed robot scenes into resettable physical sandboxes grounded by formal task specifications to rehearse programs, check safety constraints, synchronize poses/physics via fast-slow updates, and promote verified repairs into reusable skills. | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | Policy-in-the-loop agentic 3D scene generation combining difficulty-aware structured scene planning, execution-grounded rollout diagnosis (standard vs. oracle), and constrained local scene editing to improve embodied navigation training efficiency. | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | Training-free framework where a VLM agent decides which scene components to simulate in a physics engine while letting a frozen video model complete unmodeled dynamics (humans, fluids, optics) via two-phase trajectory conditioning. | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis** | Orchestrated coding agents synthesize reusable task-and-motion-planning (TAMP) programs—task models, predicate tests, motion samplers, and trajectory checkers—from language and simulator state to generate demonstrations without further LLM calls. | [PDF](https://arxiv.org/abs/2612.00846) |
| `2026` | **FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation** | Function-Aligned Neural Engine (FANE) for rule-consistent video game simulation, aligning neural interactive video generation with explicit game-rule functions to preserve playable rule consistency. | [PDF](https://arxiv.org/abs/2611.37049) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | Uses a rule-based simulator over a 3D robot model and object points as an explicit proxy for a generative video renderer, and freezes simulated objects under recorded arm motion to test whether video models genuinely follow proxy state. | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **SWAM: State-aware World Action Model for Multi-Agent 3D Environments** | Maintains multi-agent 3D state independently of generated RGB, combining motion priors with learned scene-conditioned corrections before visual synthesis. | [PDF](https://arxiv.org/abs/2611.30042) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState: combines prescribed 6-DoF object-motion interventions with video-generated physical responses whose updated geometry and latents write back into persistent 3D memory. | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **MASS: Multiplayer World Models with Authoritative Shared State** | MASS separates a learned authoritative typed-state updater from view rendering. Its matched comparison uses multiplayer Snake, with additional cross-game and scaling studies. | [PDF](https://arxiv.org/abs/2608.06257) |
| `2026` | **StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation** | Couples explicit game state variables and visual latents via bidirectional joint attention for mechanics-consistent neural game generation. | [PDF](https://arxiv.org/abs/2607.26754) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | Editable multiplayer diffusion game engine reading intermediate denoiser features to predict incremental pose updates across shared levels. | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Agora-2: An Action-Conditioned World Model for Real-Time Multiplayer Environments** | Action-conditioned multiplayer world model maintaining authoritative shared state across simultaneous players. | [PDF](https://agora-2.odyssey.systems/agora-2.pdf) |

</details>

[↑ Back to overview](#contents)

<a id="papers-sec-05"></a>

### Sec 5 · Generative Neural Rendering

*How does world state constrain appearance over time?*

[5.1 Conditioning Interfaces and Geometric Memory](#papers-sec-5-1) · [5.2 Sim-to-Real Training and Real-Time Streaming](#papers-sec-5-2) · [5.3 Proxy Leakage and Cross-Proxy Invariance](#papers-sec-5-3)


<a id="papers-sec-5-1"></a>

#### 5.1 · Conditioning Interfaces and Geometric Memory

*Compare projected proxies, geometric signals, references, and coordinate-indexed appearance memory.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | Multi-agent long-form video generation framework backed by a persistent executable code world: divides conditioning into coarse proxy video (geometry/kinematics), reference images (static appearance), and text (semantics), and deterministically derives parallel vs. sequential shot dependencies from 3D foreground overlap. | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | Represents scene layout and articulated actor motion as an executable 3D program authored by a vision-tool-aided LLM agent and retained across localized edits before neural video rendering; introduces the ComplexMotionIndoors benchmark. | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | Couples a coding agent with a reference-to-video model around a verified editable 3D scene program compiled from 2D floor plans into Depth-UV-Front (DUVF) proxy videos, paired with region-routed reference conditioning and persistent 3D-ID object revisit memory. | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | Reformulates novel-to-film generation as coupled world execution and camera observation: compiles a dynamic world graph of evolving entity states into a unified-timeline 3D simulator producing camera-specific proxy observations for video synthesis, alongside the six-dimension SceneWorldBench persistence benchmark. | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | Agentic world model (JiT-World) where background coding agents author 3D boxes and NPC interaction programs on demand ahead of the user, while a world engine projects occlusion-aware 2D boxes to a 4-step DMD streaming video renderer trained on 2D box tracks from real videos with pose-retrieved past clips. | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes). | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Object Anchor:Scaling Instance-Centric Generative Video Rendering** | Addresses cross-view and revisit appearance drift in proxy-conditioned generative video rendering by attaching a persistent spatial anchor to each object to maintain instance-centric correspondence across motion and camera revisits. | [PDF](https://arxiv.org/abs/2612.14777) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | Controls video generation using compact visual programs in a domain-specific language (DSL) compiled and rasterized into previewable, editable control videos encoding identity, location, motion, timing, stacking order, and camera movement for a LoRA-adapted video diffusion transformer. | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | Spatiotemporal Code World Model (ST-CWM) that drives both robot simulation and video rendering from a single bounded editable task specification so visual synthesis preserves the spatial and temporal events triggering each robot action. | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **CodeV: Taming Video Generation via Agentic Coding** | Hierarchical coding-agent framework that constructs and verifies spatiotemporal 3D clay proxies to tame complex layouts, camera motion, and multi-entity dynamics for downstream video generation. | [PDF](https://arxiv.org/abs/2612.07890) |
| `2026` | **Code-As-Policy Towards Agentic Generative Intelligence (Code-As-Policy Generative)** | Training-free framework in which coding MLLMs compile explicit scene states and state-transition programs to steer downstream generative models. | [PDF](https://arxiv.org/abs/2612.06940) |
| `2026` | **OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry** | Directable video generation framework that routes independently supplied, unaligned foreground and background appearance references directly onto coarse 3D geometry proxies without fragile intermediate keyframe pre-alignment. | [PDF](https://arxiv.org/abs/2612.06925) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | Training-free framework where a VLM agent decides which scene components to simulate in a physics engine while letting a frozen video model complete unmodeled dynamics (humans, fluids, optics) via two-phase trajectory conditioning. | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory** | Driving video world model conditioned on a code-defined blocks world specifying both traffic participants and static scene geometry, paired with instance-level memory that associates cached tokens with specific entities across long rollouts. | [PDF](https://arxiv.org/abs/2612.04169) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | Turns a single real image into action-controllable robot interaction videos by simulating task-relevant objects in a physics engine and rendering them with a foundation video model grounded by 3D anchors, entity-centric memory, and cross-view attention. | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **ProxyCam: Extreme-View Video Reshooting with Proxy Representation** | Uses an MLLM to construct coarse animated 3D-primitive proxies from source video and renders source/target proxy trajectories to LoRA-condition a video model for extreme-viewpoint video reshooting and controlled completion of revealed regions. | [PDF](https://arxiv.org/abs/2612.00794) |
| `2026` | **Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds** | Builds persistent video worlds anchored on explicit geometric scaffolds prior to pixel synthesis. | [PDF](https://arxiv.org/abs/2612.07009) |
| `2026` | **Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds** | Geometry-aware 3D memory architecture preserving appearance and layout when revisiting generated worlds. | [PDF](https://arxiv.org/abs/2612.06631) |
| `2026` | **MemCWM: Memory for Revisits in Code World Models** | Adds persistent revisit memory tailored to Code World Models to preserve visual consistency across repeated camera views. | [PDF](https://arxiv.org/abs/2612.06486) |
| `2026` | **Nostos: Towards Place Permanence in Interactive World Generation** | Targets long-horizon place permanence in interactive world generation via geometric memory anchoring. | [PDF](https://arxiv.org/abs/2612.04759) |
| `2026` | **UnboundRun: Real-Time Endless Parkour Worlds with 3D Visibility-Guided Memory** | Real-time endless parkour world generation backed by 3D visibility-guided spatial memory. | [PDF](https://arxiv.org/abs/2612.02942) |
| `2026` | **Mundo: Towards Customizable World Models** | Images are reconstructed into an editable 3D proxy. A scene program specifies objects and physical parameters; scripts and usually MuJoCo evolve state. Proxy frames condition a video renderer together with context views. | [PDF](https://arxiv.org/abs/2611.37932) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | Aligns persistent appearance memory with code-world geometry using normal and instance maps, world/camera memory and instance-specific attention caches; introduces CodeMemBench. | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **Apollo World: Building Driveable Worlds at Scale** | Separates goal-conditioned traffic-agent evolution from causal multi-view camera and LiDAR generation, using structured scene conditions for driving world simulation. | [PDF](https://arxiv.org/abs/2611.36445) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | An explicit traffic simulator projects HD maps and 3D boxes to seven cameras, while a causal diffusion renderer synthesizes surround video through staged distillation. | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **MaLiang: Painting Playable Game Worlds from Numbers** | Conditions a video diffusion transformer directly on a per-pixel integer Numerical Canvas (scene, characters, body parts, effects) via a 9.4M class-pooling encoder—bypassing proxy video rendering and streaming at 22 FPS on one GPU while reflecting live game-rule edits. | [PDF](https://arxiv.org/abs/2611.35782) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | A few-step causal video renderer that stores generated appearance features directly on object mesh surfaces and retrieves them via rasterization on revisit, transferring zero-shot to coding-agent worlds at 720p 40 FPS. | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Eidetic Code World Model (Paintress)** | Couples an executable geometric proxy with an independently parameterized 3D Gaussian appearance memory (separating confidence-gated writing from refined reading) to retain generated visual appearance across camera revisits, paired with the Expedition-33 benchmark. | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds** | Autoregressive video diffusion renderer with dynamic-context learning, recurrent history compression and cross-representation flow alignment for sustained rendering from game-engine proxies. | [PDF](https://arxiv.org/abs/2611.25838) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 develops Invoker-Render and ProForcing for bidirectional and four-step streaming code-conditioned rendering; its main contribution should be separated from upstream program authoring. | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models** | Renders two players’ views jointly from a shared programmable 3D proxy and RGB references. Synchronized GTA V observations test whether characters retain their appearance across viewpoints. | [PDF](https://arxiv.org/abs/2611.15602) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering (Navigation CWM)** | Decouples semantic path planning in executable code from conditional visual rendering for interactive navigation. | [PDF](https://arxiv.org/abs/2611.41729) |
| `2026` | **Ref-Renderer: Beyond Geometric Proxies for Appearance-Aware Video Worlds** | Moves beyond plain geometric proxies to appearance-aware conditional neural rendering for video worlds. | [PDF](https://arxiv.org/abs/2611.41277) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | A generative renderer maps upstream reference video, a target first frame and a prompt to enhanced video. The upstream program maintains state and rules. Released tooling also includes a prompt-to-playable-game skill and workbench. | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark** | Renders agent-built game blockouts into entity-consistent video while preserving layout, camera, entity timing, and count changes. | [PDF](https://arxiv.org/abs/2610.31466) |
| `2026` | **NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering** | Conditions video diffusion on G-buffers and adapts synthetic supervision to real imagery in two training stages for controllable sim-to-real rendering. | [PDF](https://arxiv.org/abs/2610.29200) |
| `2026` | **SolarRenderer: Few-Step Generative Reference Rendering** | Adapts a frozen video backbone with control and acceleration LoRAs to turn aligned structural video into detailed video, including streaming generation. | [PDF](https://arxiv.org/abs/2610.28630) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Holo4D: Holistic 4D Reconstruction as Geometric Control for Video Diffusion** | Uses holistic 4D scene reconstruction as dense geometric conditioning for controllable video diffusion. | [PDF](https://arxiv.org/abs/2610.25276) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | Shares an explicit reconstructed 3D map across driving agents, conditions video with geometric control maps, and progressively updates memory from selected rollout keyframes. | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie combines persistent game-engine state and rules with a whitebox-conditioned interactive neural renderer. | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **Code World Model: Coding Agent as World Brain** | Code World Model separates a coding world brain from a visual world engine through executable proxy representations. | [PDF](https://arxiv.org/abs/2608.25927) |
| `2026` | **Marionette: Predicting World States, Rendering Geometry, Painting Appearance** | Predicts articulated 3D world states, converts them to geometry with a parameter-free graphics bridge, and delegates appearance to a video renderer. | [PDF](https://arxiv.org/abs/2608.14530) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | Offline Code-as-CoT pipeline: coding agent synthesizes Blender simulation drafts up front for bidirectional video diffusion rather than interactive step-by-step action response. | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | Conditions video trajectory re-rendering on compressed 3D scene latents from large 4D reconstruction models to avoid propagating explicit point-cloud noise. | [PDF](https://arxiv.org/abs/2601.14674) |
| `2026` | **VerseCrafter: Dynamic Realistic Video World Model with 4D Geometric Control** | Uses 4D Gaussian geometric control maps to steer camera and multi-object motion in video diffusion. | [PDF](https://arxiv.org/abs/2601.05138) |
| `2025` | **Spatia: Video Generation with Updatable Spatial Memory** | Maintains an updatable 3D spatial point-cloud memory from generated frames and retrieves camera-aligned views to condition long-horizon video generation. | [PDF](https://arxiv.org/abs/2512.15716) |
| `2025` | **FrameDiffuser: G-Buffer-Conditioned Diffusion for Neural Forward Frame Rendering** | G-buffer-conditioned diffusion renderer translating deterministic engine passes into neural forward frames. | [PDF](https://arxiv.org/abs/2512.16670) |
| `2025` | **WorldMem: Long-term Consistent World Simulation with Memory** | Retrieves memory frames using pose and timestamp states to improve revisits and long-term scene consistency; stored visual history is distinct from executable world rules. | [PDF](https://arxiv.org/abs/2504.12369) |
| `2025` | **PhysGen3D: Crafting a Miniature Interactive World from a Single Image** | Crafts miniature interactive 3D scenes from a single image and renders deformed meshes through Mitsuba3 PBR compositing. | [PDF](https://arxiv.org/abs/2503.20746) |
| `2025` | **GEN3C: 3D-Informed World-Consistent Video Generation with Precise Camera Control** | Uses an explicit 3D point-cloud cache rendered from depth to enforce precise camera control and multi-view consistency in video diffusion. | [PDF](https://arxiv.org/abs/2503.03751) |
| `2025` | **Cosmos-Transfer1: Conditional World Generation with Adaptive Multimodal Control** | Adaptive multimodal conditional world generator translating structural control maps into photorealistic video. | [PDF](https://arxiv.org/abs/2503.14492) |
| `2025` | **CineMaster: A 3D-Aware and Controllable Framework for Cinematic Text-to-Video Generation** | 3D-aware bounding-box and camera-pose conditioning framework for controllable text-to-video generation. | [PDF](https://arxiv.org/abs/2502.08639) |
| `2025` | **MotionCanvas: Cinematic Shot Design with Controllable Image-to-Video Generation** | Disentangles 3D-aware object bounding-box trajectories and camera shot design for controllable image-to-video synthesis. | [PDF](https://arxiv.org/abs/2502.04299) |
| `2025` | **DiffusionRenderer: Neural Inverse and Forward Rendering with Video Diffusion Models** | Unified video diffusion framework for neural inverse and forward rendering from scene buffers. | [PDF](https://arxiv.org/abs/2501.18590) |
| `2025` | **Diffusion as Shader: 3D-aware Video Diffusion for Versatile Video Generation Control** | 3D-aware video diffusion treating 3D tracking buffers as controllable neural shading signals. | [PDF](https://arxiv.org/abs/2501.03847) |
| `2024` | **Motion Prompting: Controlling Video Generation with Motion Trajectories** | Controls bidirectional video generation with sparse or dense 2D point-track trajectories specified prior to sampling. | [PDF](https://arxiv.org/abs/2412.02700) |
| `2024` | **GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning** | Offline precursor: GPT writes Blender physics scripts to pre-render depth and edge sequences that guide single-clip text-to-video diffusion. | [PDF](https://openaccess.thecvf.com/content/CVPR2024W/CVPM/html/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.html) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Matrix-Game 3.5: Enhancing Real-Time Streaming Interactive World Models with Patch Memory** | Real-time streaming interactive video world model augmented with patch-level memory. | [PDF](https://arxiv.org/abs/2608.29910) |

</details>


<a id="papers-sec-5-2"></a>

#### 5.2 · Sim-to-Real Training and Real-Time Streaming

*Compare data pairing, adaptation, causal sampling, latency, and memory budgets.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds** | Reconstruction-native world model unifying panoramic initialization, semantic reasoning, exploratory navigation, geometric-memory view expansion, and outlier-corrected 3D Gaussian Splatting for persistent real-time navigable 3D worlds. | [PDF](https://arxiv.org/abs/2612.27264) |
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | Stores captured scenes as an editable analytic Gaussian proxy plus compact scene tokens so one-step neural refinement delivers 43 FPS real-time interactive camera changes, moment revisits, and proxy-driven object editing. | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | Agent harness for self-evolving code-to-world models: starting from a single reference image, coding agents author an executable world with validated task proxies and iteratively train a lightweight world-specific video diffusion adapter by reviewing and repairing generated proxy-video pairs. | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | Agentic world model (JiT-World) where background coding agents author 3D boxes and NPC interaction programs on demand ahead of the user, while a world engine projects occlusion-aware 2D boxes to a 4-step DMD streaming video renderer trained on 2D box tracks from real videos with pose-retrieved past clips. | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation** | Controls video generation using compact visual programs in a domain-specific language (DSL) compiled and rasterized into previewable, editable control videos encoding identity, location, motion, timing, stacking order, and camera movement for a LoRA-adapted video diffusion transformer. | [PDF](https://arxiv.org/abs/2612.13678) |
| `2026` | **WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling** | Multi-modal, multi-fidelity dataset specifically built for proxy-conditioned world-model rendering and geometry memory. | [PDF](https://arxiv.org/abs/2612.11702) |
| `2026` | **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** | An explicit traffic simulator projects HD maps and 3D boxes to seven cameras, while a causal diffusion renderer synthesizes surround video through staged distillation. | [PDF](https://arxiv.org/abs/2611.36334) |
| `2026` | **MaLiang: Painting Playable Game Worlds from Numbers** | Conditions a video diffusion transformer directly on a per-pixel integer Numerical Canvas (scene, characters, body parts, effects) via a 9.4M class-pooling encoder—bypassing proxy video rendering and streaming at 22 FPS on one GPU while reflecting live game-rule edits. | [PDF](https://arxiv.org/abs/2611.35782) |
| `2026` | **DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering** | Couples coding agents with generative rendering to synthesize photorealistic robot demonstrations: agents build real-to-proxy video pairs to train a renderer and write executable simulator interaction programs whose proxy videos are translated into realistic observations. | [PDF](https://arxiv.org/abs/2611.34671) |
| `2026` | **PlayRender: Streaming Neural Rendering for Interactive Worlds** | Streaming neural renderer sitting behind a game engine that rasterizes untextured 3D proxies—leaving motion and character contacts strictly to the engine while synthesizing game-quality video as the simulation unfolds. | [PDF](https://arxiv.org/abs/2611.38025) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | A few-step causal video renderer that stores generated appearance features directly on object mesh surfaces and retrieves them via rasterization on revisit, transferring zero-shot to coding-agent worlds at 720p 40 FPS. | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | An executable engine resolves player actions under world rules and emits proxy video to a block-causal streaming renderer synchronized with simulation updates. | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 develops Invoker-Render and ProForcing for bidirectional and four-step streaming code-conditioned rendering; its main contribution should be separated from upstream program authoring. | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | A generative renderer maps upstream reference video, a target first frame and a prompt to enhanced video. The upstream program maintains state and rules. Released tooling also includes a prompt-to-playable-game skill and workbench. | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering** | Conditions video diffusion on G-buffers and adapts synthetic supervision to real imagery in two training stages for controllable sim-to-real rendering. | [PDF](https://arxiv.org/abs/2610.29200) |
| `2026` | **SolarRenderer: Few-Step Generative Reference Rendering** | Adapts a frozen video backbone with control and acceleration LoRAs to turn aligned structural video into detailed video, including streaming generation. | [PDF](https://arxiv.org/abs/2610.28630) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | A three.js game engine maintains maps, rules and state, advancing on player inputs. Semantic frames connect it to a streaming MiniMax-H3 renderer. The demonstrated system separates executable simulation from generated appearance. | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Learns proxy-conditioned world generation from posed RGBD videos via cross-modal flow matching and introduces ProxyBench to evaluate structural adherence across scenes and motions. | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie combines persistent game-engine state and rules with a whitebox-conditioned interactive neural renderer. | [PDF](https://arxiv.org/abs/2608.27168) |
| `2026` | **VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System** | Offline Code-as-CoT pipeline: coding agent synthesizes Blender simulation drafts up front for bidirectional video diffusion rather than interactive step-by-step action response. | [PDF](https://arxiv.org/abs/2607.27380) |
| `2026` | **Generative World Renderer at the Speed of Play (AlayaRenderer-Flash)** | Distills a G-buffer and prompt-conditioned generative world renderer into a few-step autoregressive streaming model running at over 30 FPS when paired with a physics engine. | [PDF](https://arxiv.org/abs/2607.18703) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | Combines causal video world modeling with interactive controls and an agent harness for longer world exploration; the video generator remains distinct from an executable scene program. | [PDF](https://arxiv.org/abs/2607.07534) |
| `2026` | **Physical Simulator In-the-Loop Video Generation (PSIVG)** | Physical simulator in-the-loop video generation coupling physics stepping directly with neural rendering. | [PDF](https://arxiv.org/abs/2603.06408) |
| `2025` | **MotionStream: Real-Time Video Generation with Interactive Motion Controls** | Real-time causal streaming video generator conditioned on live interactive 2D motion trajectories (temporal availability contrast). | [PDF](https://arxiv.org/abs/2511.01266) |
| `2025` | **Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion** | Trains autoregressive video diffusion on its own generated history with KV-cached rollouts and video-level supervision to reduce the train–test context gap. | [PDF](https://arxiv.org/abs/2506.08009) |
| `2025` | **Frame Context Packing and Drift Prevention in Next-Frame-Prediction Video Diffusion Models (FramePack)** | Packs long frame histories into a bounded context budget and studies drift prevention in next-frame video diffusion; a generation component rather than a complete executable world model. | [PDF](https://arxiv.org/abs/2504.12626) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **RoboForcing: Streaming Action-Conditioned World Models across Embodiments** | Streaming action-conditioned MoE video world model (30B total / 2.9B active) trained on 7,227 hours of human and robot videos via projected 2D hand/gripper trajectories and 4-step block-causal consistency distillation. | [PDF](https://arxiv.org/abs/2612.28590) |
| `2026` | **Streaming Code World Model (Streaming CWM)** | A causal streaming CWM implementation: a 0.71-second video chunk takes 5.1 seconds on one H200 in the reported setup. Streaming here does not imply real-time interaction. | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |
| `2025` | **WorldPlay: Towards Long-Term Geometric Consistency for Real-Time Interactive World Modeling** | Real-time interactive world model enforcing long-term geometric consistency across causal rollouts. | [PDF](https://arxiv.org/abs/2512.14614) |
| `2025` | **Memory Forcing: Spatio-Temporal Memory for Long-Horizon Interactive Video Generation** | Spatio-temporal memory forcing objective mitigating long-horizon drift in interactive video world models. | [PDF](https://arxiv.org/abs/2510.03198) |
| `2024` | **From Slow Bidirectional to Fast Autoregressive Video Diffusion Models (CausVid)** | Distills bidirectional video diffusion teachers into fast causal autoregressive streaming generators. | [PDF](https://arxiv.org/abs/2412.07772) |
| `2024` | **Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion** | Unifies next-token autoregressive prediction with full-sequence diffusion via per-frame noise levels. | [PDF](https://arxiv.org/abs/2407.01392) |

</details>


<a id="papers-sec-5-3"></a>

#### 5.3 · Proxy Leakage and Cross-Proxy Invariance

*Separate structure and motion adherence from unwanted proxy appearance transfer.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Object Anchor:Scaling Instance-Centric Generative Video Rendering** | Addresses cross-view and revisit appearance drift in proxy-conditioned generative video rendering by attaching a persistent spatial anchor to each object to maintain instance-centric correspondence across motion and camera revisits. | [PDF](https://arxiv.org/abs/2612.14777) |
| `2026` | **OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry** | Directable video generation framework that routes independently supplied, unaligned foreground and background appearance references directly onto coarse 3D geometry proxies without fragile intermediate keyframe pre-alignment. | [PDF](https://arxiv.org/abs/2612.06925) |
| `2026` | **InterPlay: Bridging Physical Simulation and Flexible Video Generation** | Training-free framework where a VLM agent decides which scene components to simulate in a physics engine while letting a frozen video model complete unmodeled dynamics (humans, fluids, optics) via two-phase trajectory conditioning. | [PDF](https://arxiv.org/abs/2612.05419) |
| `2026` | **Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics (PhysVideo)** | Simulate-render-measure video generation agent that verifies both the executable simulation program and whether tracked motion in the rendered video matches the simulated trajectory, cutting generator calls while outperforming learned judges. | [PDF](https://arxiv.org/abs/2612.03471) |
| `2026` | **WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image** | Turns a single real image into action-controllable robot interaction videos by simulating task-relevant objects in a physics engine and rendering them with a foundation video model grounded by 3D anchors, entity-centric memory, and cross-view attention. | [PDF](https://arxiv.org/abs/2612.00969) |
| `2026` | **ProxyCam: Extreme-View Video Reshooting with Proxy Representation** | Uses an MLLM to construct coarse animated 3D-primitive proxies from source video and renders source/target proxy trajectories to LoRA-condition a video model for extreme-viewpoint video reshooting and controlled completion of revealed regions. | [PDF](https://arxiv.org/abs/2612.00794) |
| `2026` | **ClayBench: Evaluating Text-to-Clay-to-Video Generation** | Benchmarks the two-stage Text-to-Clay-to-Video (T2C + C2V) code-then-paint pipeline, separating upstream coding-agent 3D clay layout authoring failures from downstream clay-to-video rendering failures. | [PDF](https://arxiv.org/abs/2611.40848) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | Benchmarks proxy-guided video generation across 312 cases (60 scenes) on three interacting requirements—preserving proxy structure, completing missing details/fixing proxy artifacts, and binding text/image/audio conditions—revealing trade-offs between proxy detail and completion. | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | Uses a rule-based simulator over a 3D robot model and object points as an explicit proxy for a generative video renderer, and freezes simulated objects under recorded arm motion to test whether video models genuinely follow proxy state. | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **Coda-DaVinci: Reimagining Video Generation with Code2Video** | Coda-DaVinci studies proxy granularity, physics and prompting, then uses a task-adaptive multi-agent harness to select generation routes and refine executable scene proxies. | [PDF](https://arxiv.org/abs/2611.26595) |
| `2026` | **ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds** | Autoregressive video diffusion renderer with dynamic-context learning, recurrent history compression and cross-representation flow alignment for sustained rendering from game-engine proxies. | [PDF](https://arxiv.org/abs/2611.25838) |
| `2026` | **Code World Model 2.0: Towards Infinite Controllable Video Generation (Invoker-Render)** | CWM 2.0 develops Invoker-Render and ProForcing for bidirectional and four-step streaming code-conditioned rendering; its main contribution should be separated from upstream program authoring. | [PDF](https://arxiv.org/abs/2611.22925) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Learns proxy-conditioned world generation from posed RGBD videos via cross-modal flow matching and introduces ProxyBench to evaluate structural adherence across scenes and motions. | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **WorldDraft: If Code Builds the World, Can Video Models Just Render It?** | Across 432 paired cases from 48 executable 4D world families, varies proxy detail and appearance cues while holding dynamics fixed. Scores motion and camera preservation separately from target appearance. | [PDF](https://arxiv.org/abs/2611.16217) |
| `2026` | **RenderBench: Benchmarking Render-to-Real Video Transfer with Reconstructed Digital Twins** | Pairs reconstructed editable 3D digital twins and proxy renders with real target videos across static and dynamic scenes to benchmark render-to-real structural and appearance fidelity. | [PDF](https://arxiv.org/abs/2610.08684) |
| `2026` | **PROWBench: Do Video Models Render What the Program Specifies?** | PROWBench compares rendered video events with executable program specifications and event logs. | [PDF](https://arxiv.org/abs/2610.02205) |
| `2026` | **LaVR: Scene Latent Conditioned Generative Video Trajectory Re-Rendering using Large 4D Reconstruction Models** | Conditions video trajectory re-rendering on compressed 3D scene latents from large 4D reconstruction models to avoid propagating explicit point-cloud noise. | [PDF](https://arxiv.org/abs/2601.14674) |
| `2024` | **PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation** | Simulates 2D rigid-body dynamics from a single image to warp silhouettes before diffusion video refinement. | [PDF](https://arxiv.org/abs/2409.18964) |

</details>

[↑ Back to overview](#contents)

<a id="papers-sec-06"></a>

### Sec 6 · Closing the Loop

*What can observations and live edits change in a running world?*

[6.1 Observation Feedback and Writeback Gating](#papers-sec-6-1) · [6.2 World Editing and Save-Load Consistency](#papers-sec-6-2) · [6.3 Live Steering and Two-Timescale Execution](#papers-sec-6-3)


<a id="papers-sec-6-1"></a>

#### 6.1 · Observation Feedback and Writeback Gating

*Separate world-state writeback, appearance-memory writes, and development-time revision.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | Agent harness for self-evolving code-to-world models: starting from a single reference image, coding agents author an executable world with validated task proxies and iteratively train a lightweight world-specific video diffusion adapter by reviewing and repairing generated proxy-video pairs. | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | Multi-agent framework that reconstructs observed robot scenes into resettable physical sandboxes grounded by formal task specifications to rehearse programs, check safety constraints, synchronize poses/physics via fast-slow updates, and promote verified repairs into reusable skills. | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents** | Agentic code-execution gym for classical mechanics where models write Python physics simulations verified automatically against closed-form physical laws without human labels, enabling verifier-filtered rollouts to train a 7B coder matching frontier models. | [PDF](https://arxiv.org/abs/2612.23406) |
| `2026` | **EvolveWM: Sustaining Continuous World State Evolution in World Models** | Separates explicit world state evolution from visual generation via an executable world program that advances entity states with world time even during observation interruptions, bridging evolved states as proxy conditions to a frozen video generator with a dual-level program/observation verifier. | [PDF](https://arxiv.org/abs/2612.20739) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | Grounds written procedural guides into verified executable simulation environments (PhysHow-Studio, 500 environments) where coding agents author scenes, safety-constrained subgoals, and physical interaction rules until passing automated physical fail-to-pass checks. | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery** | Converts monocular real videos into physically grounded executable simulations via agentic algorithm discovery that jointly estimates geometry, object poses, camera parameters, and latent physical properties across diverse scenes. | [PDF](https://arxiv.org/abs/2612.16566) |
| `2026` | **Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning** | Reconstructs a shared 3D world of scene geometry, human motion, and cameras from edited multi-shot films by pairing a VLM-authored programmable world with object-identity and setting-direction geometric constraints, point-cloud alignment, and video inpainting. | [PDF](https://arxiv.org/abs/2612.16144) |
| `2026` | **SimNet++: From Real Captures to Physically Interactive Worlds** | Reconstructs all 1,006 ScanNet++ real-world multi-view captures into physically interactive editable part-based scene programs (objects, parts, joints, physical properties) via orchestrated MLLM agents with part-aware geometric alignment and observation-grounded physical refinement. | [PDF](https://arxiv.org/abs/2612.13621) |
| `2026` | **Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics (PhysVideo)** | Simulate-render-measure video generation agent that verifies both the executable simulation program and whether tracked motion in the rendered video matches the simulated trajectory, cutting generator calls while outperforming learned judges. | [PDF](https://arxiv.org/abs/2612.03471) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | Program-level 4D state verifier for code-to-video generation that executes each 3D scene program to check object and camera spatiotemporal constraints invisible to 2D VLM judges, driving rejection-sampling fine-tuning and verifier-gated harness evolution. | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R)** | A few-step causal video renderer that stores generated appearance features directly on object mesh surfaces and retrieves them via rasterization on revisit, transferring zero-shot to coding-agent worlds at 720p 40 FPS. | [PDF](https://arxiv.org/abs/2611.32445) |
| `2026` | **Eidetic Code World Model (Paintress)** | Couples an executable geometric proxy with an independently parameterized 3D Gaussian appearance memory (separating confidence-gated writing from refined reading) to retain generated visual appearance across camera revisits, paired with the Expedition-33 benchmark. | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | Uses MLLMs to maintain and revise panoramic world state, with image generation proposing local edits and verification controlling their acceptance. | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **AgiWorld: An Agentic Video World Model for Building Persistent Worlds** | Combines agent-level planning with spatial memory and generated video chunks, using geometric alignment and occlusion-aware history retrieval for world interaction. | [PDF](https://arxiv.org/abs/2611.02341) |
| `2026` | **Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models** | Pursues recursive self-improvement for real-to-sim Code World Models using closed-loop execution feedback. | [PDF](https://arxiv.org/abs/2611.40749) |
| `2026` | **GSExplorer: Interactive World Generation with a Persistent 3DGS World State** | Interactive world generation backed by a persistent 3D Gaussian Splatting world state. | [PDF](https://arxiv.org/abs/2611.01543) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **UniState: Unifying Memory and Intervention for Controllable World Simulation** | UniState: combines prescribed 6-DoF object-motion interventions with video-generated physical responses whose updated geometry and latents write back into persistent 3D memory. | [PDF](https://arxiv.org/abs/2610.25414) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** | Shares an explicit reconstructed 3D map across driving agents, conditions video with geometric control maps, and progressively updates memory from selected rollout keyframes. | [PDF](https://arxiv.org/abs/2610.07031) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **RealSimLoop: Online Real-to-Sim Adaptation via Differentiable Reduced-Order Simulation with Vision Feedback** | Online real-to-sim adaptation that backpropagates vision feedback into differentiable reduced-order simulators. | [PDF](https://arxiv.org/abs/2609.09828) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Any Time, Any Space: A World-State-Centric Framework for Agentic Video Generation (ATAS)** | Compiles screenplay shots with spatial and event-time references, retrieves registered scene and event memories, and admits generated observations into memory only after checks. | [PDF](https://arxiv.org/abs/2610.20571) |
| `2026` | **Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning** | Code as Worlds discovers executable physical representations through propose, instantiate, execute, render, and verify loops. | [PDF](https://arxiv.org/abs/2608.27549) |

</details>


<a id="papers-sec-6-2"></a>

#### 6.2 · World Editing and Save-Load Consistency

*Compare edit scope, preservation of unaffected state, and serialization.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **NanoRelive: Interactive Video Replay in Real Time** | Stores captured scenes as an editable analytic Gaussian proxy plus compact scene tokens so one-step neural refinement delivers 43 FPS real-time interactive camera changes, moment revisits, and proxy-driven object editing. | [PDF](https://arxiv.org/abs/2612.27224) |
| `2026` | **Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness (CEVR)** | Explores code as an executable visual representation (CEVR) via an Image-to-Code-to-Image coding-agent harness that builds and verifies explicit objects, lights, and cameras in structured scene programs to bridge the photorealism gap. | [PDF](https://arxiv.org/abs/2612.27210) |
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | Represents scene layout and articulated actor motion as an executable 3D program authored by a vision-tool-aided LLM agent and retained across localized edits before neural video rendering; introduces the ComplexMotionIndoors benchmark. | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans** | Couples a coding agent with a reference-to-video model around a verified editable 3D scene program compiled from 2D floor plans into Depth-UV-Front (DUVF) proxy videos, paired with region-routed reference conditioning and persistent 3D-ID object revisit memory. | [PDF](https://arxiv.org/abs/2612.24569) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes). | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds** | Programmable driving world model grounding both the streets and dynamic traffic of Seoul by coupling an LLM agent that compiles what-if requests into traffic/signal simulation with street-grounded generative video rendering. | [PDF](https://arxiv.org/abs/2612.11222) |
| `2026` | **ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies** | Task-agnostic video editing framework that reconstructs edit-local executable 3D proxies to specify targeted geometric and motion edits before rendering consistent edited videos. | [PDF](https://arxiv.org/abs/2612.10888) |
| `2026` | **From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)** | Spatiotemporal Code World Model (ST-CWM) that drives both robot simulation and video rendering from a single bounded editable task specification so visual synthesis preserves the spatial and temporal events triggering each robot action. | [PDF](https://arxiv.org/abs/2612.10326) |
| `2026` | **PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation** | Policy-in-the-loop agentic 3D scene generation combining difficulty-aware structured scene planning, execution-grounded rollout diagnosis (standard vs. oracle), and constrained local scene editing to improve embodied navigation training efficiency. | [PDF](https://arxiv.org/abs/2612.10313) |
| `2026` | **EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining** | Enables reproducible editing of infinite diffusion worlds without retraining via structured edit histories. | [PDF](https://arxiv.org/abs/2612.05581) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **WM^MLLM: Turning MLLMs into World Models** | Uses MLLMs to maintain and revise panoramic world state, with image generation proposing local edits and verification controlling their acceptance. | [PDF](https://arxiv.org/abs/2611.24193) |
| `2026` | **BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs** | Trains open-weight MLLM agents to edit explicit 3D scenes via Blender Python code inside an isolated deterministic sandbox with structured state export and multi-turn RL rewards. | [PDF](https://arxiv.org/abs/2611.10768) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **WorldStream: Streaming Interactive 3D Worlds with Hierarchical Planning and Persistent State** | Hierarchical planning predicts typed regional and tile specifications; fixed procedural generators compile them, while persistent records retain identities, boundary contracts and edits across streaming revisits. | [PDF](https://arxiv.org/abs/2610.28827) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **CityCode: Building Agent-Operable 3D Cities from Sparse Aerial Observations** | Builds agent-operable, parameterized 3D cities from one aerial image per region, kept as persistent code-based state with entity identities and versioned, validated updates. | [PDF](https://arxiv.org/abs/2610.18342) |
| `2026` | **World Editing: Intervening on Executable Worlds at Increasing Depth (World Editing / IGMWorld)** | Edits executable worlds at appearance, entity and rule levels, with IGMWorld/IGMBench testing whether interventions achieve requested behavior and preserve unrelated behavior. | [PDF](https://arxiv.org/abs/2610.02331) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **SceneCode: Executable World Programs for Editable Indoor Scenes with Articulated Objects** | SceneCode builds editable indoor world programs with articulated objects, simulation exports, and persistent scene organization. | [PDF](https://arxiv.org/abs/2605.19587) |
| `2026` | **HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds** | Combines panorama generation, trajectory planning, memory-based view expansion and 3D composition; reconstructs multi-view inputs and supports interactive 3DGS rendering through WorldLens. | [PDF](https://arxiv.org/abs/2604.14268) |
| `2026` | **MultiGen: Level-Design for Editable Multiplayer Worlds in Diffusion Game Engines** | Editable multiplayer diffusion game engine reading intermediate denoiser features to predict incremental pose updates across shared levels. | [PDF](https://arxiv.org/abs/2603.06679) |
| `2026` | **Beyond Pixel Histories: World Models with Persistent 3D State** | persistent-3D neural world model predicting voxel world-frame updates conditioned on actions and past pixel latents beyond short frame histories. | [PDF](https://arxiv.org/abs/2603.03482) |
| `2025` | **Marble: A Multimodal World Model** | Official release describes multimodal 3D world generation, editing and expansion, with exportable Gaussian splats and meshes; these assets do not imply an executable dynamics model. | [Project](https://worldlabs.ai/blog/marble-world-model) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing** | Benchmarks instruction-guided edits to Blender programs and uses render-based checklists to expose geometric-foresight failures. | [PDF](https://arxiv.org/abs/2610.38231) |
| `2026` | **Code4Scene: Benchmarking Coding Agents for Constructing and Editing 3D Scenes** | Evaluates coding agents on 170 Unreal Engine 3D scene construction and state-preserving editing tasks by inspecting engine-native scene fulfillment, integrity and static physical validity. | [PDF](https://arxiv.org/abs/2609.36777) |

</details>


<a id="papers-sec-6-3"></a>

#### 6.3 · Live Steering and Two-Timescale Execution

*Reported live systems; streaming alone does not establish real-time interaction.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **COMET: Compositional Memory for Temporally Consistent World Models** | Constructs compositional spatial memories from historical observations and predicts target-view memories injected via memory attention into a DiT backbone to preserve local detail and global consistency across long-horizon revisits. | [PDF](https://arxiv.org/abs/2612.28018) |
| `2026` | **AuraWorld: An Agent Harness for Self-Evolving Code to World** | Agent harness for self-evolving code-to-world models: starting from a single reference image, coding agents author an executable world with validated task proxies and iteratively train a lightweight world-specific video diffusion adapter by reviewing and repairing generated proxy-video pairs. | [PDF](https://arxiv.org/abs/2612.26709) |
| `2026` | **WorldMax: Agentic Long Video Generation from a Code World** | Multi-agent long-form video generation framework backed by a persistent executable code world: divides conditioning into coarse proxy video (geometry/kinematics), reference images (static appearance), and text (semantics), and deterministically derives parallel vs. sequential shot dependencies from 3D foreground overlap. | [PDF](https://arxiv.org/abs/2612.25832) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go (JiT-World)** | Agentic world model (JiT-World) where background coding agents author 3D boxes and NPC interaction programs on demand ahead of the user, while a world engine projects occlusion-aware 2D boxes to a 4-step DMD streaming video renderer trained on 2D box tracks from real videos with pose-retrieved past clips. | [PDF](https://arxiv.org/abs/2612.22951) |
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | Agentic driving world model coupling VLM subagents, a traffic execution layer, and a controllable multi-view video generator inside an inner closed-loop interaction cycle and an outer experience-guided scenario-refinement loop; introduces the 90-scenario Waymo-grounded DriveVerse Benchmark. | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **CS:WM: A Coactive Code World Model for Multi-Agent Environments** | Factorized Coactive Code World Model for multi-agent environments that separates executable multi-agent dynamics from per-observer visual synthesis to preserve causal consistency under concurrent actions and partial observability. | [PDF](https://arxiv.org/abs/2612.08155) |
| `2026` | **WorldScape 3.0: Reality-Grounded Agentic World Models for Open-Ended Interaction** | Reality-grounded agentic world model supporting open-ended interaction and grounded state evolution. | [PDF](https://arxiv.org/abs/2612.15307) |
| `2026` | **Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming** | Real-time interactive world model uniting live video generation, editing, and code-driven gaming. | [PDF](https://arxiv.org/abs/2612.05429) |
| `2026` | **FastCWM: Streaming Code World Models That Learn from Their Own Renders** | Streaming Code World Model that distills render-feedback repairs to enable restart-free live steering at chunk boundaries. | [PDF](https://arxiv.org/abs/2612.01144) |
| `2026` | **VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation** | Program-level 4D state verifier for code-to-video generation that executes each 3D scene program to check object and camera spatiotemporal constraints invisible to 2D VLM judges, driving rejection-sampling fine-tuning and verifier-gated harness evolution. | [PDF](https://arxiv.org/abs/2611.38151) |
| `2026` | **Zing-1.0: A Playable World System Built on Controllable Rendering** | An executable engine resolves player actions under world rules and emits proxy video to a block-causal streaming renderer synchronized with simulation updates. | [PDF](https://arxiv.org/abs/2611.27336) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models** | A game engine computes event timing, outcomes and camera state. A video model renders the interaction, allowing the same mechanic to take different visual forms. | [PDF](https://arxiv.org/abs/2611.19247) |
| `2026` | **PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State** | explicit-state neural world model: learns to update a 3D occupancy grid and tracked entities with a neural network in real time while ray-casting depth/semantic maps to a diffusion renderer. | [PDF](https://arxiv.org/abs/2611.07867) |
| `2026` | **EdenLive: Real-Time Generative Rendering from Any Visual Reference** | A generative renderer maps upstream reference video, a target first frame and a prompt to enhanced video. The upstream program maintains state and rules. Released tooling also includes a prompt-to-playable-game skill and workbench. | [Project](https://github.com/VAST-AI-Research/EdenLive) |
| `2026` | **Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds** | A coding agent turns player requests into executable game rules; an engine owns persistent state, while a causal video model renders detailed views from low-poly proxies. | [PDF](https://arxiv.org/abs/2610.27999) |
| `2026` | **Mallea: Building, Steering, and Memorizing Worlds with Coding Agent** | A coding agent jointly builds object structures and rules, supports runtime edits preserving unaffected state, and combines executed state with object texture memory for rendering. | [PDF](https://arxiv.org/abs/2610.21283) |
| `2026` | **StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render** | A three.js game engine maintains maps, rules and state, advancing on player inputs. Semantic frames connect it to a streaming MiniMax-H3 renderer. The demonstrated system separates executable simulation from generated appearance. | [Project](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) |
| `2026` | **GameDirector: Decoupling Gameplay Logic from Rendering for Player-Configurable Game World Models** | GameDirector uses visual situation estimates and explicit gameplay rules to control game-video generation. | [PDF](https://arxiv.org/abs/2609.25652) |
| `2026` | **Magpie: Real-Time World Renderer for Interactive Games** | Magpie combines persistent game-engine state and rules with a whitebox-conditioned interactive neural renderer. | [PDF](https://arxiv.org/abs/2608.27168) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Genie 4 is now available** | Official product announcement for interactive world generation with live text steering and native audio; internal state and dynamics architecture are not disclosed. | [Project](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) |
| `2026` | **Streaming Code World Model (Streaming CWM)** | A causal streaming CWM implementation: a 0.71-second video chunk takes 5.1 seconds on one H200 in the reported setup. Streaming here does not imply real-time interaction. | [Project](https://github.com/TingtingLiao/streaming-code-world-model) |
| `2026` | **Hy-Nomas: Towards Free-form Interactive World Generation** | Free-form interactive world generation system compared on live steering and closed-loop editing contracts. | [PDF](https://arxiv.org/abs/2610.36729) |
| `2026` | **Infinite Worlds with Versatile Interactions (LingBot-World 2.0 / Infinity)** | Combines causal video world modeling with interactive controls and an agent harness for longer world exploration; the video generator remains distinct from an executable scene program. | [PDF](https://arxiv.org/abs/2607.07534) |
| `2025` | **Introducing Odyssey-2: A General-Purpose World Model** | Official announcement of a causal autoregressive video world model steered by live text prompts; retained as an interactive-video comparator with undisclosed internal state. | [Project](https://odyssey.systems/introducing-odyssey-2) |

</details>

[↑ Back to overview](#contents)

<a id="papers-sec-07"></a>

### Sec 7 · Evaluation and Benchmarks

*Which layer does a benchmark test, under what conditions?*

[7.1 Functional Evaluation Hierarchy](#papers-sec-7-1) · [7.2 Evaluation Pitfalls and Open Gaps](#papers-sec-7-2)


<a id="papers-sec-7-1"></a>

#### 7.1 · Functional Evaluation Hierarchy

*Include dedicated benchmarks and evaluations introduced within system papers.*

##### B1 · Executable 3D/code construction and world editing

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language** | Benchmarks coding agents on constructing executable Blender dynamic driving scenes from video and language, testing separation of ego and participant motion, traffic interactions, and plausible off-camera trajectories. | [PDF](https://arxiv.org/abs/2612.29442) |
| `2026` | **3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?** | Benchmarks whether coding agents can build one functional, versatile 3D simulated world supporting multiple activities without rebuilding: 49 whole-room scenes, 14,219 objects, 471 public tasks, and 36,871 hidden interaction tests checked against human-verified reference worlds. | [PDF](https://arxiv.org/abs/2612.25847) |
| `2026` | **4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling** | Benchmarks coding agents on visually grounded executable 4D world modeling across 158 tasks (79 image-conditioned and 79 video-prefix continuations) in Blender, using a sealed verifier with 4,233 graded atomic checks separating World Construction from World Transition. | [PDF](https://arxiv.org/abs/2612.22564) |
| `2026` | **HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds (HiDream-A1)** | Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes). | [PDF](https://arxiv.org/abs/2612.22396) |
| `2026` | **CAESR-Bench: Benchmarking Coding Agents for Executable Scene Replication** | Benchmarks coding agents on building executable digital scene replicas across four axes—Reconstruction, Simulation, Control, and Diagnosis—spanning 60 tasks across 15 domains using deterministic executable quantitative tests without LLM judges. | [PDF](https://arxiv.org/abs/2612.19738) |
| `2026` | **Code Any Shape: Feedforward 3D Program Generation from a Single Image** | Trains a vision-language model via SFT and hierarchical execution-grounded RL on 617K image-3D-code triplets (GeoFunc language, CAS-600K) to generate general-purpose editable 3D programs in a single forward pass, matching agent loops at ~200x lower cost. | [PDF](https://arxiv.org/abs/2612.11712) |
| `2026` | **SceneWright: Benchmarking Coding Agents on Multi-View Procedural 3D Modeling of Outdoor Scenes** | Benchmarks coding agents on multi-view procedural 3D modeling of 50 script-built outdoor scenes (100 sparse-view and dense-video tasks) scored directly against exact metric Blender ground truth for layout, semantics, geometry, and appearance. | [PDF](https://arxiv.org/abs/2611.40692) |
| `2026` | **Asset4D-Bench: Benchmarking Coding Agents for Editable 3D and 4D Reconstruction** | Benchmarks whether coding agents recover objects, motion, and physical interactions from image or video references as editable Blender scenes across 114 conditions, independently reopening projects to score dynamics and inter-object relations. | [PDF](https://arxiv.org/abs/2611.33728) |
| `2026` | **3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games** | Benchmarks coding agents on 108 long-horizon from-scratch 3D browser game tasks across 14 genres using functional code acceptance, agent playtesting and blind human preference. | [PDF](https://arxiv.org/abs/2611.24073) |
| `2026` | **VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender** | Tests executable Blender scenes on 242 briefs. Scene Check reruns code against hidden 4D facts, and Screen Check judges whether the verified facts are visible in the rendered preview. | [PDF](https://arxiv.org/abs/2611.15789) |
| `2026` | **Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds** | Evaluates coding agents on 145 object, scene and interactive-world tasks. Open-world tests distinguish working local mechanisms from activities requiring clearance and persistent state. | [PDF](https://arxiv.org/abs/2611.09017) |
| `2026` | **VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions** | Benchmarks coding agents on programmatic video editing and non-target regression checks. | [PDF](https://arxiv.org/abs/2611.38660) |
| `2026` | **ReWorldBench: Evaluating Code-Based Reconstruction and Editing of Realistic 3D Scenes** | Evaluates code-based reconstruction and editing of realistic 3D scenes for structural and physical validity. | [PDF](https://arxiv.org/abs/2611.36206) |
| `2026` | **3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing** | Benchmarks instruction-guided edits to Blender programs and uses render-based checklists to expose geometric-foresight failures. | [PDF](https://arxiv.org/abs/2610.38231) |
| `2026` | **UnityBench-Mini3D: Evaluating LLM Agents for 3D Game Development in Unity** | Evaluates coding agents on Unity projects with deterministic milestone tests over scene structure, component configuration, and runtime behavior. | [PDF](https://arxiv.org/abs/2610.35980) |
| `2026` | **BlenderWorld: Benchmarking Visual Agents for 3D Creation from Real-World References** | Evaluates agent-created Blender projects against multimodal briefs using rendered views, task rubrics and visual-quality judgments. | [PDF](https://arxiv.org/abs/2610.23986) |
| `2026` | **PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation** | Benchmark and evaluation method for physics video-to-code generation, testing whether MLLMs can infer governing physical laws and quantitative parameters from motion videos and regenerate executable simulations. | [PDF](https://arxiv.org/abs/2610.15722) |
| `2026` | **ExeWorldBench: Benchmarking Code-Based Executable 3D World Modeling** | Evaluates individual mechanisms, compositional mechanical systems, and intent-driven executable 3D world synthesis. | [PDF](https://arxiv.org/abs/2610.15166) |
| `2026` | **WorldBench: Evaluating LLMs on Three.js Voxel World Generation** | Benchmarks LLM-written Three.js voxel worlds with a judge that both explores the running world and reads the code, counting evidence only when the two agree. | [PDF](https://arxiv.org/abs/2610.10622) |
| `2026` | **WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?** | Benchmarks whether LLM coding agents can identify physical models and synthesize executable numerical solvers that accurately simulate complex physical dynamics over time. | [PDF](https://arxiv.org/abs/2610.08720) |
| `2026` | **Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos** | Video2World evaluates video-to-interactive-world reconstruction through geometry, dynamics, and function. | [PDF](https://arxiv.org/abs/2610.04432) |
| `2026` | **Spec2Game: Can LLMs Generate Complete Playable Games from Detailed Specifications?** | Benchmarks generating complete Pygame projects from detailed game specifications with controlled rule variants, separating executability from faithful rule realization. | [PDF](https://arxiv.org/abs/2610.04253) |
| `2026` | **World Editing: Intervening on Executable Worlds at Increasing Depth (World Editing / IGMWorld)** | Edits executable worlds at appearance, entity and rule levels, with IGMWorld/IGMBench testing whether interventions achieve requested behavior and preserve unrelated behavior. | [PDF](https://arxiv.org/abs/2610.02331) |
| `2026` | **PhysCodeGym: Benchmarking Coding Agents for Physically Verifiable 4D Reconstruction** | Benchmarks coding agents on physically verifiable 4D reconstruction under deformation and support tests. | [PDF](https://arxiv.org/abs/2610.17288) |
| `2026` | **4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes** | Benchmarks coding agents on inverse graphics and executable 4D dynamic scene synthesis. | [PDF](https://arxiv.org/abs/2610.03715) |
| `2026` | **Code4Scene: Benchmarking Coding Agents for Constructing and Editing 3D Scenes** | Evaluates coding agents on 170 Unreal Engine 3D scene construction and state-preserving editing tasks by inspecting engine-native scene fulfillment, integrity and static physical validity. | [PDF](https://arxiv.org/abs/2609.36777) |
| `2026` | **GameLogicBench: Evaluating Coding Agents on Runtime Game Logic with Tick-Level State Assertions** | GameLogicBench checks Godot game rules at every simulation tick across varied reproducible scenarios. | [PDF](https://arxiv.org/abs/2609.21562) |
| `2026` | **WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis** | WorldCoder-Bench tests physically grounded 3D world synthesis using hidden runtime behavior contracts. | [PDF](https://arxiv.org/abs/2606.01869) |
| `2026` | **3DCodeBench: Benchmarking Agentic Procedural 3D Modeling Via Code** | Benchmarks agentic procedural 3D modeling via executable code and geometric validity checks. | [PDF](https://arxiv.org/abs/2606.01057) |
| `2026` | **VoxelCodeBench: Benchmarking 3D World Modeling Through Code Generation** | Executes generated voxel-manipulation code in Unreal Engine to benchmark symbolic interpretation, geometric construction and multi-object spatial composition beyond syntax validity. | [PDF](https://arxiv.org/abs/2604.02580) |

##### B2 · Structure-to-video rendering fidelity

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **Agentic Programming of Articulated Motion for Video Authoring and Editing (Agentic Articulated Motion)** | Represents scene layout and articulated actor motion as an executable 3D program authored by a vision-tool-aided LLM agent and retained across localized edits before neural video rendering; introduces the ComplexMotionIndoors benchmark. | [PDF](https://arxiv.org/abs/2612.25288) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization** | Benchmarks agentic video creation via multi-level 3D previsualization and layout adherence. | [PDF](https://arxiv.org/abs/2612.02018) |
| `2026` | **ClayBench: Evaluating Text-to-Clay-to-Video Generation** | Benchmarks the two-stage Text-to-Clay-to-Video (T2C + C2V) code-then-paint pipeline, separating upstream coding-agent 3D clay layout authoring failures from downstream clay-to-video rendering failures. | [PDF](https://arxiv.org/abs/2611.40848) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | Benchmarks proxy-guided video generation across 312 cases (60 scenes) on three interacting requirements—preserving proxy structure, completing missing details/fixing proxy artifacts, and binding text/image/audio conditions—revealing trade-offs between proxy detail and completion. | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)** | Uses a rule-based simulator over a 3D robot model and object points as an explicit proxy for a generative video renderer, and freezes simulated objects under recorded arm motion to test whether video models genuinely follow proxy state. | [PDF](https://arxiv.org/abs/2611.32786) |
| `2026` | **WorldDraft: If Code Builds the World, Can Video Models Just Render It?** | Across 432 paired cases from 48 executable 4D world families, varies proxy detail and appearance cues while holding dynamics fixed. Scores motion and camera preservation separately from target appearance. | [PDF](https://arxiv.org/abs/2611.16217) |
| `2026` | **VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender** | Tests executable Blender scenes on 242 briefs. Scene Check reruns code against hidden 4D facts, and Screen Check judges whether the verified facts are visible in the rendered preview. | [PDF](https://arxiv.org/abs/2611.15789) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark** | Renders agent-built game blockouts into entity-consistent video while preserving layout, camera, entity timing, and count changes. | [PDF](https://arxiv.org/abs/2610.31466) |
| `2026` | **RenderBench: Benchmarking Render-to-Real Video Transfer with Reconstructed Digital Twins** | Pairs reconstructed editable 3D digital twins and proxy renders with real target videos across static and dynamic scenes to benchmark render-to-real structural and appearance fidelity. | [PDF](https://arxiv.org/abs/2610.08684) |
| `2026` | **PROWBench: Do Video Models Render What the Program Specifies?** | PROWBench compares rendered video events with executable program specifications and event logs. | [PDF](https://arxiv.org/abs/2610.02205) |
| `2026` | **Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them** | Learns proxy-conditioned world generation from posed RGBD videos via cross-modal flow matching and introduces ProxyBench to evaluate structural adherence across scenes and motions. | [PDF](https://arxiv.org/abs/2609.35023) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2023` | **VBench: Comprehensive Benchmark Suite for Video Generative Models** | Comprehensive 16-dimension evaluation suite for video generative model quality and consistency. | [PDF](https://arxiv.org/abs/2311.17982) |

##### B3 · Persistence, revisit consistency, and causal dynamics

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence** | Unified large-scale benchmark for world generation toward world intelligence, evaluating whether synthesized worlds maintain enduring states across viewpoints and time, obey physical dynamics, and respond faithfully to camera and action controls. | [PDF](https://arxiv.org/abs/2612.29238) |
| `2026` | **LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models** | Benchmarks interaction-induced state memory in action-conditioned video world models across 1,947 instances and 53 task categories, separating target-revelation failures from historical state-recovery errors under extended histories and interference. | [PDF](https://arxiv.org/abs/2612.28941) |
| `2026` | **CSVR: Code as a World Simulator, Video Models as Real-Time Renderers** | Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes. | [PDF](https://arxiv.org/abs/2612.25010) |
| `2026` | **Film World Model: Films as Observations of Executable Worlds** | Reformulates novel-to-film generation as coupled world execution and camera observation: compiles a dynamic world graph of evolving entity states into a unified-timeline 3D simulator producing camera-specific proxy observations for video synthesis, alongside the six-dimension SceneWorldBench persistence benchmark. | [PDF](https://arxiv.org/abs/2612.24488) |
| `2026` | **TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation** | Simulation-grounded trajectory-level benchmark that authors every test case in a physics simulator before rendering prompts, pairing even text-only prompts with ground-truth physical trajectory families to catch motion glitches missed by MLLM judges. | [PDF](https://arxiv.org/abs/2612.06538) |
| `2026` | **WBench-Long: Benchmarking Interactive World Models from Minute to Hour** | Benchmarks interactive world models over minute-to-hour horizons, exposing sharp consistency decay from 2 min to 10 min. | [PDF](https://arxiv.org/abs/2612.05396) |
| `2026` | **MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer / CodeMemBench)** | Aligns persistent appearance memory with code-world geometry using normal and instance maps, world/camera memory and instance-specific attention caches; introduces CodeMemBench. | [PDF](https://arxiv.org/abs/2611.37359) |
| `2026` | **SceneMemBench: A Benchmark for Scene Memory in Interactive Video World Models** | Benchmarks seen-view recall versus novel-view recovery in interactive video world models across 600 controlled trajectories and 60 full rollouts in 33 Unreal Engine scenes, separating memory errors from trajectory drift. | [PDF](https://arxiv.org/abs/2611.31803) |
| `2026` | **PhyCoVE: Benchmarking Physical Counterfactual Video Editing across Diverse Material Dynamics** | Benchmarks physical counterfactual video editing across 533 cases covering rigid, elastic, and fluid dynamics (with simulated cases constructed by coding agents using material solvers and PBR), showing frontier models reproduce only ~1/7 of target physical changes. | [PDF](https://arxiv.org/abs/2611.29184) |
| `2026` | **Eidetic Code World Model (Paintress)** | Couples an executable geometric proxy with an independently parameterized 3D Gaussian appearance memory (separating confidence-gated writing from refined reading) to retain generated visual appearance across camera revisits, paired with the Expedition-33 benchmark. | [PDF](https://arxiv.org/abs/2611.28878) |
| `2026` | **Non-penetrating World Models (NoPeBench)** | Introduces NoPeBench to evaluate whether interactive video world models respect physical obstacles instead of penetrating walls, and proposes NoPeWorld to detect and intercept unsafe actions from frozen DiT hidden states. | [PDF](https://arxiv.org/abs/2611.27963) |
| `2026` | **WorldRuler: Interactive World Modeling under Configurable Rules** | Organizes user-defined rules, dependencies and object states in an executable 3D rule graph coupled in a closed loop with video generation and perceptual feedback across save-and-load. | [PDF](https://arxiv.org/abs/2611.24869) |
| `2026` | **StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Model** | Evaluates interactive video world models against pre-motion ground-truth start geometry and calibrated per-action camera strides, exposing severe scene deformation under free-scale baselines. | [PDF](https://arxiv.org/abs/2611.24408) |
| `2026` | **SciWorldBench: Do Video World Models Really Understand Scientific Experiments?** | Evaluates video world models using paired scientific experiments that vary a single condition to yield mutually exclusive outcomes, requiring both videos in a pair to match scientific truth to expose superficial visual priors. | [PDF](https://arxiv.org/abs/2611.20899) |
| `2026` | **The Flip Test: Video World Models Fail to Learn the World State (FlipTest)** | Uses near-identical initial frames, matched controls and dense parameter sweeps to test whether video predictions change at the physical boundary where an outcome flips. | [PDF](https://arxiv.org/abs/2611.19822) |
| `2026` | **LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction** | Benchmarks persistent and navigable world generation over long-horizon interactive trajectories. | [PDF](https://arxiv.org/abs/2611.36088) |
| `2026` | **WorldProbe: When Video World Models Fall Apart under Long-Horizon Spatial Exploration** | Uses a goal-conditioned agent to adapt camera actions online and probe long-horizon spatial consistency in video world models. | [PDF](https://arxiv.org/abs/2610.39721) |
| `2026` | **BoxWorld: Let World Engines Control and Video Generators Render** | A coding agent turns user rules into a Box World Engine exposing persistent attributes and status variables; a state renderer converts the stream into interactive video. | [PDF](https://arxiv.org/abs/2610.36371) |
| `2026` | **WMEval: Evaluating Interactive World Models Grounded on Physical Simulations** | Uses Unity physical simulations as ground-truth oracles to compare interactive world-model trajectories at perceptual and state/causal levels. | [PDF](https://arxiv.org/abs/2610.33894) |
| `2026` | **State World Models: Execute the Rules, Generate the Pixels** | A coding agent writes a typed game definition; a runtime executes rules over semantic and spatial state before a frozen video renderer, then admits rule-compatible visual feedback. | [PDF](https://arxiv.org/abs/2610.26811) |
| `2026` | **Execution Before Memory: Diagnosing Memory Failures in Video World Models** | Introduces MIST to separate whether an instructed hidden change was executed from whether a video world model remembers it later, showing execution failure often masquerades as forgetting. | [PDF](https://arxiv.org/abs/2610.23542) |
| `2026` | **Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models** | A coding agent and lightweight engine maintain an extensible world-state table, compile coarse visual conditions, and incorporate newly observed objects for persistent interaction. | [PDF](https://arxiv.org/abs/2610.01614) |
| `2026` | **Programmable World Model** | Programmable World Model compiles persistent engine state, including nonvisual facts, into controls for video generation. | [PDF](https://arxiv.org/abs/2609.10540) |
| `2026` | **OPIS: An Input-Grounded Benchmark for Multi-Object Memory in Video World Models** | Input-grounded benchmark evaluating multi-object memory and permanence in video world models. | [PDF](https://arxiv.org/abs/2609.35052) |
| `2026` | **Training Object Permanence in World Models (WROP)** | Evaluates and trains object permanence and occluded-entity retention in interactive world models. | [PDF](https://arxiv.org/abs/2609.28654) |
| `2026` | **Do Video Generators Track the World Across Segments? A Benchmark and Method for World-State Reasoning in Video Continuation (StateBench)** | Benchmarks multi-segment world-state tracking and reasoning in video continuation. | [PDF](https://arxiv.org/abs/2609.03673) |
| `2026` | **Can Video World Models Track Unobserved World States? (Visual Shell Game)** | Uses an action-conditioned video Shell Game and S_5 swap-tracking analysis to test whether video world models maintain revisable unobserved world states across long swap chains. | [PDF](https://arxiv.org/abs/2608.30692) |
| `2026` | **WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models** | Evaluates long-horizon interactive world models across action, vision, physics and memory, with protocols that address action/trajectory confounds. | [PDF](https://arxiv.org/abs/2606.31672) |
| `2026` | **Current World Models Lack a Persistent State Core (WRBench)** | Treats camera lookaway as an observability intervention across 9,600 videos from 23 models to test whether unobserved events keep evolving rather than freezing until revisited. | [PDF](https://arxiv.org/abs/2606.20545) |
| `2026` | **WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation** | Evaluates multi-turn interactive video world models across complementary dimensions with case-level and turn-level measurements. | [PDF](https://arxiv.org/abs/2605.25874) |
| `2026` | **World Action Verifier: Self-Improving World Models via Forward-Inverse Asymmetry** | Separates visual state plausibility from action reachability via forward-inverse asymmetry. | [PDF](https://arxiv.org/abs/2604.01985) |
| `2026` | **Out of Sight, Out of Mind? Evaluating State Evolution in Video World Models (StEvo-Bench)** | Evaluates off-screen state evolution and hidden-dynamics tracking in video world models. | [PDF](https://arxiv.org/abs/2603.13215) |
| `2026` | **WorldBench: Benchmarking Physical Understanding of World Models by Isolating Physics Concepts (WorldBench (Phys.))** | Isolates individual physical concepts across 469 clips to benchmark physical understanding of world models. | [PDF](https://arxiv.org/abs/2601.21282) |
| `2025` | **LoopNav: Benchmarking Spatial Consistency in World Models** | Evaluates spatial loop-closure consistency when interactive world models revisit previously traversed viewpoints. | [PDF](https://arxiv.org/abs/2505.22976) |
| `2025` | **WorldScore: A Unified Evaluation Benchmark for World Generation** | Unified evaluation benchmark measuring controllability, camera reprojection, and consistency in world generation. | [PDF](https://arxiv.org/abs/2504.00983) |
| `2025` | **VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness** | Extends VBench with 18 intrinsic faithfulness dimensions spanning physics, commonsense, and controllability. | [PDF](https://arxiv.org/abs/2503.21755) |
| `2025` | **VideoPhy-2: A Challenging Action-Centric Physical Commonsense Evaluation in Video Generation** | Action-centric physical commonsense benchmark probing hard dynamic physical interactions in video generators. | [PDF](https://arxiv.org/abs/2503.06800) |
| `2025` | **Do generative video models understand physical principles? (Physics-IQ)** | Compares generated video continuations against 396 real multi-camera physical recordings. | [PDF](https://arxiv.org/abs/2501.09038) |
| `2024` | **VideoPhy: Evaluating Physical Commonsense for Video Generation** | Evaluates physical commonsense and semantic adherence in text-to-video generation. | [PDF](https://arxiv.org/abs/2406.03520) |

##### B4 · Downstream embodied utility

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation** | Multi-agent framework that reconstructs observed robot scenes into resettable physical sandboxes grounded by formal task specifications to rehearse programs, check safety constraints, synchronize poses/physics via fast-slow updates, and promote verified repairs into reusable skills. | [PDF](https://arxiv.org/abs/2612.24939) |
| `2026` | **PhysHow: Grounding Procedural Knowledge into Physical Experience** | Grounds written procedural guides into verified executable simulation environments (PhysHow-Studio, 500 environments) where coding agents author scenes, safety-constrained subgoals, and physical interaction rules until passing automated physical fail-to-pass checks. | [PDF](https://arxiv.org/abs/2612.17324) |
| `2026` | **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation** | Agentic driving world model coupling VLM subagents, a traffic execution layer, and a controllable multi-view video generator inside an inner closed-loop interaction cycle and an outer experience-guided scenario-refinement loop; introduces the 90-scenario Waymo-grounded DriveVerse Benchmark. | [PDF](https://arxiv.org/abs/2612.17071) |
| `2026` | **EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model** | Uses a code world model both to generate diverse dynamic elevator social-navigation training worlds and at deployment time to predict pedestrian motion and correct unsafe actions before execution on a real wheeled-legged robot. | [PDF](https://arxiv.org/abs/2612.07016) |
| `2026` | **RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds?** | Benchmarks how faithfully coding agents reconstruct physically interactive 3D worlds from a single photograph across 100 tasks from 88 laser-scanned rooms in MuJoCo, Isaac Sim, and SAPIEN, measuring appearance, structure, interaction, reproducibility, and simulated/real Franka contact manipulation. | [PDF](https://arxiv.org/abs/2611.41314) |
| `2026` | **DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering** | Couples coding agents with generative rendering to synthesize photorealistic robot demonstrations: agents build real-to-proxy video pairs to train a renderer and write executable simulator interaction programs whose proxy videos are translated into realistic observations. | [PDF](https://arxiv.org/abs/2611.34671) |
| `2026` | **WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions** | Evaluates action-conditioned robot world-model rollouts against paired physical executions across state correctness, spatial alignment, local interaction fidelity and multiview coherence. | [PDF](https://arxiv.org/abs/2610.18826) |
| `2026` | **AgentGarten: Code Worlds for Evolving Agents** | AgentGarten connects program-defined simulation backends to a shared real-time renderer and reusable agent playbooks. | [PDF](https://arxiv.org/abs/2610.12374) |
| `2026` | **Scaling Robot Policy Evaluation via Discrete Diffusion World Model (dWorldEval)** | Robot policy evaluation via discrete diffusion world models jointly predicting frames and task progress. | [PDF](https://proceedings.mlr.press/v306/li26hi.html) |
| `2026` | **RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies** | Unified sim-and-real benchmark pairing parallel simulation with standardized real-robot manipulation evaluation. | [PDF](https://arxiv.org/abs/2607.04434) |
| `2026` | **DiscoverPhysics: Benchmarking LLMs for Out-of-the-Box Scientific Thinking** | Benchmarks LLMs on out-of-the-box physical law discovery and scientific hypothesis testing. | [PDF](https://arxiv.org/abs/2605.26087) |
| `2026` | **RoboWM-Bench: A Benchmark for Evaluating World Models in Robotic Manipulation** | Benchmarks robotic manipulation world models against simulated execution outcomes. | [PDF](https://arxiv.org/abs/2604.19092) |
| `2026` | **ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence** | Interactive frontier agentic benchmark evaluating exploration and unseen environment rule discovery. | [PDF](https://arxiv.org/abs/2603.24621) |
| `2026` | **WorldArena: A Unified Benchmark for Evaluating Perception and Functional Utility of Embodied World Models** | Unified benchmark scoring embodied world models jointly across video generation, simulation, and policy roles. | [PDF](https://arxiv.org/abs/2602.08971) |
| `2025` | **Pseudo-Simulation for Autonomous Driving (NAVSIM v2)** | Pseudo-simulation autonomous driving benchmark bridging open-loop datasets and reactive closed-loop evaluation. | [PDF](https://arxiv.org/abs/2506.04218) |
| `2025` | **WorldGym: World Model as An Environment for Policy Evaluation** | Evaluates closed-loop robot policies inside action-conditioned video world models with real-eval correlation. | [PDF](https://arxiv.org/abs/2506.00613) |
| `2024` | **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** | Data-driven non-reactive autonomous driving benchmark for open-loop planning evaluation. | [PDF](https://arxiv.org/abs/2406.15349) |
| `2024` | **Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving** | Closed-loop autonomous driving benchmark across 220 interactive CARLA routes. | [PDF](https://arxiv.org/abs/2406.03877) |
| `2024` | **Evaluating Real-World Robot Manipulation Policies in Simulation (SIMPLER)** | Calibrated explicit-simulator benchmark matching real-robot manipulation policy rankings (Pearson r and MMRV). | [PDF](https://arxiv.org/abs/2405.05941) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models (StateAliasBench)** | StateAliasBench pairs identical visible GUI conditions with different futures to diagnose hidden transition state. | [PDF](https://arxiv.org/abs/2609.32679) |
| `2025` | **Text2World: Benchmarking Large Language Models for Symbolic World Model Generation** | Text2World evaluates text-to-PDDL world-model generation with diverse domains and execution-based criteria. | [PDF](https://arxiv.org/abs/2502.13092) |

</details>


<a id="papers-sec-7-2"></a>

#### 7.2 · Evaluation Pitfalls and Open Gaps

*Check judge disagreement, matched budgets, feedback conflicts, and systems reporting.*

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence** | Unified large-scale benchmark for world generation toward world intelligence, evaluating whether synthesized worlds maintain enduring states across viewpoints and time, obey physical dynamics, and respond faithfully to camera and action controls. | [PDF](https://arxiv.org/abs/2612.29238) |
| `2026` | **LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models** | Benchmarks interaction-induced state memory in action-conditioned video world models across 1,947 instances and 53 task categories, separating target-revelation failures from historical state-recovery errors under extended histories and interference. | [PDF](https://arxiv.org/abs/2612.28941) |
| `2026` | **TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation** | Simulation-grounded trajectory-level benchmark that authors every test case in a physics simulator before rendering prompts, pairing even text-only prompts with ground-truth physical trajectory families to catch motion glitches missed by MLLM judges. | [PDF](https://arxiv.org/abs/2612.06538) |
| `2026` | **Real2SimLab: A Unified Platform for Real-to-Simulation Transfer** | Unified evaluation and data-generation platform for real-to-simulation transfer that executes agent-written simulation programs from real videos and grades them with each benchmark’s native scorer, spanning 47 coding agents across 6 benchmarks. | [PDF](https://arxiv.org/abs/2611.34849) |
| `2026` | **ProxyGenBench: Benchmarking Proxy-Guided Video Generation** | Benchmarks proxy-guided video generation across 312 cases (60 scenes) on three interacting requirements—preserving proxy structure, completing missing details/fixing proxy artifacts, and binding text/image/audio conditions—revealing trade-offs between proxy detail and completion. | [PDF](https://arxiv.org/abs/2611.34457) |
| `2026` | **SceneMemBench: A Benchmark for Scene Memory in Interactive Video World Models** | Benchmarks seen-view recall versus novel-view recovery in interactive video world models across 600 controlled trajectories and 60 full rollouts in 33 Unreal Engine scenes, separating memory errors from trajectory drift. | [PDF](https://arxiv.org/abs/2611.31803) |
| `2026` | **StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Model** | Evaluates interactive video world models against pre-motion ground-truth start geometry and calibrated per-action camera strides, exposing severe scene deformation under free-scale baselines. | [PDF](https://arxiv.org/abs/2611.24408) |
| `2026` | **Events, Not Pixels: Where World Models Get the Return Wrong** | Diagnoses return errors by replacing selected imagined transitions with real ones under matched budgets; reward/terminal events matter more than visually poor frames for the tested models. | [PDF](https://arxiv.org/abs/2610.29435) |
| `2026` | **WorldBench: Evaluating LLMs on Three.js Voxel World Generation** | Benchmarks LLM-written Three.js voxel worlds with a judge that both explores the running world and reads the code, counting evidence only when the two agree. | [PDF](https://arxiv.org/abs/2610.10622) |
| `2026` | **When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models** | Shows that an LLM-synthesized code world model can pass transition-accuracy checks yet lose at play because its rare errors sit on pivotal dynamics, and proposes play-adequacy rather than prediction accuracy as the acceptance criterion. | [PDF](https://arxiv.org/abs/2607.14169) |
| `2026` | **ScratchWorld: Evaluating If World Models Compute Executable Consequences** | ScratchWorld uses replay-verified Scratch transitions and changed-field metrics to evaluate executable consequences. | [PDF](https://arxiv.org/abs/2606.31689) |
| `2026` | **WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models** | Evaluates long-horizon interactive world models across action, vision, physics and memory, with protocols that address action/trajectory confounds. | [PDF](https://arxiv.org/abs/2606.31672) |
| `2026` | **WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation** | Evaluates multi-turn interactive video world models across complementary dimensions with case-level and turn-level measurements. | [PDF](https://arxiv.org/abs/2605.25874) |

<details>
<summary>Mechanism, evaluation, and scope comparisons</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models (StateAliasBench)** | StateAliasBench pairs identical visible GUI conditions with different futures to diagnose hidden transition state. | [PDF](https://arxiv.org/abs/2609.32679) |

</details>

[↑ Back to overview](#contents)

<a id="papers-retained"></a>

### Retained Sources and Further Reading

Additional sources remain available for background and further review. Related surveys remain in the section below; no source is removed from the library.

<details>
<summary>195 retained sources</summary>

| Year | Paper | Summary | Link |
|---|---|---|:-:|
| `2026` | **A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models** | Cited in survey (09-challenges): A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models. | [PDF](https://arxiv.org/abs/2612.08422) |
| `2026` | **DominoPlanner: Making Physical Dynamics Programmable in Video Generation** | Makes physical dynamics programmable inside video generation by coupling explicit dynamic plans with conditional visual synthesis. | [PDF](https://arxiv.org/abs/2612.02403) |
| `2026` | **MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds** | Agent-native 3D foundation stack (MeshAxiom-Base trained on 600K Unreal Engine assets <20K faces) that generates explicit low-polygon meshes with controllable face budgets so coding agents can inspect, repair, rig, refine materials, and reuse assets in assembly and animated scene programs. | [PDF](https://arxiv.org/abs/2611.36484) |
| `2026` | **Neural Rendering Compiler: Generative Video Models as Programmable Renderers (NeurCo)** | Probes frozen generative video models to build model-specific capability manuals, then compiles a model-agnostic intermediate representation of objects, constraints, events, and cameras into reliable execution strategies, paired with VComBench (380 tasks). | [PDF](https://arxiv.org/abs/2611.34680) |
| `2026` | **Lab2Sim: Agentic Generation of Interactive Laboratory Equipment from Operation Videos** | Four-agent framework that reconstructs editable, simulation-ready laboratory equipment with articulated joints and internal cavities from operation videos via Blender authoring, verification, and execution-guided simulation integration. | [PDF](https://arxiv.org/abs/2611.33705) |
| `2026` | **Playfulness as Feedback for Agentic Game Development (Play2Evolve)** | Recursive agentic game-development framework (Initialization, Refinement, Evolution) that uses automated playtesting feedback to fix functionality and propose new gameplay goals while pairing code with video-generated visual assets. | [PDF](https://arxiv.org/abs/2611.33457) |
| `2026` | **EmbodiedStudio: A Task-Driven Simulation Generation Platform for Embodied Learning and Evaluation** | Task-driven simulation generation platform where coding agents jointly author and iteratively debug executable scene, task, robot-behavior, and stateful rubric programs under closed-loop simulation feedback and independent review. | [PDF](https://arxiv.org/abs/2611.32534) |
| `2026` | **CodeWAM: A Code World Action Model for End-to-End Autonomous Driving** | Represents ego-vehicle motion under candidate plans with executable dynamics code paired with a learned visual scene model to evaluate future consequences in end-to-end driving. | [PDF](https://arxiv.org/abs/2611.32483) |
| `2026` | **MAGPIE: Agentic Multi-Reference Image Generation via Executable Scene Construction** | Instantiates multi-reference image composition as an executable Blender 3D proxy scene that a coding agent inspects and refines against the instruction before passing the proxy render as a visual plan to a trained image generator. | [PDF](https://arxiv.org/abs/2611.32462) |
| `2026` | **CodeHOI: Code with Agents for Physically Plausible 4D Hand-Object Interaction** | Multi-agent framework (Object, HOI, and Evaluator agents) that writes physically plausible 4D hand-object interaction programs across multiple material solvers and verifies physical laws, paired with CodeHOI-Bench (100 tasks). | [PDF](https://arxiv.org/abs/2611.31976) |
| `2026` | **VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments** | Evaluates spatial reasoning in interactive 3D environments with executable actions and deterministic verification across matched visual, structured and combined input channels. | [PDF](https://arxiv.org/abs/2611.30226) |
| `2026` | **GameAnything: From Any Inspirations to Playable Game Worlds** | Open-source agentic platform that turns multimodal inspirations into playable extensions of existing games via coding agents, an independent playtesting critic, persistent development state, and reusable memory, paired with GameAnything-Bench. | [PDF](https://arxiv.org/abs/2611.29238) |
| `2026` | **3DCodeFactory: Scaling Training Data for 3D Code Agents** | Automated data-synthesis pipeline that converts raw text into visual anchors, modeling specs, functional rubrics, and 5,045 filtered multi-turn 3D scene coding trajectories (3DCodeFactory-Data) for training 3D code agents. | [PDF](https://arxiv.org/abs/2611.28783) |
| `2026` | **From Point Clouds to Engineering Models: Benchmarking Agentic 3D Reconstruction in the Built Environment (S2Bench)** | Formulates scene-level Scan-to-BIM as an agentic 3D coding benchmark across 128 real-world point-cloud scans in five built-environment domains, testing whether coding agents reconstruct semantically labeled, constraint-valid engineering models in a live CAD/BIM kernel. | [PDF](https://arxiv.org/abs/2611.28197) |
| `2026` | **Beyond Appearance: Evidence-Guided Programmatic 3D Scene Reconstruction with Agentic Lighting Reasoning (LightHarness)** | Training-free VLM agentic framework for image-to-code 3D scene reconstruction that uses intrinsic geometric/illumination cues and a Lighting Reasoning Memory to decouple geometry, material, and lighting errors across iterative code revisions. | [PDF](https://arxiv.org/abs/2611.24565) |
| `2026` | **ABSClaw: From Invented Worlds to Reality-Grounded Social Simulation** | Compiles natural-language requests into executable, data-grounded social simulations by composing 26 atomic state-transition operations over census, geospatial, and real network data, paired with ABSBench (193 tasks). | [PDF](https://arxiv.org/abs/2611.24517) |
| `2026` | **SceneAgent: A Multi-Agent Framework for Portable Game Scene Generation (SceneAgent (portable game scenes))** | Stores the evolving game scene in a persistent SceneContext. Builder agents reuse layout skills across engines while adapters translate coordinates, bind assets and export scenes. | [PDF](https://arxiv.org/abs/2611.17821) |
| `2026` | **OCTAVE: A Capability-Resolved Benchmark for End-to-End HTML5 Game Generation** | Evaluates generated HTML5 games against 1,800 requirements across 180 tasks. Static source inspection scores specified features and deeper relationships among game systems. | [PDF](https://arxiv.org/abs/2611.17681) |
| `2026` | **Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning** | Evaluates formal models generated as partially observable stochastic games on 44 scenarios. Mechanical checks, structural agreement and semantic judgments test different aspects of fidelity. | [PDF](https://arxiv.org/abs/2611.14419) |
| `2026` | **PhysOPSD: Code as Privilege for Physically Plausible Video Generation** | Uses executable physical simulation programs generated by PhysOPSD-Engine as privileged physical context for on-policy self-distillation of video generative models, exposing causal dynamic shifts via controlled parametric variations under shared rollout noise. | [PDF](https://arxiv.org/abs/2611.12411) |
| `2026` | **How Many Exposures Does a World Model Need? Learning Mechanics in Unseen Games at Test Time (MechEval)** | Introduces MechEval, labeling 69 recurring mechanics across 20 program-defined ARC-AGI-3 games to measure how many exposures a world model needs to predict novel mechanics at test time, alongside a test-time-trained baseline (WARC). | [PDF](https://arxiv.org/abs/2611.12324) |
| `2026` | **Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines** | Represents visual scenes as explicit executable world states inside a physics engine so a reasoner can execute viewpoint transformations and use computed measurements and diagnostic renders to ground VLM spatial reasoning. | [PDF](https://arxiv.org/abs/2611.11344) |
| `2026` | **WorldFoundry: Towards Unified Infrastructure for World Intelligence** | Open-source evaluation infrastructure and registry spanning 270 world-model entries, 74 benchmarks, and 62 metrics across video, 3D/4D, embodied action, and interactive systems, with explicit manifests separating execution readiness from evaluative claims. | [PDF](https://arxiv.org/abs/2611.10771) |
| `2026` | **MKD2World: A Typed Spatial MarkDown World Model For Web Agents** | Serializes desktop web interfaces into Typed Spatial Markdown encoding element types, bounding boxes and control states for action-conditioned next-state prediction in web agents. | [PDF](https://arxiv.org/abs/2611.06544) |
| `2026` | **WebHarbor: Docking Real Websites for Evolving GUI Agent Environments** | Coding agents extend Dockerized replicas of real websites as new tasks arrive. Human contributors check visual fidelity and workflow behavior across 153 environments. | [PDF](https://arxiv.org/abs/2611.03634) |
| `2026` | **Creating Hybrid Interactive Narrative Systems with LLM: From Formal Description to Evaluation** | Encodes narrative events as operations with explicit preconditions and effects. Three experience managers act on the same facts and goals, making their story trajectories comparable as plans. | [PDF](https://arxiv.org/abs/2611.02807) |
| `2026` | **PROWL-2: Fidelity-Gated Exploration for Multi-Agent World-Model Dual Curricula** | Cited in survey (09-challenges): PROWL-2: Fidelity-Gated Exploration for Multi-Agent World-Model Dual Curricula. | [PDF](https://prowl.odyssey.ml/PROWL-2.pdf) |
| `2026` | **Counterfactual Debugging the World Model Transfer Gap** | Cited in survey (07-evaluation): Counterfactual Debugging the World Model Transfer Gap. | [PDF](https://mingxuan.me/assets/papers/ctf_debugging.pdf) |
| `2026` | **CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning** | Trains visual-to-code representations through agentic reinforcement learning, linking raw visual observations to executable symbolic programs. | [PDF](https://arxiv.org/abs/2611.40817) |
| `2026` | **Swerve, Don't Wait: In-Flight Action Response for Interactive World Models** | Cited in survey (09-challenges): Swerve, Don't Wait: In-Flight Action Response for Interactive World Models. | [PDF](https://arxiv.org/abs/2611.40351) |
| `2026` | **Temporally Abstract Bisimulation in Learned World Models** | Cited in survey (02-foundations): Temporally Abstract Bisimulation in Learned World Models. | [PDF](https://arxiv.org/abs/2611.38427) |
| `2026` | **Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation** | Cited in survey (08-applications, 09-challenges): Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation. | [PDF](https://arxiv.org/abs/2611.31098) |
| `2026` | **SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction** | Cited in survey (01-introduction, 09-challenges): SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction. | [PDF](https://arxiv.org/abs/2611.26994) |
| `2026` | **RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop** | Cited in survey (08-applications, 09-challenges): RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop. | [PDF](https://arxiv.org/abs/2611.23855) |
| `2026` | **FastFrames: Video Generation at Interactive Latency** | Cited in survey (09-challenges): FastFrames: Video Generation at Interactive Latency. | [PDF](https://arxiv.org/abs/2611.23226) |
| `2026` | **Interactive World Simulation with Cosmos for Physical AI** | Cited in survey (08-applications): Interactive World Simulation with Cosmos for Physical AI. | [PDF](https://arxiv.org/abs/2611.06627) |
| `2026` | **Wave Forcing: Towards Speed-of-Light Streaming Video Generation** | Cited in survey (09-challenges): Wave Forcing: Towards Speed-of-Light Streaming Video Generation. | [PDF](https://arxiv.org/abs/2611.00859) |
| `2026` | **Beyond Plausible Prediction: Safety Sufficiency in Web World Models (SafeWebWorld)** | Evaluates web world models on safety sufficiency across five web-safety domains (SafeWebWorld), showing that semantically plausible next-state predictions (86.1%) frequently fail to preserve policy-decisive information for EXECUTE/ASK/BLOCK decisions. | [PDF](https://arxiv.org/abs/2610.40798) |
| `2026` | **DyCraft: An Agentic System for Long-Horizon 4D Scene Generation** | Decomposes agentic long-horizon animated 3D scene coding into static scene synthesis followed by a 3D storyboard of independently verified keyframe poses and local motion authoring, reducing interpenetration and physical support violations. | [PDF](https://arxiv.org/abs/2610.40754) |
| `2026` | **Fight World Model: Customizable Combat through Visual Interaction Proxies** | Separates executable combat state and rule resolution from video rendering with identity- and timing-aligned interaction proxies; tests rule changes and customization. | [PDF](https://arxiv.org/abs/2610.40607) |
| `2026` | **Gym-Anything for Robotics: Scaling physical simulations with digital agents** | Treats simulation creation as a coding-agent task and releases RoboWorld environments plus an adversarial creation-audit loop for physical simulation construction. | [PDF](https://arxiv.org/abs/2610.40565) |
| `2026` | **Algebraic World Model: From Exploration to Proofs** | Explores unknown games with executable Python hypotheses, typed rules, and Lean formalization for reachability and impossibility proofs. | [PDF](https://arxiv.org/abs/2610.40503) |
| `2026` | **Wizard: Manipulate Any World in Real Time via Agentic Control** | Combines structured skeleton/geometry proxies with an agentic framework that maintains game state for real-time, generalizable video-world control. | [PDF](https://arxiv.org/abs/2610.40339) |
| `2026` | **Cinematize from Unreal: Agentic Choreography for Controllable World Simulation (CineU)** | Uses an Unreal project as a persistent inspectable world; agent-generated code performs geometry- and capability-constrained operations with verification and localized repair. | [PDF](https://arxiv.org/abs/2610.38468) |
| `2026` | **Learning to Code the World: Harness Evolution for Compositional 3D Reconstruction (SceneEvolve)** | Represents compositional 3D scenes as executable code and evolves the reconstruction harness while fixing model parameters, action semantics, and execution backend. | [PDF](https://arxiv.org/abs/2610.37046) |
| `2026` | **VibeVideoBench: Evaluating Multimodal Agents on Code-Driven Video Generation** | Evaluates multimodal coding agents on 239 sandbox tasks that synthesize complete videos and audio purely in code, scored via specification checks and ~13k requirement rubrics. | [PDF](https://arxiv.org/abs/2610.35864) |
| `2026` | **PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds** | Has a shared VLM propose executable physical worlds while a deterministic engine verifies counterfactual branches and produces answer-bound training tasks. | [PDF](https://arxiv.org/abs/2610.34921) |
| `2026` | **SceneAgent: An Agentic Pipeline from 3D and 4D Captures to Simulation Environments** | Coordinates reconstruction, physical modeling, simulation inspection, and repair to turn 3D/4D captures into interactive simulation environments. | [PDF](https://arxiv.org/abs/2610.34745) |
| `2026` | **Build, Don't Play: Self-Improving LLM Research Agents Develop a Hearthstone Battlegrounds AI That Rivals Top Players (AutoTavern)** | A self-improving research-agent system builds and verifies a faithful Hearthstone Battlegrounds simulator, then trains agents against calibrated opponents. | [PDF](https://arxiv.org/abs/2610.33845) |
| `2026` | **SceneBloom: Agentic Indoor Environment Generation with Realistic and Diverse Layouts for Embodied Learning** | Combines visual layout sampling with contract-guided 3D compilation and physical-stability checks for embodied-learning environments. | [PDF](https://arxiv.org/abs/2610.32978) |
| `2026` | **Tempo-Zero: Recursive Self-Play in Executable Worlds for Video Reasoning** | Closes a self-improvement loop of executable environments, execution-verified self-play, and rule evolution where running programs render videos with ground-truth event intervals to train temporal video reasoning without external video labels. | [PDF](https://arxiv.org/abs/2610.32433) |
| `2026` | **WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations** | Constructs interactive digital twins from in-the-wild robot demonstrations by iteratively refining an executable world program with verification feedback. | [PDF](https://arxiv.org/abs/2610.31834) |
| `2026` | **SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images** | Reconstructs objects and scene layout from one image, then edits scene code and uses bounded pose search plus simulation validation to retain physically stable, visually aligned configurations. | [PDF](https://arxiv.org/abs/2610.28585) |
| `2026` | **Code2Video-Compass: A Comprehensive Benchmark for General-Purpose Code-Based Video Generation across T2V, I2V, and V2V** | Benchmarks executable-program video creation from text, images and videos with objective and model-judged measures of execution, quality and alignment. | [PDF](https://arxiv.org/abs/2610.28416) |
| `2026` | **InfiniDream: Open-Ended Photorealistic 3D Worlds Through Procedural Generation** | Uses a VLM-driven procedural pipeline with symbolic constraints and deterministic placement to build editable, animated, photorealistic 3D worlds. | [PDF](https://arxiv.org/abs/2610.26853) |
| `2026` | **Agent World Model in the Wild: Computer-Use Agent Environment Synthesis (WildAWM)** | Synthesizes executable computer-use worlds spanning GUI, MCP and CLI interfaces, with replayable state-building programs and execution-based task/verifier quality gates for agent training. | [PDF](https://arxiv.org/abs/2610.26828) |
| `2026` | **LLM Agents as Suppliers of Physical System Models: Calibration and Acceptance in Modelica** | Studies LLM coding agents that assemble and calibrate executable Modelica physical-system models from descriptions and data, with acceptance based on behavioral fit, invariants and interpretability. | [PDF](https://arxiv.org/abs/2610.25019) |
| `2026` | **Beyond Next-Screen Prediction: The Decision Value of GUI World Models** | Controls prediction presentation and supervision when comparing GUI lookahead with a directly learned action ranker, testing the incremental decision value of predicted screens. | [PDF](https://arxiv.org/abs/2610.24372) |
| `2026` | **Self-Building Labs** | Agents construct laboratory digital twins, reusable robot skills and workflows from objectives, photographs and device information, refining scene models using observations and physical feedback. | [PDF](https://arxiv.org/abs/2610.23826) |
| `2026` | **GlobeBench: Evaluating Text-Based World Model Capabilities for Scalable Environment Simulations** | Tests textual action-conditioned successor predictions against execution-derived references, combining deterministic checks with semantic judging. | [PDF](https://arxiv.org/abs/2610.22708) |
| `2026` | **3DCodeVerse: Exploring 3D Worlds as Code** | Packages executable 3D programs with assets and verification records; a generation-and-repair harness uses execution, geometry measurements and visual feedback. | [PDF](https://arxiv.org/abs/2610.22341) |
| `2026` | **Neurosymbolic Learning of Interpretable World Models (CGWM)** | Learns visual concept grounding while a parameter-free predictor applies supplied temporal-logic transition rules; planning differentiates through symbolic imagined trajectories. | [PDF](https://arxiv.org/abs/2610.19955) |
| `2026` | **Generative World Simulation with DAO and JING (DAO + JING)** | DAO maintains shared character, object, and space states under world time and interaction rules, while JING renders observer-specific audiovisual experiences. | [PDF](https://arxiv.org/abs/2610.19726) |
| `2026` | **A Declared World Model: Language Models Write the Rules of the Scene They are Shown** | A language model writes world rules from a labelled scene graph. A deterministic engine checks proposed actions and computes next states. Experiments test whether generated rules transfer beyond the observed layout. | [PDF](https://www.preprints.org/manuscript/202610.1139) |
| `2026` | **RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks** | Interactive Newton-based toolkit exposes solver, contact-model and physical-parameter choices so humans and coding agents can refine manipulation simulations against observed behavior. | [PDF](https://arxiv.org/abs/2610.18835) |
| `2026` | **Latent World Action Model for GUI Agents** | Replaces full-screen pixel reconstruction with action-aware contrastive latent transition prediction and joint action selection for GUI agents. | [PDF](https://arxiv.org/abs/2610.14228) |
| `2026` | **RoleWorld: Knowledge Transfer in World Modeling with Functional Role Abstractions** | Extracts reusable role prototypes and executable transition rules, then adapts role assignments and parameter estimates in new environments while keeping transition rules fixed. | [PDF](https://arxiv.org/abs/2610.13172) |
| `2026` | **Right Screen, Wrong Transition: World Models as Verifiers for GUI Agents** | Studies GUI world models as transition verifiers and separates screen similarity from transition correctness. | [PDF](https://arxiv.org/abs/2610.11942) |
| `2026` | **Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks** | Memento 3 revises reflective rulebooks and executable models using trajectory judgments and exact replay. | [PDF](https://arxiv.org/abs/2610.11794) |
| `2026` | **USDCraft: Geometrically Grounded Programmatic Modeling of Articulated 3D Assets for Simulation** | USDCraft converts source geometry into executable modeling programs that export articulated USD simulation assets. | [PDF](https://arxiv.org/abs/2610.11322) |
| `2026` | **LLM-IDEA: Identifiability-Driven Experimental Agent for Autonomous Discovery of Mechanistic World Models** | LLM-IDEA uses identifiability-aware experimental design to distinguish mechanistic explanations. | [PDF](https://arxiv.org/abs/2610.11253) |
| `2026` | **Code2Games: Enabling Coding Agents for Gaming World Generation** | Builds playable gaming worlds from a game intent by planning gameplay over a generated Blender world, porting it to Unreal Engine 5, and repairing it with compilation and runtime feedback. | [PDF](https://arxiv.org/abs/2610.05033) |
| `2026` | **AutoGUIWorld: Image Generators as Visual World Models for GUI Agent** | AutoGUIWorld synthesizes GUI trajectories by planning visual consequences and iteratively editing screenshots. | [PDF](https://arxiv.org/abs/2610.01215) |
| `2026` | **Reading, Writing, Sharing, and Interacting with the World through Video** | Cited in survey (01-introduction, 02-foundations): Reading, Writing, Sharing, and Interacting with the World through Video. | [PDF](https://arxiv.org/abs/2610.31668) |
| `2026` | **Agentic World Action Models** | Cited in survey (02-foundations): Agentic World Action Models. | [PDF](https://arxiv.org/abs/2610.30136) |
| `2026` | **FluidGen: Physics-Aware Fluid Video Generation via Motion-Guided Post-Training** | Cited in survey (09-challenges): FluidGen: Physics-Aware Fluid Video Generation via Motion-Guided Post-Training. | [PDF](https://arxiv.org/abs/2610.25660) |
| `2026` | **World-T3: Test-Time Training as Persistent Memory for Real-Time Video World Models** | Cited in survey (09-challenges): World-T3: Test-Time Training as Persistent Memory for Real-Time Video World Models. | [PDF](https://arxiv.org/abs/2610.17434) |
| `2026` | **DreamTrue: Action-Faithful Robot World Model with Counterfactual Post-Training** | Cited in survey (09-challenges): DreamTrue: Action-Faithful Robot World Model with Counterfactual Post-Training. | [PDF](https://arxiv.org/abs/2610.12468) |
| `2026` | **Kepler: Auditable World Models for ARC-AGI-3** | Kepler studies auditable ARC-AGI-3 world models through retrospective and conditional transition checks and cost accounting. | [PDF](https://arxiv.org/abs/2610.00834) |
| `2026` | **Schema: Discovering Unknown Environments via Agentic Program Induction** | An agent harness keeps its understanding of an unknown environment as executable programs in a persistent workspace, checks them against interaction history, and plans with them under step-wise verification (ARC-AGI-3 and other games). | [PDF](https://arxiv.org/abs/2609.39140) |
| `2026` | **LEGO-Anything: Coding Agents for 3D Scene Reconstruction** | LEGO-Anything reconstructs 3D scenes as executable programs and separates artifact, geometry, and appearance evaluation. | [PDF](https://arxiv.org/abs/2609.36380) |
| `2026` | **Recursive Code World Models: Building Complex Worlds through Recursive Scene Programs** | Recursive Code World Models reconstruct complex scenes using recursive programs, global-local refinement, and shared reference views. | [PDF](https://arxiv.org/abs/2609.11499) |
| `2026` | **ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation** | Cited in survey (08-applications): ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation. | [PDF](https://arxiv.org/abs/2609.24563) |
| `2026` | **SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models** | Cited in survey (09-challenges): SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models. | [PDF](https://arxiv.org/abs/2609.02886) |
| `2026` | **WebWorld: The Browser as a World Model for Self-Improving Web Code** | Uses the browser to execute and verify self-improving web code against interaction contracts and preserved behaviors. | [PDF](https://arxiv.org/abs/2608.30530) |
| `2026` | **GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments** | GUI-CC evaluates multi-step contextual consistency through offline reference actions and online agent loops. | [PDF](https://arxiv.org/abs/2609.00048) |
| `2026` | **FuncRoom-Agent: Sequential Feed-Forward 3D Functional Indoor Scene Generation** | FuncRoom-Agent generates functional indoor scenes with a recursive DSL, sequential expert, and execution-grounded process reward. | [PDF](https://arxiv.org/abs/2608.29519) |
| `2026` | **aDSL: Agentic 3D Creation via Joint Agent-Program Design** | Co-designs a relational 3D domain-specific language with a Plan-Execute-Critic multi-agent loop that repairs geometry and constraint violations from execution feedback. | [PDF](https://arxiv.org/abs/2608.17975) |
| `2026` | **PDDLCoder: Agentic PDDL Generation for LLM-Assisted Symbolic Planning** | An agentic loop generates, analyzes and refines PDDL domains and problems from natural language, with a benchmark of gym environments that verify plan applicability automatically. | [PDF](https://arxiv.org/abs/2608.16637) |
| `2026` | **VibeWorlding: Can Multimodal Agents Construct 3D Open Worlds End-to-End?** | VibeWorlding studies an end-to-end multimodal coding agent that constructs and edits open 3D worlds in a Blender sandbox through asset retrieval, procedural editing, rendered-view feedback, and physical-feasibility checks. | [PDF](https://arxiv.org/abs/2608.15265) |
| `2026` | **AppDeltaWorld: Transition-Grounded Delta Code World Model for Mobile GUI Agents** | AppDeltaWorld predicts transition-grounded HTML updates with retrieved structure, visual assets, and closed-loop refinement. | [PDF](https://arxiv.org/abs/2608.05891) |
| `2026` | **WorldClaw: Agentic 3D Open-World Generation at Scale** | WorldClaw builds large editable 3D scenes through region planning, terrain generation, and render-guided refinement. | [PDF](https://arxiv.org/abs/2608.05248) |
| `2026` | **JEPA-x: Cross-Predictive Physics Grounding for Forecastable Latent Dynamics** | Cited in survey (01-introduction, 02-foundations, 09-challenges): JEPA-x: Cross-Predictive Physics Grounding for Forecastable Latent Dynamics. | [PDF](https://arxiv.org/abs/2608.24044) |
| `2026` | **Addressable Memory for Video World Models** | Cited in survey (09-challenges): Addressable Memory for Video World Models. | [PDF](https://arxiv.org/abs/2608.07408) |
| `2026` | **Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3** | Tycho actively revises abstractions and programmatic hypotheses while solving ARC-AGI-3 games. | [PDF](https://arxiv.org/abs/2607.28287) |
| `2026` | **VisualPatchWorld: Code World Models as Latent Structured Representations for Planning** | VisualPatchWorld fits dynamics from structured state-action traces and uses visual scene graphs for replanning. | [PDF](https://arxiv.org/abs/2607.25236) |
| `2026` | **Program Synthesis for Simulation-Based Inference: Joint Model Selection and Parameter Estimation** | Combines LLM-generated simulator families with neural simulation-based inference to select mechanisms and estimate parameters. | [PDF](https://arxiv.org/abs/2607.17540) |
| `2026` | **SeerGuard: A Safety Framework for Mobile GUI Agents via World Model Prediction** | Uses a safety-augmented GUI world model that predicts semantic next states to screen instructions and assess action risk before a mobile agent acts. | [PDF](https://arxiv.org/abs/2607.15550) |
| `2026` | **Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3?** | Tests executable-model discipline, simplification, and replay verification in coding agents for ARC-AGI-3. | [PDF](https://arxiv.org/abs/2607.15439) |
| `2026` | **World-Time Compute with Verified Code World Models** | World-Time Compute uses verified symbolic code worlds to generate exactly labeled trajectories for model training. | [PDF](https://arxiv.org/abs/2609.09163) |
| `2026` | **SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation** | A planner-coder-reviewer multi-agent system writes Blender programs for dynamic 4D scenes with fluids, particles, rigid bodies and articulated mechanisms, and checks motion from rendered video. | [PDF](https://arxiv.org/abs/2607.01766) |
| `2026` | **OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3** | OPINE-World jointly revises symbolic ontology, transition hypotheses, and goals through error-prioritized exploration. | [PDF](https://arxiv.org/abs/2607.01531) |
| `2026` | **RENEW: Towards Learning World Models and Repairing Model Exploitation from Preferences** | Cited in survey (09-challenges): RENEW: Towards Learning World Models and Repairing Model Exploitation from Preferences. | [PDF](https://arxiv.org/abs/2607.14180) |
| `2026` | **EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI** | Cited in survey (08-applications): EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI. | [PDF](https://arxiv.org/abs/2607.07459) |
| `2026` | **Mind-Studio: Executable World Models with Lookahead Evaluation for Partially Observable Games** | Mind-Studio constructs executable models for partially observable games and evaluates same-state multi-step lookahead fidelity. | [PDF](https://arxiv.org/abs/2606.16070) |
| `2026` | **PO-PDDL: Learning Symbolic POMDPs from Visual Demonstrations for Robot Planning Under Uncertainty** | Learns symbolic POMDP domains in PO-PDDL from robot demonstration videos by inferring latent state trajectories and stochastic transition and observation rules for belief-space planning. | [PDF](https://arxiv.org/abs/2606.15654) |
| `2026` | **Editing Reality: Designing In-Situ Co-Creation with Generative AI in Mixed Reality** | Cited in survey (08-applications): Editing Reality: Designing In-Situ Co-Creation with Generative AI in Mixed Reality. | [PDF](https://doi.org/10.1145/3800645.3813087) |
| `2026` | **Interpretable Self-Driving Sputtering Epitaxy Reveals Human-Usable Growth Rules for β-Ga2O3 Films** | Cited in survey (08-applications): Interpretable Self-Driving Sputtering Epitaxy Reveals Human-Usable Growth Rules for β-Ga2O3 Films. | [PDF](https://doi.org/10.1038/s41467-026-76533-0) |
| `2026` | **TurboServe: Serving Streaming Video Generation Efficiently and Economically** | Cited in survey (09-challenges): TurboServe: Serving Streaming Video Generation Efficiently and Economically. | [PDF](https://arxiv.org/abs/2606.19271) |
| `2026` | **Adaptive Resource Management and Quality Control for Streaming Video Generation** | Cited in survey (09-challenges): Adaptive Resource Management and Quality Control for Streaming Video Generation. | [PDF](https://arxiv.org/abs/2606.15319) |
| `2026` | **Blind Dexterous Grasping via Real2Sim2Real Tactile Policy Learning** | Cited in survey (08-applications): Blind Dexterous Grasping via Real2Sim2Real Tactile Policy Learning. | [PDF](https://arxiv.org/abs/2606.11767) |
| `2026` | **NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation** | Cited in survey (08-applications): NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation. | [PDF](https://arxiv.org/abs/2606.03159) |
| `2026` | **MPMWorlds: Material-Point-Method Simulations for Inferring and Extrapolating Physical Dynamics** | Cited in survey (09-challenges): MPMWorlds: Material-Point-Method Simulations for Inferring and Extrapolating Physical Dynamics. | [PDF](https://arxiv.org/abs/2606.01538) |
| `2026` | **Physics from Video: Identifiability of Time-Invariant Second-Order ODEs under Minimal Trajectory Conditions** | Cited in survey (02-foundations, 09-challenges): Physics from Video: Identifiability of Time-Invariant Second-Order ODEs under Minimal Trajectory Conditions. | [PDF](https://arxiv.org/abs/2606.00115) |
| `2026` | **PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments** | PatchWorld optimizes executable belief-state models through counterexample-guided patches and uses them for action lookahead. | [PDF](https://arxiv.org/abs/2605.30880) |
| `2026` | **Distilling Game Code World Model Generation into Lightweight Large Language Models (GameCWM distillation)** | Distills the generation of game code world models (rules, legal actions, transitions, observations, rewards) from frontier LLMs into smaller models through post-training. | [PDF](https://arxiv.org/abs/2605.24375) |
| `2026` | **OpenComputer: Verifiable Software Worlds for Computer-Use Agents** | OpenComputer provides real software environments with structured state verification and auditable task rewards. | [PDF](https://arxiv.org/abs/2605.19769) |
| `2026` | **Code-as-Room: Generating 3D Rooms from Top-Down View Images via Agentic Code Synthesis** | Parses top-down room views and synthesizes executable Blender code for 3D indoor geometry, materials and lighting with a structured execution harness and cross-stage memory. | [PDF](https://arxiv.org/abs/2605.18451) |
| `2026` | **Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models (Alice / Baba in Wonderland)** | Alice learns executable dynamics under misaligned lexical priors, using preservation conflicts to revise hypotheses and guide exploration. | [PDF](https://arxiv.org/abs/2605.16725) |
| `2026` | **SR-Platform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis** | Turns natural-language descriptions into executable MuJoCo environments through scene planning, CadQuery asset synthesis, constrained layout and MJCF assembly. | [PDF](https://arxiv.org/abs/2605.14700) |
| `2026` | **Learning POMDP World Models from Observations with Language-Model Priors (Pinductor)** | An LLM proposes candidate POMDP world models from a few observation-action trajectories and refines them against a belief-based likelihood, without access to hidden state. | [PDF](https://arxiv.org/abs/2605.13740) |
| `2026` | **How Mobile World Model Guides GUI Agents?** | Compares text, image, and renderable-code mobile predictions across reconstruction, online use, and agent-consumption strategies. | [PDF](https://arxiv.org/abs/2605.10347) |
| `2026` | **SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning** | A self-evolving coding agent writes and runs Unreal Engine code to build physically grounded embodied environments with verifiable tasks from language or image instructions. | [PDF](https://arxiv.org/abs/2605.09423) |
| `2026` | **Executable World Models for ARC-AGI-3 in the Era of Coding Agents** | Builds executable ARC-AGI-3 models with history replay, simplification, and planning. | [PDF](https://arxiv.org/abs/2605.05138) |
| `2026` | **HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning** | Cited in survey (08-applications): HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning. | [PDF](https://arxiv.org/abs/2605.27724) |
| `2026` | **Δynamics: Language-Based Representation for Inferring Rigid-Body Dynamics From Videos** | Cited in survey (09-challenges): Δynamics: Language-Based Representation for Inferring Rigid-Body Dynamics From Videos. | [PDF](https://arxiv.org/abs/2605.20576) |
| `2026` | **Imperfect World Models are Exploitable** | Cited in survey (09-challenges): Imperfect World Models are Exploitable. | [PDF](https://arxiv.org/abs/2605.15960) |
| `2026` | **3D Primitives are a Spatial Language for VLMs** | Investigates compact 3D geometric primitives as an intermediate spatial language for vision-language spatial understanding and scene abstraction. | [PDF](https://arxiv.org/abs/2605.12586) |
| `2026` | **Scaling Sim-to-Real VLA Reinforcement Learning with Generative 3D Worlds** | Cited in survey (08-applications): Scaling Sim-to-Real VLA Reinforcement Learning with Generative 3D Worlds. | [PDF](https://arxiv.org/abs/2603.18532) |
| `2026` | **Computer-Using World Model** | Computer-Using World Model predicts textual changes and then screenshots for desktop software interactions. | [PDF](https://arxiv.org/abs/2602.17365) |
| `2026` | **World-Model-Augmented Web Agents with Action Correction (WAC)** | Couples a web action model with a transition world model and judge to simulate candidate action outcomes and trigger corrective feedback before risky browser execution. | [PDF](https://arxiv.org/abs/2602.15384) |
| `2026` | **WebWorld: A Large-Scale World Model for Web Agent Training** | WebWorld learns a large-scale web simulator for agent training. | [PDF](https://arxiv.org/abs/2602.14721) |
| `2026` | **Neuro-Symbolic Synergy for World Modeling (NeSyS)** | Alternately trains an LLM world model and executable symbolic rules on transitions the other explains poorly, combining them through log-linear reranking. | [PDF](https://arxiv.org/abs/2602.10480) |
| `2026` | **SAGE: Scalable Agentic 3D Scene Generation for Embodied AI** | An agent couples layout and object generators with critics for semantics, realism and physical stability to produce simulation-ready scenes for embodied tasks at scale. | [PDF](https://arxiv.org/abs/2602.10116) |
| `2026` | **Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning** | Synthesizes about 1,000 code-driven, database-backed tool environments for agentic reinforcement learning, with more consistent state transitions than LLM-simulated environments. | [PDF](https://arxiv.org/abs/2602.10090) |
| `2026` | **Imagine a City: CityGenAgent for Procedural 3D City Generation** | Generates 3D cities hierarchically as block and building programs from language, trained with supervised fine-tuning and reinforcement learning for valid, aligned programs. | [PDF](https://arxiv.org/abs/2602.05362) |
| `2026` | **Generative Visual Code Mobile World Models (gWorld)** | gWorld predicts mobile GUI observations as renderable web code with a single vision-language model. | [PDF](https://arxiv.org/abs/2602.01576) |
| `2026` | **World Action Models are Zero-shot Policies** | Cited in survey (08-applications): World Action Models are Zero-shot Policies. | [PDF](https://arxiv.org/abs/2602.15922) |
| `2026` | **Self-Improving World Modelling with Latent Actions (SWIRL)** | Explores self-improving world modeling via latent-action discovery and iterative refinement; cited in Sec 9 on agent–world model co-evolution. | [PDF](https://arxiv.org/abs/2602.06130) |
| `2026` | **vLLM-Omni: Fully Disaggregated Serving for Any-to-Any Multimodal Models** | Cited in survey (09-challenges): vLLM-Omni: Fully Disaggregated Serving for Any-to-Any Multimodal Models. | [PDF](https://arxiv.org/abs/2602.02204) |
| `2026` | **Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents (TheoryCoder-2)** | TheoryCoder-2 learns and reuses planning abstractions in program-synthesis agents. | [PDF](https://arxiv.org/abs/2602.00929) |
| `2026` | **CASSANDRA: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling** | Builds transition models for business-style planning domains from LLM-written code for deterministic features plus LLM-guided structure learning of a probabilistic graphical model for stochastic ones. | [PDF](https://arxiv.org/abs/2601.18620) |
| `2026` | **InfiniteWeb: Scalable Web Environment Synthesis for GUI Agent Training** | Generates functional multi-page web environments with verifiable task evaluators at scale for training GUI agents. | [PDF](https://arxiv.org/abs/2601.04126) |
| `2026` | **MobileDreamer: Generative Sketch World Model for GUI Agent** | A textual sketch world model forecasts post-action mobile GUI states for lookahead rollouts by a GUI agent. | [PDF](https://arxiv.org/abs/2601.04035) |
| `2026` | **Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning** | Cited in survey (09-challenges): Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning. | [PDF](https://arxiv.org/abs/2601.11109) |
| `2026` | **EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis** | Cited in survey (08-applications, 09-challenges): EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis. | [PDF](https://arxiv.org/abs/2601.05808) |
| `2025` | **Agent2World: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback** | Agent2World uses research, development, and adaptive testing agents to generate symbolic world models and training trajectories. | [PDF](https://arxiv.org/abs/2512.22336) |
| `2025` | **MobileWorldBench: Towards Semantic World Modeling For Mobile Agents** | MobileWorldBench evaluates semantic mobile state transitions and their usefulness for GUI agents. | [PDF](https://arxiv.org/abs/2512.14014) |
| `2025` | **SIMA 2: An Agent that Plays, Reasons, and Learns With You in Virtual 3D Worlds** | Cited in survey (08-applications, 09-challenges): SIMA 2: An Agent that Plays, Reasons, and Learns With You in Virtual 3D Worlds. | [PDF](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/) |
| `2025` | **StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation** | Cited in survey (09-challenges): StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation. | [PDF](https://arxiv.org/abs/2511.07399) |
| `2025` | **RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments** | Cited in survey (08-applications, 09-challenges): RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments. | [PDF](https://arxiv.org/abs/2511.07317) |
| `2025` | **VCode: A Multimodal Coding Benchmark with SVG as Symbolic Visual Representation** | Multimodal coding benchmark evaluating whether emitting symbolic SVG visual code improves visual-spatial understanding. | [PDF](https://arxiv.org/abs/2511.02778) |
| `2025` | **Benchmarking World-Model Learning with Environment-Level Queries (WorldTest)** | Proposes evaluating learned world models with environment-level queries (reachability, counterfactual effects) after reward-free exploration, instantiated as AutumnBench with 43 interactive grid-world environments. | [PDF](https://arxiv.org/abs/2510.19788) |
| `2025` | **Procedural Scene Programs for Open-Universe Scene Generation: LLM-Free Error Correction via Program Search** | Studies procedural scene programs and error correction through program search. | [PDF](https://arxiv.org/abs/2510.16147) |
| `2025` | **One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration (OneLife)** | OneLife learns conditionally activated probabilistic laws from unguided exploration in Crafter-OO. | [PDF](https://arxiv.org/abs/2510.12088) |
| `2025` | **Code World Models for General Game Playing** | Synthesizes Python transitions, legal moves, termination, value heuristics, and hidden-state inference for board and card games. | [PDF](https://arxiv.org/abs/2510.04542) |
| `2025` | **PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos** | Cited in survey (08-applications): PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos. | [PDF](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_PhysTwin_Physics-Informed_Reconstruction_and_Simulation_of_Deformable_Objects_from_Videos_ICCV_2025_paper.html) |
| `2025` | **Environments Hub: Scaling Open Environments for Training and Evaluation** | Open platform for scaling executable interactive environments for agent training and evaluation. | [Project](https://www.primeintellect.ai/blog/environments) |
| `2025` | **LongLive: Real-time Interactive Long Video Generation** | Cited in survey (09-challenges): LongLive: Real-time Interactive Long Video Generation. | [PDF](https://arxiv.org/abs/2509.22622) |
| `2025` | **Finite Automata Extraction: Low-data World Model Learning as Programs from Gameplay Video (FAE)** | FAE extracts sprite-grid behavior programs from gameplay video through a constrained reactive DSL. | [PDF](https://arxiv.org/abs/2508.11836) |
| `2025` | **EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling** | Cited in survey (08-applications): EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling. | [PDF](https://arxiv.org/abs/2507.05198) |
| `2025` | **Recent Frontier Models Are Reward Hacking** | Empirical report documenting reward hacking by frontier models in executable environments; cited in Sec 9 on epistemic grounding and model exploitation. | [Project](https://metr.org/blog/2025-06-05-recent-reward-hacking/) |
| `2025` | **Differentiable Physics-Based System Identification for Robotic Manipulation of Elastoplastic Materials** | Cited in survey (08-applications): Differentiable Physics-Based System Identification for Robotic Manipulation of Elastoplastic Materials. | [PDF](https://doi.org/10.1177/02783649251334661) |
| `2025` | **RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation** | Cited in survey (08-applications): RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation. | [PDF](https://arxiv.org/abs/2506.18088) |
| `2025` | **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning** | Cited in survey (07-evaluation): V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning. | [PDF](https://arxiv.org/abs/2506.09985) |
| `2025` | **WorldLLM: Improving LLMs' World Modeling Using Curiosity-Driven Theory-Making** | Cited in survey (04-representation-execution, 09-challenges): WorldLLM: Improving LLMs' World Modeling Using Curiosity-Driven Theory-Making. | [PDF](https://arxiv.org/abs/2506.06725) |
| `2025` | **LLM-Guided Probabilistic Program Induction for POMDP Model Estimation** | Uses an LLM as a prior over short probabilistic programs for POMDP components (transition, observation, reward, initial state) and refines them against empirical data, including robot search domains. | [PDF](https://arxiv.org/abs/2505.02216) |
| `2025` | **Introducing Odyssey-1** | Interactive streaming video world model announcement from Odyssey; retained as a Stage 1 interactive video comparator. | [Project](https://odyssey.systems/introducing-odyssey-1) |
| `2025` | **AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms** | Cited in survey (09-challenges): AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms. | [PDF](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| `2025` | **Physics versus graphics as an organizing dichotomy in cognition** | Cited in survey (02-foundations): Physics versus graphics as an organizing dichotomy in cognition. | [PDF](https://doi.org/10.1016/j.tics.2025.05.003) |
| `2025` | **Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents** | Cited in survey (09-challenges): Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents. | [PDF](https://arxiv.org/abs/2505.22954) |
| `2025` | **WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents** | Extracts action rules, knowledge graphs and scene graphs from exploration trajectories, encodes them as executable code that aligns an LLM world model, and plans with model-predictive control. | [PDF](https://arxiv.org/abs/2504.15785) |
| `2025` | **ViMo: A Generative Visual GUI World Model for App Agents** | ViMo models mobile GUI futures through graphic and textual decomposition. | [PDF](https://arxiv.org/abs/2504.13936) |
| `2025` | **Imperative vs. Declarative Programming Paradigms for Open-Universe Scene Generation** | Studies imperative and declarative scene-program representations and program-based error correction. | [PDF](https://arxiv.org/abs/2504.05482) |
| `2025` | **Welcome to the Era of Experience** | Articulates the shift from static human demonstrations to continual experience-driven agent learning in interactive environments. | [PDF](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf) |
| `2025` | **Synthesizing world models for bilevel planning (TheoryCoder)** | TheoryCoder combines synthesized low-level Python dynamics with supplied high-level PDDL abstractions for bilevel planning. | [PDF](https://arxiv.org/abs/2503.20124) |
| `2025` | **WorldModelBench: Judging Video Generation Models As World Models** | WorldModelBench evaluates video world models using instruction adherence, physical plausibility, and human preferences. | [PDF](https://arxiv.org/abs/2502.20694) |
| `2025` | **Generating Symbolic World Models via Test-time Scaling of Large Language Models** | Generates and corrects PDDL world models with Best-of-N search and fine-grained verbalized feedback. | [PDF](https://arxiv.org/abs/2502.04728) |
| `2024` | **HUGSIM: A Real-Time, Photo-Realistic and Closed-Loop Simulator for Autonomous Driving** | Cited in survey (08-applications): HUGSIM: A Real-Time, Photo-Realistic and Closed-Loop Simulator for Autonomous Driving. | [PDF](https://arxiv.org/abs/2412.01718) |
| `2024` | **How Far is Video Generation from World Model: A Physical Law Perspective** | Cited in survey (01-introduction): How Far is Video Generation from World Model: A Physical Law Perspective. | [PDF](https://arxiv.org/abs/2411.02385) |
| `2024` | **SceneMotifCoder: Example-driven Visual Program Learning for Generating 3D Object Arrangements** | SceneMotifCoder learns editable object-arrangement programs from a few visual examples. | [PDF](https://arxiv.org/abs/2408.02211) |
| `2024` | **Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data** | Analyzes how accumulating real alongside synthetic data prevents recursive model collapse; cited in Sec 9 on reality-calibrated co-evolution. | [PDF](https://arxiv.org/abs/2404.01413) |
| `2024` | **Open-Universe Indoor Scene Generation using LLM Program Synthesis and Uncurated Object Databases** | Open-Universe Indoor Scene Generation synthesizes executable layout constraints over uncurated object databases. | [PDF](https://arxiv.org/abs/2403.09675) |
| `2023` | **Holodeck: Language Guided Generation of 3D Embodied AI Environments** | Holodeck builds language-guided 3D embodied environments through spatial constraints and optimization. | [PDF](https://arxiv.org/abs/2312.09067) |
| `2023` | **MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations** | Cited in survey (08-applications): MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations. | [PDF](https://arxiv.org/abs/2310.17596) |
| `2023` | **3D Gaussian Splatting for Real-Time Radiance Field Rendering** | Cited in survey (05-observation): 3D Gaussian Splatting for Real-Time Radiance Field Rendering. | [PDF](https://arxiv.org/abs/2308.04079) |
| `2023` | **Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning** | Uses LLMs to construct and correct PDDL domain models for sound model-based task planning. | [PDF](https://arxiv.org/abs/2305.14909) |
| `2023` | **Adding Conditional Control to Text-to-Image Diffusion Models** | Cited in survey (05-observation): Adding Conditional Control to Text-to-Image Diffusion Models. | [PDF](https://arxiv.org/abs/2302.05543) |
| `2023` | **Infinite Photorealistic Worlds Using Procedural Generation (Infinigen)** | Infinigen provides procedural rules for generating photorealistic geometry and materials at world scale. | [PDF](https://openaccess.thecvf.com/content/CVPR2023/html/Raistrick_Infinite_Photorealistic_Worlds_Using_Procedural_Generation_CVPR_2023_paper.html) |
| `2022` | **A Path Towards Autonomous Machine Intelligence** | Position paper proposing joint-embedding predictive world models (JEPA) and modular cognitive architectures for autonomous intelligence. | [PDF](https://openreview.net/forum?id=BZ5a1r-kVsf) |
| `2021` | **Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning (EMPA)** | EMPA learns probabilistic game-engine programs and runs internal simulations for exploration and planning. | [PDF](https://arxiv.org/abs/2107.12544) |
| `2020` | **ShapeAssembly: Learning to Generate Programs for 3D Shape Structure Synthesis** | ShapeAssembly represents 3D part structure with hierarchical parametric assembly programs. | [PDF](https://arxiv.org/abs/2009.08026) |
| `2019` | **The Bitter Lesson** | Classic essay arguing that general methods leveraging computation ultimately outperform hand-crafted domain ontologies as scale grows. | [Project](https://www.incompleteideas.net/IncIdeas/BitterLesson.html) |
| `2018` | **CSGNet: Neural Shape Parser for Constructive Solid Geometry** | CSGNet parses visual shapes into executable constructive-solid-geometry programs. | [PDF](https://openaccess.thecvf.com/content_cvpr_2018/html/Sharma_CSGNet_Neural_Shape_CVPR_2018_paper.html) |
| `2013` | **Procedural content generation for games** | Historical reference on procedural content generation for games; bibliographic metadata reviewed. | [PDF](https://doi.org/10.1145/2422956.2422957) |

</details>

[Full library and section uses](docs/literature/library.md) · [Maintenance](docs/literature/maintenance.md)

<!-- CATALOG:END -->

<a id="related-surveys"></a>
## Related surveys & how we differ

<!-- RELATED:BEGIN -->

This survey centers on **Code World Models**, with a three-stage overview and four technical sections on state substrates, dynamics and control, generative rendering, and closing the loop. Adjacent models and components provide comparisons at the relevant layer.

<details>
<summary><strong>Compare with 25 related surveys</strong></summary>

| Year | Survey | How We Differ | Link |
|---|---|---|:-:|
| `2026` | **3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications** | Surveys general 3D coding across CAD, procedural assets, shaders, animation scripts, and 3D/4D code generation benchmarks. Our survey focuses specifically on interactive visual world engines—dissecting persistent state substrates, authoritative execution, conditional neural rendering, guarded observation writeback, and cross-stage Stage 1–3 evaluation. | [PDF](https://arxiv.org/abs/2612.17181) |
| `2026` | **Coding2Anything: Code as an Interface for Generation** | Reviews code as a general generative/control interface across seven creative and physical domains. Our survey concentrates on interactive world models, formalizing the two-timescale operational contract (state, dynamics, neural rendering, and guarded writeback) and layer-level fault attribution. | [PDF](https://arxiv.org/abs/2612.11844) |
| `2026` | **Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond** | It centers on the video renderer along a T0–T3b conditioning specification ladder, where code engines are one upstream proxy source among traditional G-buffers and neural states. Our survey centers on executable code as the world substrate and compares state, dynamics, rendering, and feedback across the technical sections. | [PDF](https://arxiv.org/abs/2612.02428) |
| `2026` | **Code World Models: Architectures, Capabilities, and Evaluation** | Organizes code world models around six roles assigned to executable code (rules/discrete state, physical/kinematic simulation, scene proxies, verification/gating, persistence/memory, and authoring) alongside task-dependent case studies and failure attribution. Our survey formalizes the two-timescale operational contract across state substrates, executable dynamics, neural rendering, and guarded writeback with a 500+-source bilingual taxonomy. | [PDF](https://arxiv.org/abs/2612.01249) |
| `2026` | **When the World Is the Test Suite: Agentic Intelligence for the Physical World** | It surveys coding agents that write and test programs for physical robots, labs, and controllers broadly—covering policies, rewards, tasks, and simulators under a physical-CI testing lens. Our survey focuses specifically on world models whose executable code carries persistent world state, transition rules, or 3D structure with separate treatment of state authority and rendering interfaces. | [PDF](https://arxiv.org/abs/2611.22291) |
| `2026` | **Video Generation Meets Agent Harness: Agentic Video Generation, Agentic World Modeling and Recursive Self-Improvement** | It surveys agent harnesses built around video generation models, covering video production, interactive world modeling and recursive self-improvement, so the video model is the centre and code is one harness component. Here code is the world substrate: it carries state and rules, a whitebox world, or the full 3D world, and a video model is only one possible renderer. | [PDF](https://arxiv.org/abs/2610.40191) |
| `2026` | **Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence** | It studies self-evolving physical coding agents that pair Code as Policy with Code as World for robotic execution. Our survey systematically develops Code as World itself across state induction, generative proxy rendering and 3D world construction. | [PDF](https://arxiv.org/abs/2609.35432) |
| `2026` | **AI for Games in the Foundation Model Era** | It covers games broadly, including learned game-world models and AI-assisted development. Here games are one domain among several, and the focus is on game rules and worlds written as executable code. | [PDF](https://arxiv.org/abs/2609.16679) |
| `2026` | **A Functional Taxonomy of World Models** | High-level functional taxonomy from World Labs; our survey adds formal read/write contracts, Code WM mechanisms, and cross-stage evaluation diagnostics. | [PDF](https://worldlabs.ai/blog/taxonomy-of-world-models) |
| `2026` | **Agentic Visual Generation: From Generative Models to Agentic Control** | Covers agentic visual creation broadly; our survey focuses on persistent interactive world state, runtime execution, and closed-loop simulation. | [PDF](https://arxiv.org/abs/2609.06758) |
| `2026` | **Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence** | It maps evaluation benchmarks for predictive embodied world models versus direct VLA policies. Here robotics is one validation domain, and the focus is on executable world programs, persistent state and counterfactual verifiability. | [PDF](https://arxiv.org/abs/2609.29669) |
| `2026` | **From Generation to Simulation: How Far Are World Models from Being True Simulators?** | It asks how far latent, video and joint-embedding world models are from simulators. Code world models take the opposite route: they start from an executable simulator-like substrate with explicit state, and this survey studies how that substrate is induced, built and rendered. | [PDF](https://arxiv.org/abs/2608.23070) |
| `2026` | **From Pixels to States: Rethinking Interactive World Models as Game Engines** | It argues that video world models should recover the explicit state loop of game engines. Code-as-World methods keep that loop in executable code and use video models only to render it; this survey compares how much of the loop code owns. | [PDF](https://arxiv.org/abs/2607.14076) |
| `2026` | **A Definition and Roadmap for World Models** | Broad definition and roadmap across general world models; our survey focuses on programmable and code world models where explicit state, rules, and neural rendering share authority. | [PDF](https://arxiv.org/abs/2607.06401) |
| `2026` | **Agentic Environment Engineering for Large Language Models: A Survey of Environment Modeling, Synthesis, Evaluation, and Application** | It treats environments as training infrastructure for agents. Here an environment matters only when its code acts as a world model, predicting or simulating how the world evolves; benchmarks and synthetic task environments are secondary. | [PDF](https://arxiv.org/abs/2606.12191) |
| `2026` | **Bridging the Agent-World Gap: Text World Models for LLM-based Agents** | It covers textual environments and treats code-as-world-model as one construction paradigm. Here code-as-world is the subject itself, extended from text and symbolic states to whitebox worlds with generative rendering and full 3D worlds. | [PDF](https://arxiv.org/abs/2606.09032) |
| `2026` | **World Action Models: A Survey** | Focuses on unified world-action policy models; our survey analyzes modular state substrates, executable dynamics, and rendering interfaces. | [PDF](https://arxiv.org/abs/2606.20781) |
| `2026` | **Towards Interactive Video World Modeling: Frontiers, Challenges, Benchmarks, and Future Trends** | It centers on action-conditioned video and 3D generative world models. Here executable code is the world substrate, and video generators appear as optional state-conditioned renderers. | [PDF](https://arxiv.org/abs/2606.01164) |
| `2026` | **World Models: A Comprehensive Survey of Architectures, Methodologies, Reasoning Paradigms, and Applications** | It surveys broad learned world models along architecture, method family, reasoning strategy and domain. Our survey focuses specifically on world models where executable code carries world state, rules or 3D structure. | [PDF](https://arxiv.org/abs/2606.00133) |
| `2026` | **Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond** | It organizes world models by capability level and law regime across 400+ works, with code-based models as one implementation among many. Here the organizing question is what executable code carries in the world, with adjacent systems retained as mechanism comparisons. | [PDF](https://arxiv.org/abs/2604.22748) |
| `2026` | **A Mechanistic View on Video Generation as World Models: State and Dynamics** | Examines implicit state inside video generators; our survey contrasts implicit backbones with explicit programmatic state and gated writeback. | [PDF](https://arxiv.org/abs/2601.17067) |
| `2025` | **3D and 4D World Modeling: A Survey** | Centers on 3D/4D spatial representations and generative geometry; our survey integrates 3D/4D substrates into executable dynamics, rendering contracts, and closed-loop writeback. | [PDF](https://arxiv.org/abs/2509.07996) |
| `2025` | **3D Scene Generation: A Survey** | Scene-generation coverage complements the executable state, dynamics, rendering and feedback focus of this collection. | [PDF](https://arxiv.org/abs/2505.05474) |
| `2025` | **LLMs as Planning Formalizers: A Survey for Leveraging Large Language Models to Construct Automated Planning Models** | It covers one corner of the WorldCoder-type line: symbolic planning models written from language. Here planning formalization provides background; the technical focus is visual, interactive code worlds organized by state, dynamics, rendering, and feedback. | [PDF](https://arxiv.org/abs/2503.18971) |
| `2023` | **Model-based Reinforcement Learning: A Survey** | Classical MBRL survey centered on latent/tabular planning; our survey addresses interactive visual and programmable world simulators. | [PDF](https://doi.org/10.1561/2200000086) |

</details>

<!-- RELATED:END -->

<a id="contributing"></a>
## Contributing & Contact

We welcome paper suggestions, metadata corrections, benchmark additions, and research collaborations.

- **Add or update papers:** Follow the [contribution guide](CONTRIBUTING.md) or [open an issue](https://github.com/FreedomIntelligence/Awesome-Code-World-Model/issues/new).
- **Collaborations & inquiries:** Feel free to reach out to [@YihDu](https://github.com/YihDu) and [@MichaelCao0](https://github.com/MichaelCao0).

<details>
<summary><strong>Maintainer notes: local build &amp; source policy</strong></summary>

The collection is generated from [data/papers.json](data/papers.json). To regenerate and validate locally:

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
```

Records link to primary arXiv, DOI, or official proceedings pages. Paper titles and method aliases are stored separately. Dates follow the source metadata; conference years may differ. Review depth and paper-specific experimental conditions are available in the [annotated catalogue](docs/catalogue.md) and [review protocol](docs/review-protocol.md).

| Similar names | Distinction |
|---|---|
| Code2World / Code2Worlds | GUI observation prediction / 4D simulation generation |
| Web World Models / WebWorld | Code-defined persistent worlds / learned web simulation / browser-based code verification; three separate sources |
| WorldCoder / WorldCoder-Bench | Model-based agent / 3D world-synthesis benchmark |
| TheoryCoder / TheoryCoder-2 | Method aliases; their exact publication titles are retained in the bibliography |
| OneLife / General Game Playing | Stochastic dynamics from exploration / executable models from game rules and trajectories |
| FAIR CWM | Neural modeling of computational execution and code generation |

Related preprints are linked in the structured data. Counts describe bibliographic source records, with core methods, historical lineage, enabling representations, benchmarks, and comparators labeled in the annotated catalogue.

</details>

<a id="about-this-initiative"></a>
## About This Initiative

This repository is part of an ongoing research initiative on Code World Models, bringing together researchers interested in executable world representations, programmable dynamics, and interactive world generation.

We aim to contribute a series of open research efforts, including surveys, benchmarks, and new modeling approaches, and welcome discussions and collaborations with the broader research community.

<a id="citation"></a>
## Citation

If you find this survey or literature collection useful in your research, please consider citing:

```bibtex
@article{freedomai2026programmable,
  title   = {Toward Programmable World Models: State, Dynamics, and Rendering Beyond Video Generation},
  author  = {FreedomAI Team},
  year    = {2026},
  url     = {https://freedomintelligence.github.io/Awesome-Code-World-Model/}
}
```

<a id="acknowledgements"></a>
## Acknowledgements

We gratefully acknowledge [Yankai Chen](https://yankai-chen.github.io/) for guidance and support of this research initiative.

<p align="center"><a href="#code-world-models">Back to top ↑</a></p>
