# Incremental Ingestion · 2026-12-14

20 verified arXiv sources added onto the 455-source corpus (`data/papers.json`, `data/readme.zh-CN.json`, `data/classification.json`, `data/reading-view.json`).

| ID | Alias / Title | Date | Depth |
|---|---|---|---|
| [`2612.07016`](#p-2612-07016) | **EleNav** — EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model | 2026-12-04 | `A` |
| [`2612.07444`](#p-2612-07444) | **Building NYC with Agents** — Building New York City with Agents | 2026-12-03 | `A` |
| [`2611.40692`](#p-2611-40692) | **SceneWright** — SceneWright: Benchmarking Coding Agents on Multi-View Procedural 3D Modeling of Outdoor Scenes | 2026-11-30 | `A` |
| [`2612.08155`](#p-2612-08155) | **CS:WM** — CS:WM: A Coactive Code World Model for Multi-Agent Environments | 2026-12-02 | `A` |
| [`2612.10326`](#p-2612-10326) | **ST-CWM** — From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model | 2026-12-07 | `A` |
| [`2612.04169`](#p-2612-04169) | **DriveBlox** — DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory | 2026-12-02 | `A` |
| [`2612.11222`](#p-2612-11222) | **Seoul Drive Model** — Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds | 2026-12-07 | `A` |
| [`2611.38025`](#p-2611-38025) | **PlayRender** — PlayRender: Streaming Neural Rendering for Interactive Worlds | 2026-11-24 | `A` |
| [`2611.37049`](#p-2611-37049) | **FANE** — FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation | 2026-11-27 | `A` |
| [`2611.35782`](#p-2611-35782) | **MaLiang** — MaLiang: Painting Playable Game Worlds from Numbers | 2026-11-26 | `A` |
| [`2612.05419`](#p-2612-05419) | **InterPlay** — InterPlay: Bridging Physical Simulation and Flexible Video Generation | 2026-12-03 | `A` |
| [`2612.07890`](#p-2612-07890) | **CodeV** — CodeV: Taming Video Generation via Agentic Coding | 2026-12-04 | `A` |
| [`2612.06940`](#p-2612-06940) | **Code-As-Policy Generative** — Code-As-Policy Towards Agentic Generative Intelligence | 2026-12-04 | `A` |
| [`2612.10888`](#p-2612-10888) | **ProxyEditor** — ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies | 2026-12-07 | `A` |
| [`2612.03471`](#p-2612-03471) | **PhysVideo** — Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics | 2026-12-02 | `A` |
| [`2611.34457`](#p-2611-34457) | **ProxyGenBench** — ProxyGenBench: Benchmarking Proxy-Guided Video Generation | 2026-11-25 | `A` |
| [`2611.40848`](#p-2611-40848) | **ClayBench** — ClayBench: Evaluating Text-to-Clay-to-Video Generation | 2026-11-30 | `A` |
| [`2612.06538`](#p-2612-06538) | **TrajPhysBench** — TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation | 2026-12-03 | `A` |
| [`2610.15722`](#p-2610-15722) | **PhySimCode** — PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation | 2026-10-11 | `A` |
| [`2610.08720`](#p-2610-08720) | **WorldSolver** — WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation? | 2026-10-06 | `A` |

## Per-source Records

<a id="p-2612-07016"></a>
### `2612.07016` · EleNav — EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model

- **Source**: <https://arxiv.org/abs/2612.07016v1> (`2026-12-04`, `review_depth: abstract`)
- **Summary**: Uses a code world model both to generate diverse dynamic elevator social-navigation training worlds and at deployment time to predict pedestrian motion and correct unsafe actions before execution on a real wheeled-legged robot.
- **Evidence notes**: Achieves 94.6% success across 480 simulated worlds, 91.7% on 480 real-trajectory replays, and 56/60 real-robot trials.

<a id="p-2612-07444"></a>
### `2612.07444` · Building NYC with Agents — Building New York City with Agents

- **Source**: <https://arxiv.org/abs/2612.07444v1> (`2026-12-03`, `review_depth: abstract`)
- **Summary**: Equips coding agents with a structured domain harness and hierarchical building SDK to reconstruct real-world city buildings from maps and imagery into executable articulated 3D digital twins with semantic parts, operable joints, and interior floors, using harness evolving to distill frontier skills to low-cost agents.
- **Evidence notes**: Evaluated across thousands of real-world city buildings in New York City.

<a id="p-2611-40692"></a>
### `2611.40692` · SceneWright — SceneWright: Benchmarking Coding Agents on Multi-View Procedural 3D Modeling of Outdoor Scenes

- **Source**: <https://arxiv.org/abs/2611.40692v1> (`2026-11-30`, `review_depth: abstract`)
- **Summary**: Benchmarks coding agents on multi-view procedural 3D modeling of 50 script-built outdoor scenes (100 sparse-view and dense-video tasks) scored directly against exact metric Blender ground truth for layout, semantics, geometry, and appearance.
- **Evidence notes**: Evaluates 22 model-harness configurations; finds agents differ far more in metric 3D structure than 2D appearance and use <1% of dense video frames.

<a id="p-2612-08155"></a>
### `2612.08155` · CS:WM — CS:WM: A Coactive Code World Model for Multi-Agent Environments

- **Source**: <https://arxiv.org/abs/2612.08155v1> (`2026-12-02`, `review_depth: abstract`)
- **Summary**: Factorized Coactive Code World Model for multi-agent environments that separates executable multi-agent dynamics from per-observer visual synthesis to preserve causal consistency under concurrent actions and partial observability.
- **Evidence notes**: Addresses multi-agent concurrent actions where single-camera pixel world models lose causal consistency.

<a id="p-2612-10326"></a>
### `2612.10326` · ST-CWM — From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model

- **Source**: <https://arxiv.org/abs/2612.10326v1> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Spatiotemporal Code World Model (ST-CWM) that drives both robot simulation and video rendering from a single bounded editable task specification so visual synthesis preserves the spatial and temporal events triggering each robot action.
- **Evidence notes**: Targets coupled spatial-temporal requirements in indoor navigation and manipulation demonstrations.

<a id="p-2612-04169"></a>
### `2612.04169` · DriveBlox — DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory

- **Source**: <https://arxiv.org/abs/2612.04169v1> (`2026-12-02`, `review_depth: abstract`)
- **Summary**: Driving video world model conditioned on a code-defined blocks world specifying both traffic participants and static scene geometry, paired with instance-level memory that associates cached tokens with specific entities across long rollouts.
- **Evidence notes**: Addresses underspecified static backgrounds and frame-level memory growth in driving video simulators.

<a id="p-2612-11222"></a>
### `2612.11222` · Seoul Drive Model — Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds

- **Source**: <https://arxiv.org/abs/2612.11222v1> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Programmable driving world model grounding both the streets and dynamic traffic of Seoul by coupling an LLM agent that compiles what-if requests into traffic/signal simulation with street-grounded generative video rendering.
- **Evidence notes**: Extends real-city world grounding from static street appearance to reactive traffic flows and signal dynamics.

<a id="p-2611-38025"></a>
### `2611.38025` · PlayRender — PlayRender: Streaming Neural Rendering for Interactive Worlds

- **Source**: <https://arxiv.org/abs/2611.38025v1> (`2026-11-24`, `review_depth: abstract`)
- **Summary**: Streaming neural renderer sitting behind a game engine that rasterizes untextured 3D proxies—leaving motion and character contacts strictly to the engine while synthesizing game-quality video as the simulation unfolds.
- **Evidence notes**: Strict engine-authoritative proxy-to-video streaming renderer.

<a id="p-2611-37049"></a>
### `2611.37049` · FANE — FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation

- **Source**: <https://arxiv.org/abs/2611.37049v1> (`2026-11-27`, `review_depth: abstract`)
- **Summary**: Function-Aligned Neural Engine (FANE) for rule-consistent video game simulation, aligning neural interactive video generation with explicit game-rule functions to preserve playable rule consistency.
- **Evidence notes**: Targets rule consistency in playable video game simulation.

<a id="p-2611-35782"></a>
### `2611.35782` · MaLiang — MaLiang: Painting Playable Game Worlds from Numbers

- **Source**: <https://arxiv.org/abs/2611.35782v1> (`2026-11-26`, `review_depth: abstract`)
- **Summary**: Conditions a video diffusion transformer directly on a per-pixel integer Numerical Canvas (scene, characters, body parts, effects) via a 9.4M class-pooling encoder—bypassing proxy video rendering and streaming at 22 FPS on one GPU while reflecting live game-rule edits.
- **Evidence notes**: Distilled causal student streams at 22 FPS on a single GPU and lowers FVD from 391 to 154 on held-out recordings.

<a id="p-2612-05419"></a>
### `2612.05419` · InterPlay — InterPlay: Bridging Physical Simulation and Flexible Video Generation

- **Source**: <https://arxiv.org/abs/2612.05419v1> (`2026-12-03`, `review_depth: abstract`)
- **Summary**: Training-free framework where a VLM agent decides which scene components to simulate in a physics engine while letting a frozen video model complete unmodeled dynamics (humans, fluids, optics) via two-phase trajectory conditioning.
- **Evidence notes**: Explicitly shares transition authority between an executable physics simulator and a learned video generator.

<a id="p-2612-07890"></a>
### `2612.07890` · CodeV — CodeV: Taming Video Generation via Agentic Coding

- **Source**: <https://arxiv.org/abs/2612.07890v1> (`2026-12-04`, `review_depth: abstract`)
- **Summary**: Hierarchical coding-agent framework that constructs and verifies spatiotemporal 3D clay proxies to tame complex layouts, camera motion, and multi-entity dynamics for downstream video generation.
- **Evidence notes**: Two-stage hierarchical agentic clay-proxy authoring for video generation.

<a id="p-2612-06940"></a>
### `2612.06940` · Code-As-Policy Generative — Code-As-Policy Towards Agentic Generative Intelligence

- **Source**: <https://arxiv.org/abs/2612.06940v1> (`2026-12-04`, `review_depth: abstract`)
- **Summary**: Training-free framework in which coding MLLMs compile explicit scene states and state-transition programs to steer downstream generative models.
- **Evidence notes**: Applies code-compiled scene state and transition policies to agentic generative intelligence.

<a id="p-2612-10888"></a>
### `2612.10888` · ProxyEditor — ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies

- **Source**: <https://arxiv.org/abs/2612.10888v1> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Task-agnostic video editing framework that reconstructs edit-local executable 3D proxies to specify targeted geometric and motion edits before rendering consistent edited videos.
- **Evidence notes**: Applies edit-local executable 3D proxies to controllable video editing.

<a id="p-2612-03471"></a>
### `2612.03471` · PhysVideo — Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics

- **Source**: <https://arxiv.org/abs/2612.03471v1> (`2026-12-02`, `review_depth: abstract`)
- **Summary**: Simulate-render-measure video generation agent that verifies both the executable simulation program and whether tracked motion in the rendered video matches the simulated trajectory, cutting generator calls while outperforming learned judges.
- **Evidence notes**: Passes 11.6–17.9 points more single-event tasks under an independent measurer using 1.3–2.7 generator calls instead of 8.

<a id="p-2611-34457"></a>
### `2611.34457` · ProxyGenBench — ProxyGenBench: Benchmarking Proxy-Guided Video Generation

- **Source**: <https://arxiv.org/abs/2611.34457v1> (`2026-11-25`, `review_depth: abstract`)
- **Summary**: Benchmarks proxy-guided video generation across 312 cases (60 scenes) on three interacting requirements—preserving proxy structure, completing missing details/fixing proxy artifacts, and binding text/image/audio conditions—revealing trade-offs between proxy detail and completion.
- **Evidence notes**: Evaluates five video generators with verified case-specific checklists under controlled proxy-fidelity variations.

<a id="p-2611-40848"></a>
### `2611.40848` · ClayBench — ClayBench: Evaluating Text-to-Clay-to-Video Generation

- **Source**: <https://arxiv.org/abs/2611.40848v1> (`2026-11-30`, `review_depth: abstract`)
- **Summary**: Benchmarks the two-stage Text-to-Clay-to-Video (T2C + C2V) code-then-paint pipeline, separating upstream coding-agent 3D clay layout authoring failures from downstream clay-to-video rendering failures.
- **Evidence notes**: Directly evaluates staging, occlusion order, camera motion, and event timing in two-stage clay-proxy video generation.

<a id="p-2612-06538"></a>
### `2612.06538` · TrajPhysBench — TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation

- **Source**: <https://arxiv.org/abs/2612.06538v1> (`2026-12-03`, `review_depth: abstract`)
- **Summary**: Simulation-grounded trajectory-level benchmark that authors every test case in a physics simulator before rendering prompts, pairing even text-only prompts with ground-truth physical trajectory families to catch motion glitches missed by MLLM judges.
- **Evidence notes**: Replaces categorical human/MLLM scoring with simulator-backed trajectory-level physical verification.

<a id="p-2610-15722"></a>
### `2610.15722` · PhySimCode — PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation

- **Source**: <https://arxiv.org/abs/2610.15722v1> (`2026-10-11`, `review_depth: abstract`)
- **Summary**: Benchmark and evaluation method for physics video-to-code generation, testing whether MLLMs can infer governing physical laws and quantitative parameters from motion videos and regenerate executable simulations.
- **Evidence notes**: Separates verbal video captioning from executable physical-law recovery and parameter identification.

<a id="p-2610-08720"></a>
### `2610.08720` · WorldSolver — WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?

- **Source**: <https://arxiv.org/abs/2610.08720v1> (`2026-10-06`, `review_depth: abstract`)
- **Summary**: Benchmarks whether LLM coding agents can identify physical models and synthesize executable numerical solvers that accurately simulate complex physical dynamics over time.
- **Evidence notes**: Evaluates end-to-end solver synthesis rather than calling prebuilt game-engine physics.
