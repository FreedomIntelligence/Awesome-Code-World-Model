# Taxonomy & scope

The [README](../README.md#contents) centers on **Code World Models**. Its Sec 2–7 organization follows the agreed survey outline; each source is placed by its contribution.

| Part | Reading focus |
|---|---|
| Sec 2 · Foundations and Paradigm Evolution | Definitions, scope, three-stage overview and execution formalization |
| Sec 3 · World State Substrates | Program state, geometry, granularity and persistence |
| Sec 4 · World Dynamics and Control | Program execution, learned dynamics, semantic control and state authority |
| Sec 5 · Generative Neural Rendering | Conditioning, memory, training, streaming and proxy leakage |
| Sec 6 · Closing the Loop | Feedback, gated writeback, editing, save/load and live steering |
| Sec 7 · Evaluation and Benchmarks | B1–B4 targets, protocols and limitations |

The four technical parts are Sec 3–6. A source can appear in several parts while remaining one record in `data/papers.json`. `data/reading-view.json` stores source IDs and their uses, including explicitly separated comparisons. Manuscript citations are recorded separately and do not automatically assign README positions.

The three-stage overview distinguishes end-to-end video models, code world models, and an emerging design combining native 3D/4D state, dynamics, neural rendering and semantic control. Component contributions do not establish that a complete system realizes that design.

The existing [coarse-family guide](coarse-taxonomy.md) and `data/classification.json` remain auxiliary metadata for the [master list](paper-master-list.md): WorldCoder-type dynamics, Code-as-World-type proxy worlds with generative rendering, and VibeWorlding-type agentic 3D construction. These are not an alternative README organization.

See [maintenance](literature/maintenance.md) for the single build command and [source review](literature/repo-check.md) for evidence and remaining limits.
