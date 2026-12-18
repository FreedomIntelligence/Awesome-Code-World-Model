# Incremental Ingestion · 2026-12-18

19 verified Tier-1 arXiv sources added onto the 476-source corpus (`495` total: `data/papers.json`, `data/readme.zh-CN.json`, `data/classification.json`, `data/reading-view.json`).

| ID | Alias / Title | Date | Depth |
|---|---|---|---|
| [`2612.26709`](#p-2612-26709) | **AuraWorld** — AuraWorld: An Agent Harness for Self-Evolving Code to World | 2026-12-16 | `A` |
| [`2612.25832`](#p-2612-25832) | **WorldMax** — WorldMax: Agentic Long Video Generation from a Code World | 2026-12-16 | `A` |
| [`2612.24569`](#p-2612-24569) | **Design2Real** — Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans | 2026-12-15 | `A` |
| [`2612.24488`](#p-2612-24488) | **Film World Model** — Film World Model: Films as Observations of Executable Worlds | 2026-12-15 | `A` |
| [`2612.22396`](#p-2612-22396) | **HiDream-A1** — HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds | 2026-12-14 | `A` |
| [`2612.20739`](#p-2612-20739) | **EvolveWM** — EvolveWM: Sustaining Continuous World State Evolution in World Models | 2026-12-13 | `A` |
| [`2612.25288`](#p-2612-25288) | **Agentic Articulated Motion** — Agentic Programming of Articulated Motion for Video Authoring and Editing | 2026-12-15 | `A` |
| [`2612.17071`](#p-2612-17071) | **DriveVerse** — DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation | 2026-12-10 | `A` |
| [`2612.13678`](#p-2612-13678) | **Program2Video** — Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation | 2026-12-08 | `A` |
| [`2611.38151`](#p-2611-38151) | **VideoRSI** — VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation | 2026-11-27 | `A` |
| [`2612.13621`](#p-2612-13621) | **SimNet++** — SimNet++: From Real Captures to Physically Interactive Worlds | 2026-12-08 | `A` |
| [`2612.16144`](#p-2612-16144) | **Film2World** — Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning | 2026-12-10 | `A` |
| [`2612.11499`](#p-2612-11499) | **HoloCode** — HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation | 2026-12-07 | `A` |
| [`2612.25847`](#p-2612-25847) | **3DSceneBench** — 3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds? | 2026-12-16 | `A` |
| [`2612.22564`](#p-2612-22564) | **4DCodeArena** — 4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling | 2026-12-14 | `A` |
| [`2612.19738`](#p-2612-19738) | **CAESR-Bench** — CAESR-Bench: Benchmarking Coding Agents for Executable Scene Replication | 2026-12-12 | `A` |
| [`2611.41314`](#p-2611-41314) | **RIFT** — RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds? | 2026-11-30 | `A` |
| [`2612.17181`](#p-2612-17181) | **3D Coding Survey** — 3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications | 2026-12-10 | `A` |
| [`2612.11844`](#p-2612-11844) | **Coding2Anything** — Coding2Anything: Code as an Interface for Generation | 2026-12-06 | `A` |

## Per-source Records

<a id="p-2612-26709"></a>
### `2612.26709` · AuraWorld — AuraWorld: An Agent Harness for Self-Evolving Code to World

- **Source**: <https://arxiv.org/abs/2612.26709v1> (`2026-12-16`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `5.2, 6.1, 6.3`
- **Summary**: Agent harness for self-evolving code-to-world models: starting from a single reference image, coding agents author an executable world with validated task proxies and iteratively train a lightweight world-specific video diffusion adapter by reviewing and repairing generated proxy-video pairs.
- **Evidence notes**: Consistently outperforms existing code-driven and interactive video world models in control fidelity, world consistency, and overall visual quality.

<a id="p-2612-25832"></a>
### `2612.25832` · WorldMax — WorldMax: Agentic Long Video Generation from a Code World

- **Source**: <https://arxiv.org/abs/2612.25832v1> (`2026-12-16`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `3.1, 5.1, 6.3`
- **Summary**: Multi-agent long-form video generation framework backed by a persistent executable code world: divides conditioning into coarse proxy video (geometry/kinematics), reference images (static appearance), and text (semantics), and deterministically derives parallel vs. sequential shot dependencies from 3D foreground overlap.
- **Evidence notes**: Outperforms existing multi-shot pipelines on ViMax-Bench in long-horizon consistency, scheduling efficiency, and video quality.

<a id="p-2612-24569"></a>
### `2612.24569` · Design2Real — Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans

- **Source**: <https://arxiv.org/abs/2612.24569v1> (`2026-12-15`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `3.1, 5.1, 6.2`
- **Summary**: Couples a coding agent with a reference-to-video model around a verified editable 3D scene program compiled from 2D floor plans into Depth-UV-Front (DUVF) proxy videos, paired with region-routed reference conditioning and persistent 3D-ID object revisit memory.
- **Evidence notes**: Cuts camera pose errors by 42%–46% and doubles 3D layout mIoU (0.400 vs. 0.199) over LIFT across real indoor captures and 36 floor-plan designs.

<a id="p-2612-24488"></a>
### `2612.24488` · Film World Model — Film World Model: Films as Observations of Executable Worlds

- **Source**: <https://arxiv.org/abs/2612.24488v1> (`2026-12-15`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `3.1, 4.1, 5.1, 7.1 (B3)`
- **Summary**: Reformulates novel-to-film generation as coupled world execution and camera observation: compiles a dynamic world graph of evolving entity states into a unified-timeline 3D simulator producing camera-specific proxy observations for video synthesis, alongside the six-dimension SceneWorldBench persistence benchmark.
- **Evidence notes**: Introduces SceneWorldBench probing world persistence across six dimensions in continuous multi-shot scenes from single-scene to full-novel adaptation.

<a id="p-2612-22396"></a>
### `2612.22396` · HiDream-A1 — HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds

- **Source**: <https://arxiv.org/abs/2612.22396v1> (`2026-12-14`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `2.2, 4.1, 5.1, 6.2, 7.1 (B1)`
- **Summary**: Introduces HiDream-O1-Video and HiDream-A1; HiDream-A1 uses a coding agent to construct and modify executable environments (entity states, physical parameters, behavior rules) whose semantic rollouts guide video diffusion with entity-grounded World Memory, plus API World Bench (38 task families, 1,064 episodes).
- **Evidence notes**: API World Bench evaluates physical consistency, causal response, and counterfactual behavior across 38 task families and 1,064 episodes.

<a id="p-2612-20739"></a>
### `2612.20739` · EvolveWM — EvolveWM: Sustaining Continuous World State Evolution in World Models

- **Source**: <https://arxiv.org/abs/2612.20739v1> (`2026-12-13`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `3.3, 4.1, 6.1`
- **Summary**: Separates explicit world state evolution from visual generation via an executable world program that advances entity states with world time even during observation interruptions, bridging evolved states as proxy conditions to a frozen video generator with a dual-level program/observation verifier.
- **Evidence notes**: Demonstrates consistent gains in continuous state evolution across observation interruptions over multiple frozen video backbones without architectural changes.

<a id="p-2612-25288"></a>
### `2612.25288` · Agentic Articulated Motion — Agentic Programming of Articulated Motion for Video Authoring and Editing

- **Source**: <https://arxiv.org/abs/2612.25288v1> (`2026-12-15`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `4.1, 5.1, 6.2, 7.1 (B2)`
- **Summary**: Represents scene layout and articulated actor motion as an executable 3D program authored by a vision-tool-aided LLM agent and retained across localized edits before neural video rendering; introduces the ComplexMotionIndoors benchmark.
- **Evidence notes**: In user studies on ComplexMotionIndoors, raises generation prompt following from 81.9% to 91.5% and localized edit success from 21.0% to 78.1%.

<a id="p-2612-17071"></a>
### `2612.17071` · DriveVerse — DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation

- **Source**: <https://arxiv.org/abs/2612.17071v2> (`2026-12-10`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `4.3, 6.3, 7.1 (B4)`
- **Summary**: Agentic driving world model coupling VLM subagents, a traffic execution layer, and a controllable multi-view video generator inside an inner closed-loop interaction cycle and an outer experience-guided scenario-refinement loop; introduces the 90-scenario Waymo-grounded DriveVerse Benchmark.
- **Evidence notes**: Across 720 closed-loop rollouts on 90 Waymo-grounded compound-conflict scenarios, eight driving-policy configurations achieve only 20%–50% success.

<a id="p-2612-13678"></a>
### `2612.13678` · Program2Video — Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation

- **Source**: <https://arxiv.org/abs/2612.13678v1> (`2026-12-08`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `3.1, 5.1, 5.2`
- **Summary**: Controls video generation using compact visual programs in a domain-specific language (DSL) compiled and rasterized into previewable, editable control videos encoding identity, location, motion, timing, stacking order, and camera movement for a LoRA-adapted video diffusion transformer.
- **Evidence notes**: Trained solely on motion graphics yet generalizes to realistic videos and editing, lifting Wan 2.2 by +12 points on Physics-IQ Verified.

<a id="p-2611-38151"></a>
### `2611.38151` · VideoRSI — VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation

- **Source**: <https://arxiv.org/abs/2611.38151v1> (`2026-11-27`, `review_depth: abstract`)
- **Placement**: `code_as_world` · Repo parts: `4.1, 6.1, 6.3`
- **Summary**: Program-level 4D state verifier for code-to-video generation that executes each 3D scene program to check object and camera spatiotemporal constraints invisible to 2D VLM judges, driving rejection-sampling fine-tuning and verifier-gated harness evolution.
- **Evidence notes**: Verifies hard 4D proxy constraints before rendering; elevates a Qwen3.8-27B director toward frontier closed-source performance.

<a id="p-2612-13621"></a>
### `2612.13621` · SimNet++ — SimNet++: From Real Captures to Physically Interactive Worlds

- **Source**: <https://arxiv.org/abs/2612.13621v1> (`2026-12-08`, `review_depth: abstract`)
- **Placement**: `vibeworlding` · Repo parts: `3.1, 4.1, 6.1`
- **Summary**: Reconstructs all 1,006 ScanNet++ real-world multi-view captures into physically interactive editable part-based scene programs (objects, parts, joints, physical properties) via orchestrated MLLM agents with part-aware geometric alignment and observation-grounded physical refinement.
- **Evidence notes**: Covers all 1,006 ScanNet++ scenes with instance, part, articulation, material, and physical property annotations.

<a id="p-2612-16144"></a>
### `2612.16144` · Film2World — Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning

- **Source**: <https://arxiv.org/abs/2612.16144v1> (`2026-12-10`, `review_depth: abstract`)
- **Placement**: `vibeworlding` · Repo parts: `3.1, 6.1`
- **Summary**: Reconstructs a shared 3D world of scene geometry, human motion, and cameras from edited multi-shot films by pairing a VLM-authored programmable world with object-identity and setting-direction geometric constraints, point-cloud alignment, and video inpainting.
- **Evidence notes**: Restricts subsequent VLM refinement to unconstrained camera degrees of freedom to preserve measured intra-group geometric relations.

<a id="p-2612-11499"></a>
### `2612.11499` · HoloCode — HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation

- **Source**: <https://arxiv.org/abs/2612.11499v1> (`2026-12-07`, `review_depth: abstract`)
- **Placement**: `vibeworlding` · Repo parts: `3.1, 4.1`
- **Summary**: Code-centric multi-agent image-to-3D scene generation framework where Arranger, Modeler, and Refiner agents predict and visually refine executable Blender Python layout code with object identities and 3D transforms, optimized via GRPO rewards for executability and spatial alignment.
- **Evidence notes**: Trained on Blender Python datasets built from SAGE and 3D-FRONT with GRPO executability and spatial-alignment rewards.

<a id="p-2612-25847"></a>
### `2612.25847` · 3DSceneBench — 3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?

- **Source**: <https://arxiv.org/abs/2612.25847v1> (`2026-12-16`, `review_depth: abstract`)
- **Placement**: `benchmark` · Repo parts: `7.1 (B1)`
- **Summary**: Benchmarks whether coding agents can build one functional, versatile 3D simulated world supporting multiple activities without rebuilding: 49 whole-room scenes, 14,219 objects, 471 public tasks, and 36,871 hidden interaction tests checked against human-verified reference worlds.
- **Evidence notes**: Across 10 models, top performers score 79.3 on appearance and 62.1 on geometry but only 42.1 on functionality, completing ~25% of tasks in full.

<a id="p-2612-22564"></a>
### `2612.22564` · 4DCodeArena — 4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling

- **Source**: <https://arxiv.org/abs/2612.22564v1> (`2026-12-14`, `review_depth: abstract`)
- **Placement**: `benchmark` · Repo parts: `7.1 (B1)`
- **Summary**: Benchmarks coding agents on visually grounded executable 4D world modeling across 158 tasks (79 image-conditioned and 79 video-prefix continuations) in Blender, using a sealed verifier with 4,233 graded atomic checks separating World Construction from World Transition.
- **Evidence notes**: Combines deterministic Blender program checks with a fixed multi-view visual judge; identifies contact-rich physical causality as the hardest dimension.

<a id="p-2612-19738"></a>
### `2612.19738` · CAESR-Bench — CAESR-Bench: Benchmarking Coding Agents for Executable Scene Replication

- **Source**: <https://arxiv.org/abs/2612.19738v1> (`2026-12-12`, `review_depth: abstract`)
- **Placement**: `benchmark` · Repo parts: `7.1 (B1)`
- **Summary**: Benchmarks coding agents on building executable digital scene replicas across four axes—Reconstruction, Simulation, Control, and Diagnosis—spanning 60 tasks across 15 domains using deterministic executable quantitative tests without LLM judges.
- **Evidence notes**: Evaluates 11 coding-agent systems over 1,320 one-hour runs; best average scores reach 76.36/57.52/65.90/72.05 vs. lowest 39.16/14.99/2.89/17.81.

<a id="p-2611-41314"></a>
### `2611.41314` · RIFT — RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds?

- **Source**: <https://arxiv.org/abs/2611.41314v2> (`2026-11-30`, `review_depth: abstract`)
- **Placement**: `benchmark` · Repo parts: `7.1 (B4)`
- **Summary**: Benchmarks how faithfully coding agents reconstruct physically interactive 3D worlds from a single photograph across 100 tasks from 88 laser-scanned rooms in MuJoCo, Isaac Sim, and SAPIEN, measuring appearance, structure, interaction, reproducibility, and simulated/real Franka contact manipulation.
- **Evidence notes**: Top coding agents score 50.72–56.62/100 (~5x single-pass baselines), yet statically stable scenes still fail under robot contact; calibrated scenes lift zero-shot bimanual Franka success from 0.0% to 30.0%.

<a id="p-2612-17181"></a>
### `2612.17181` · 3D Coding Survey — 3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications

- **Source**: <https://arxiv.org/abs/2612.17181v2> (`2026-12-10`, `review_depth: abstract`)
- **Placement**: `survey` · Repo parts: `Related Surveys`
- **Summary**: Comprehensive survey of 3D coding spanning sketches, parametric CAD, procedural geometry, shaders, articulated physics, interactive scenes, and world-state transitions, cataloging 50 corpora and 71 benchmarks with a counterfactual edit-preservation protocol.
- **Evidence notes**: Concurrent related survey covering general 3D/4D program synthesis; complements our architectural focus on state-dynamics-rendering-writeback contracts in interactive world models.

<a id="p-2612-11844"></a>
### `2612.11844` · Coding2Anything — Coding2Anything: Code as an Interface for Generation

- **Source**: <https://arxiv.org/abs/2612.11844v2> (`2026-12-06`, `review_depth: abstract`)
- **Placement**: `survey` · Repo parts: `Related Surveys`
- **Summary**: Reviews the Coding2Anything paradigm across seven domains—including media production, interactive world building, and physical control—analyzing what generated code controls, how execution differs from task completion, and whether requirements persist across revisions.
- **Evidence notes**: Concurrent cross-domain survey on code-as-interface generation; our survey specializes in interactive programmable world models and their execution-rendering-writeback loop.
