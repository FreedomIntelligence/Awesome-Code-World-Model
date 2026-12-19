# Incremental Ingestion · 2026-12-19 (Batch B)

14 verified arXiv sources (12 core CWM / proxy-rendering / programmatic-dynamics / agentic-3D works, 1 Sec 7 B3 state-memory benchmark, and 1 concurrent CWM survey; excluding Real2Sim/Real2Sim2Real papers) added onto the 508-source corpus (`522` total).

| ID | Alias / Title | Date | Depth |
|---|---|---|---|
| [`2612.28941`](#p-2612-28941) | **LotusTea-Bench** — LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models | 2026-12-17 | `A` |
| [`2612.29429`](#p-2612-29429) | **Hybrid Analytic Differentiability** — Hybrid Analytic Differentiability for Physics Simulation | 2026-12-17 | `A` |
| [`2612.27264`](#p-2612-27264) | **MoWorld-1.5** — MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds | 2026-12-16 | `A` |
| [`2612.28765`](#p-2612-28765) | **MosaicPFN** — MosaicPFN: Behavioral Operator Tables for Agent World Modeling | 2026-12-17 | `A` |
| [`2612.28018`](#p-2612-28018) | **COMET** — COMET: Compositional Memory for Temporally Consistent World Models | 2026-12-17 | `A` |
| [`2612.28870`](#p-2612-28870) | **PhyState** — PhyState: From RGB to Physics-Grounded 4D Latent World Models | 2026-12-17 | `A` |
| [`2612.01249`](#p-2612-01249) | **Code World Models Survey** — Code World Models: Architectures, Capabilities, and Evaluation | 2026-12-01 | `A` |
| [`2612.00969`](#p-2612-00969) | **WorldLifter** — WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image | 2026-12-01 | `A` |
| [`2612.11280`](#p-2612-11280) | **AutoSim** — Programmatic Discovery of Physical Dynamics | 2026-12-07 | `A` |
| [`2612.11712`](#p-2612-11712) | **Code Any Shape** — Code Any Shape: Feedforward 3D Program Generation from a Single Image | 2026-12-07 | `A` |
| [`2612.10313`](#p-2612-10313) | **PAGen** — PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation | 2026-12-07 | `A` |
| [`2612.00794`](#p-2612-00794) | **ProxyCam** — ProxyCam: Extreme-View Video Reshooting with Proxy Representation | 2026-12-01 | `A` |
| [`2612.17324`](#p-2612-17324) | **PhysHow** — PhysHow: Grounding Procedural Knowledge into Physical Experience | 2026-12-10 | `A` |
| [`2612.00846`](#p-2612-00846) | **ORCAs** — ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis | 2026-12-01 | `A` |

## Per-source Records

<a id="p-2612-28941"></a>
### `2612.28941` · LotusTea-Bench — LotusTea-Bench: Benchmarking Interaction-Induced State Memory in Video World Models

- **Source**: <https://arxiv.org/abs/2612.28941v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Benchmarks interaction-induced state memory in action-conditioned video world models across 1,947 instances and 53 task categories, separating target-revelation failures from historical state-recovery errors under extended histories and interference.
- **Evidence notes**: 1,947 instances across 53 categories supporting Text Control, Direct Action, and Visual Signals; across 15 VWM settings, highest Memory Score stays below 55.

<a id="p-2612-29429"></a>
### `2612.29429` · Hybrid Analytic Differentiability — Hybrid Analytic Differentiability for Physics Simulation

- **Source**: <https://arxiv.org/abs/2612.29429v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Introduces hybrid analytic differentiability for GPU-batched MuJoCo Warp, combining implicit differentiation of converged constraint solves (constant memory) with autodiff and custom analytic tree derivatives without altering forward dynamics.
- **Evidence notes**: Implements an opt-in backward pass in MuJoCo Warp for initial-value problems, trajectory optimization, and system identification without ad-hoc forward smoothing.

<a id="p-2612-27264"></a>
### `2612.27264` · MoWorld-1.5 — MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds

- **Source**: <https://arxiv.org/abs/2612.27264v1> (`2026-12-16`, `review_depth: abstract`)
- **Summary**: Reconstruction-native world model unifying panoramic initialization, semantic reasoning, exploratory navigation, geometric-memory view expansion, and outlier-corrected 3D Gaussian Splatting for persistent real-time navigable 3D worlds.
- **Evidence notes**: Pipeline combines MoPano-360, MoLM, MoNav, geometric-memory world generation, and MoSpace 3DGS reconstruction.

<a id="p-2612-28765"></a>
### `2612.28765` · MosaicPFN — MosaicPFN: Behavioral Operator Tables for Agent World Modeling

- **Source**: <https://arxiv.org/abs/2612.28765v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Prior-data fitted network that represents each object's finite local transition rule as a behavioral operator table, inferring interaction graphs and reusable per-object rules from partial traces in one forward pass.
- **Evidence notes**: Achieves 0.3749 mean NLL vs. 1.0070 for strongest external learned baseline across 16 cells, improving target prediction in all four transfer domains.

<a id="p-2612-28018"></a>
### `2612.28018` · COMET — COMET: Compositional Memory for Temporally Consistent World Models

- **Source**: <https://arxiv.org/abs/2612.28018v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Constructs compositional spatial memories from historical observations and predicts target-view memories injected via memory attention into a DiT backbone to preserve local detail and global consistency across long-horizon revisits.
- **Evidence notes**: Evaluated on Minecraft long-horizon exploration revisits and real-world scenes.

<a id="p-2612-28870"></a>
### `2612.28870` · PhyState — PhyState: From RGB to Physics-Grounded 4D Latent World Models

- **Source**: <https://arxiv.org/abs/2612.28870v1> (`2026-12-17`, `review_depth: abstract`)
- **Summary**: Forecasts physics-grounded 4D futures from single RGB frames in a compact 4D-supervised latent space, decoding future 3D point tracks, velocities, and collisions rather than pixels for downstream MPC.
- **Evidence notes**: Shows 4D supervision outperforms RGB reconstruction for forecasting latents; beats video-generation baseline on real-world rope manipulation MPC.

<a id="p-2612-01249"></a>
### `2612.01249` · Code World Models Survey — Code World Models: Architectures, Capabilities, and Evaluation

- **Source**: <https://arxiv.org/abs/2612.01249v1> (`2026-12-01`, `review_depth: abstract`)
- **Summary**: Survey of code world models coupling executable representations with generative video, organizing the field around six responsibilities assigned to code, comparing trade-offs against learned-transition models, and mapping benchmarks to failure attribution.
- **Evidence notes**: Concurrent CWM survey by Yuqi Li et al.; grounds task-dependent trade-offs via Coda-DaVinci and PairedStateBench.

<a id="p-2612-00969"></a>
### `2612.00969` · WorldLifter — WorldLifter: Photorealistic, Controllable, and Physics-Grounded Scene Generation from a Single Image

- **Source**: <https://arxiv.org/abs/2612.00969v2> (`2026-12-01`, `review_depth: abstract`)
- **Summary**: Turns a single real image into action-controllable robot interaction videos by simulating task-relevant objects in a physics engine and rendering them with a foundation video model grounded by 3D anchors, entity-centric memory, and cross-view attention.
- **Evidence notes**: Bridges partial physical simulation with video rendering without full-scene 3D reconstruction; improves downstream real-world robot policies.

<a id="p-2612-11280"></a>
### `2612.11280` · AutoSim — Programmatic Discovery of Physical Dynamics

- **Source**: <https://arxiv.org/abs/2612.11280v2> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Introduces programmatic regression and AutoSim, where coding agents write, execute, and iteratively revise readable physical simulation programs against empirical measurements, achieving lowest median terminal error on 9 of 20 physical datasets.
- **Evidence notes**: Manual audit confirms generated solvers implement inspectable physical terms and numerical schemes; lowest median terminal error on 9/20 physical datasets.

<a id="p-2612-11712"></a>
### `2612.11712` · Code Any Shape — Code Any Shape: Feedforward 3D Program Generation from a Single Image

- **Source**: <https://arxiv.org/abs/2612.11712v1> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Trains a vision-language model via SFT and hierarchical execution-grounded RL on 617K image-3D-code triplets (GeoFunc language, CAS-600K) to generate general-purpose editable 3D programs in a single forward pass, matching agent loops at ~200x lower cost.
- **Evidence notes**: Introduces GeoFunc, CAS-600K (617K triplets across 19.8K categories), and CAS-Bench; matches iterative render-and-compare agents at ~200x lower cost.

<a id="p-2612-10313"></a>
### `2612.10313` · PAGen — PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation

- **Source**: <https://arxiv.org/abs/2612.10313v1> (`2026-12-07`, `review_depth: abstract`)
- **Summary**: Policy-in-the-loop agentic 3D scene generation combining difficulty-aware structured scene planning, execution-grounded rollout diagnosis (standard vs. oracle), and constrained local scene editing to improve embodied navigation training efficiency.
- **Evidence notes**: Avoids full-scene regeneration via constrained local editing guided by policy rollout diagnosis across HM3D V1/V2 and HSSD.

<a id="p-2612-00794"></a>
### `2612.00794` · ProxyCam — ProxyCam: Extreme-View Video Reshooting with Proxy Representation

- **Source**: <https://arxiv.org/abs/2612.00794v1> (`2026-12-01`, `review_depth: abstract`)
- **Summary**: Uses an MLLM to construct coarse animated 3D-primitive proxies from source video and renders source/target proxy trajectories to LoRA-condition a video model for extreme-viewpoint video reshooting and controlled completion of revealed regions.
- **Evidence notes**: Analyzes how proxy simplification, perturbation, and proxy completion affect extreme-view camera control and newly revealed content.

<a id="p-2612-17324"></a>
### `2612.17324` · PhysHow — PhysHow: Grounding Procedural Knowledge into Physical Experience

- **Source**: <https://arxiv.org/abs/2612.17324v1> (`2026-12-10`, `review_depth: abstract`)
- **Summary**: Grounds written procedural guides into verified executable simulation environments (PhysHow-Studio, 500 environments) where coding agents author scenes, safety-constrained subgoals, and physical interaction rules until passing automated physical fail-to-pass checks.
- **Evidence notes**: Achieves >90% physical validity across 500 environments; raises unseen-task agentic policy success from 25.0% to 37.5% and improves real-world tube insertion.

<a id="p-2612-00846"></a>
### `2612.00846` · ORCAs — ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis

- **Source**: <https://arxiv.org/abs/2612.00846v1> (`2026-12-01`, `review_depth: abstract`)
- **Summary**: Orchestrated coding agents synthesize reusable task-and-motion-planning (TAMP) programs—task models, predicate tests, motion samplers, and trajectory checkers—from language and simulator state to generate demonstrations without further LLM calls.
- **Evidence notes**: 92.7% mean program success on LIBERO-PRO; generates 1,000 demonstrations/task in ~110 min with 85% mean real-world policy success.
