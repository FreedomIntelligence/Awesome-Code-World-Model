# Code World Models

**From Executable Programs to Interactive World Simulation**

This is the home for the survey and its companion literature collection. The manuscript is in preparation; the resources below provide the current research questions, L0–L4 paradigm framework, organization, and evidence obligations.

## Publication links

| Resource | Link / live indicator |
|---|---|
| arXiv | — |
| Semantic Scholar citations | — |

The survey links and citation indicator are reserved for publication. Their URLs are currently empty in [data/survey-links.json](../data/survey-links.json); a Semantic Scholar paper link and live citation badge can be connected after a verified paper identifier is available.

## Central questions

1. What semantics does code carry in a world model, and how do transition, observation, and coupled programs fit together?
2. How are world programs acquired from specifications, interaction, and visual evidence, then verified and revised?
3. What evidence connects these design choices to world fidelity, persistent-state consistency, and agent utility?

## Survey structure & organization

The manuscript title is ***Code World Models: From Executable Programs to Interactive World Simulation***, connecting model-based agents that learn programs of unknown environments with code-driven generative visual worlds:

1. **§1–§2 Foundations & Genealogy** — Interactive world formulation ($s_{t+1} \sim F(s_t, a_t)$, $o_{t+1} \sim G(s_{t+1}, a_t)$), world program vs. executor vs. authoritative state, and scope boundaries.
2. **§3 World Modeling Paradigms (L0–L4)** — Five transition paradigms sorted by which component computes $s_{t+1}$: hand-written engines (L0), LLM next-state predictors (L1), agent-built code world models (L2), code + learned shared dynamics candidates (L3), and learned dynamics over pixels or explicit state (L4).
3. **§4–§6 Internal Mechanisms & Six Trade-offs (T1–T6)** — Representation and authoritative-state auditing (§4), observation contract $c_t = \Pi(s_t, v_t), o_t = R_\theta(c_t, h_t, r_t)$ and four feedback paths (§5), and dual-timescale state update vs. mechanism revision (§6).
4. **§7 Evaluation & Benchmarking (B1–B4)** — Four-level evaluation hierarchy (visual realization, executable interaction, causal dynamics, and world-model learning) paired with five evidence obligations.
5. **§8 Open Challenges** — Adaptive code/neural allocation, visual program induction, open-ended world expansion, runtime code–video reconciliation, and real-time scaling.

For browsing the 260+ curated sources by what code carries in the world, start with the [three-family taxonomy](coarse-taxonomy.md) and [paper master list](paper-master-list.md).

A related survey, [Video Generation Meets Agent Harness](https://arxiv.org/abs/2610.40191), reviews agent harnesses around video generation, agentic world modeling, and recursive self-improvement. Our scope is narrower and complementary: the code representation must carry executable dynamics, persistent state/rules, simulator extensions, or editable 3D-world construction.

## Read the framework

| Resource | What you will find |
|---|---|
| [Taxonomy & scope](taxonomy.md) | Semantic responsibilities, task roles, program origin, and lifecycle attributes |
| [Evaluation & evidence](evaluation.md) | Evaluation layers, benchmark targets, comparison controls, and research questions |
| [Survey outline / 中文大纲](survey-outline.md) | Chapter plan, narrative structure, and proposed figures and tables |
| [Review protocol](review-protocol.md) | Search perspectives, inclusion criteria, source review, and date conventions |

## Explore and cite the literature

- [Browse the paper collection](../README.md#paper-collection).
- [Read the annotated catalogue](catalogue.md) for scope labels, review depth, and evidence notes.
- [Download the BibTeX bibliography](../papers.bib) for the collected sources.
- [Use the structured metadata](../data/papers.json) for filtering and comparison.
- [Download the master-list CSV](../data/paper-master-list.csv) for one-row-per-source sorting and copy-paste.

The BibTeX file cites the collected sources. A citation for the survey itself will be added here with the manuscript release.

## Follow the project

Release announcements and collection updates appear on the [repository homepage](../README.md). Contributions and corrections follow the [contribution guide](../CONTRIBUTING.md).

[← Back to the collection](../README.md)
