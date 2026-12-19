# Incremental Ingestion · 2026-12-19

13 verified arXiv sources (10 core CWM / proxy-rendering / simulation works, 2 Sec 7 benchmarks, and 1 streaming video WM comparator) added onto the 495-source corpus (`508` total).

| ID | Alias / Title | Date | Depth |
|---|---|---|---|
| [`2612.25010`](#p-2612-25010) | **CSVR** — CSVR: Code as a World Simulator, Video Models as Real-Time Renderers | 2026-12-15 | `A` |
| [`2612.14777`](#p-2612-14777) | **Object Anchor** — Object Anchor:Scaling Instance-Centric Generative Video Rendering | 2026-12-09 | `A` |
| [`2612.06925`](#p-2612-06925) | **OmniStage** — OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry | 2026-12-04 | `A` |
| [`2612.27224`](#p-2612-27224) | **NanoRelive** — NanoRelive: Interactive Video Replay in Real Time | 2026-12-16 | `A` |
| [`2612.24939`](#p-2612-24939) | **RehearseBot** — RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation | 2026-12-15 | `A` |
| [`2612.20635`](#p-2612-20635) | **ArtiLogic** — ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic | 2026-12-13 | `A` |
| [`2612.16566`](#p-2612-16566) | **PhysCoder** — PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery | 2026-12-10 | `A` |
| [`2612.10470`](#p-2612-10470) | **RoboCodeVerse** — RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation | 2026-12-07 | `A` |
| [`2612.23406`](#p-2612-23406) | **PhysAgentGym** — PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents | 2026-12-14 | `A` |
| [`2612.27210`](#p-2612-27210) | **CEVR** — Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness | 2026-12-16 | `A` |
| [`2612.29442`](#p-2612-29442) | **DriveMirror** — DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language | 2026-12-17 | `A` |
| [`2612.29238`](#p-2612-29238) | **WorldAtlas** — WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence | 2026-12-17 | `A` |
| [`2612.28590`](#p-2612-28590) | **RoboForcing** — RoboForcing: Streaming Action-Conditioned World Models across Embodiments | 2026-12-17 | `A` |

## Per-source Records

<a id="p-2612-25010"></a>
### `2612.25010` · CSVR — CSVR: Code as a World Simulator, Video Models as Real-Time Renderers

- **Source**: <https://arxiv.org/abs/2612.25010v1> (`2026-12-15`, `review_depth: abstract`)
- **Summary**: Maintains a persistent 3D code simulation projecting shaded coarse RGB video per camera to a causal LTX-2.5 real-time renderer (24 FPS on one H800), comparing shaded RGB, white mesh, and structural proxies and testing off-screen actions across viewpoint changes.
- **Evidence notes**: Achieves 0.70 px motion endpoint error with shaded RGB vs. 0.87 white mesh and 1.03 structural proxy; 24.01 FPS (1 H800) / 25.45 FPS (2 H800s).

<a id="p-2612-14777"></a>
### `2612.14777` · Object Anchor — Object Anchor:Scaling Instance-Centric Generative Video Rendering

- **Source**: <https://arxiv.org/abs/2612.14777v2> (`2026-12-09`, `review_depth: abstract`)
- **Summary**: Addresses cross-view and revisit appearance drift in proxy-conditioned generative video rendering by attaching a persistent spatial anchor to each object to maintain instance-centric correspondence across motion and camera revisits.
- **Evidence notes**: Targets instance-centric appearance correspondence in coarse-3D-to-video generative rendering.

<a id="p-2612-06925"></a>
### `2612.06925` · OmniStage — OmniStage: Directable Video Generation by Routing Unaligned Appearance References to Coarse 3D Geometry

- **Source**: <https://arxiv.org/abs/2612.06925v1> (`2026-12-04`, `review_depth: abstract`)
- **Summary**: Directable video generation framework that routes independently supplied, unaligned foreground and background appearance references directly onto coarse 3D geometry proxies without fragile intermediate keyframe pre-alignment.
- **Evidence notes**: Avoids multistage keyframe pre-alignment bottlenecks when binding unaligned object/background references to 3D geometry.

<a id="p-2612-27224"></a>
### `2612.27224` · NanoRelive — NanoRelive: Interactive Video Replay in Real Time

- **Source**: <https://arxiv.org/abs/2612.27224v1> (`2026-12-16`, `review_depth: abstract`)
- **Summary**: Stores captured scenes as an editable analytic Gaussian proxy plus compact scene tokens so one-step neural refinement delivers 43 FPS real-time interactive camera changes, moment revisits, and proxy-driven object editing.
- **Evidence notes**: Achieves 43 FPS novel-view replay with 20.9x throughput and 43% lower peak GPU memory than InSpatio 1.5.

<a id="p-2612-24939"></a>
### `2612.24939` · RehearseBot — RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation

- **Source**: <https://arxiv.org/abs/2612.24939v1> (`2026-12-15`, `review_depth: abstract`)
- **Summary**: Multi-agent framework that reconstructs observed robot scenes into resettable physical sandboxes grounded by formal task specifications to rehearse programs, check safety constraints, synchronize poses/physics via fast-slow updates, and promote verified repairs into reusable skills.
- **Evidence notes**: Reaches 75% vs. 40% on long-horizon manipulation tasks with 27% fewer real robot executions and 68.3% vs. 11.7% on ManiGuard.

<a id="p-2612-20635"></a>
### `2612.20635` · ArtiLogic — ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic

- **Source**: <https://arxiv.org/abs/2612.20635v1> (`2026-12-13`, `review_depth: abstract`)
- **Summary**: Automatically generates 3D interactive appliance assets equipped with physically executable control logic (operating modes and assembly-state dependencies) grounded in user manuals and product images.
- **Evidence notes**: Automates both articulated geometry and state-dependent device control logic from manuals.

<a id="p-2612-16566"></a>
### `2612.16566` · PhysCoder — PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery

- **Source**: <https://arxiv.org/abs/2612.16566v1> (`2026-12-10`, `review_depth: abstract`)
- **Summary**: Converts monocular real videos into physically grounded executable simulations via agentic algorithm discovery that jointly estimates geometry, object poses, camera parameters, and latent physical properties across diverse scenes.
- **Evidence notes**: Targets generalizable monocular video-to-simulation across occlusions and camera motion.

<a id="p-2612-10470"></a>
### `2612.10470` · RoboCodeVerse — RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation

- **Source**: <https://arxiv.org/abs/2612.10470v3> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Scales simulation-ready articulated 3D assets for robot manipulation by having a coding model write each asset as a program while a physics simulator verifies operability and provides quantitative feedback for iterative repair.
- **Evidence notes**: Demonstrates sharp verification-rate drops when removing physics-simulator feedback from the coding loop.

<a id="p-2612-23406"></a>
### `2612.23406` · PhysAgentGym — PhysAgentGym: Physical-Law Verifiers for Training Small Code-Reasoning Agents

- **Source**: <https://arxiv.org/abs/2612.23406v1> (`2026-12-14`, `review_depth: abstract`)
- **Summary**: Agentic code-execution gym for classical mechanics where models write Python physics simulations verified automatically against closed-form physical laws without human labels, enabling verifier-filtered rollouts to train a 7B coder matching frontier models.
- **Evidence notes**: Audit against withheld exact solutions confirms high-scoring trajectories match analytical physics; Qwen2.5-Coder-7B matches Sonnet 4.5 on held-out domains.

<a id="p-2612-27210"></a>
### `2612.27210` · CEVR — Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness

- **Source**: <https://arxiv.org/abs/2612.27210v1> (`2026-12-16`, `review_depth: abstract`)
- **Summary**: Explores code as an executable visual representation (CEVR) via an Image-to-Code-to-Image coding-agent harness that builds and verifies explicit objects, lights, and cameras in structured scene programs to bridge the photorealism gap.
- **Evidence notes**: Demonstrates verifiable, editable visual synthesis via structured scene code.

<a id="p-2612-29442"></a>
### `2612.29442` · DriveMirror — DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language

- **Source**: <https://arxiv.org/abs/2612.29442v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Benchmarks coding agents on constructing executable Blender dynamic driving scenes from video and language, testing separation of ego and participant motion, traffic interactions, and plausible off-camera trajectories.
- **Evidence notes**: Extends agentic 3D coding benchmarks from static rooms/objects to dynamic multi-participant driving scenes.

<a id="p-2612-29238"></a>
### `2612.29238` · WorldAtlas — WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence

- **Source**: <https://arxiv.org/abs/2612.29238v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Unified large-scale benchmark for world generation toward world intelligence, evaluating whether synthesized worlds maintain enduring states across viewpoints and time, obey physical dynamics, and respond faithfully to camera and action controls.
- **Evidence notes**: Unifies evaluation across video synthesis, camera-conditioned generation, and interactive world models.

<a id="p-2612-28590"></a>
### `2612.28590` · RoboForcing — RoboForcing: Streaming Action-Conditioned World Models across Embodiments

- **Source**: <https://arxiv.org/abs/2612.28590v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Streaming action-conditioned MoE video world model (30B total / 2.9B active) trained on 7,227 hours of human and robot videos via projected 2D hand/gripper trajectories and 4-step block-causal consistency distillation.
- **Evidence notes**: Retained as a non-code streaming video world model comparator; distilled 4-step generator outperforms its 40-step causal teacher by +0.45 dB median PSNR.
