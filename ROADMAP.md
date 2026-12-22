---
kind: roadmap
id: cairn-roadmap
title: Cairn roadmap
lang: en
status: draft
---

# Cairn roadmap

[Tiếng Việt](ROADMAP.vi.md)

Cairn starts with mathematics, statistics, and classical machine learning, then branches into model development, intelligent systems, production engineering, and research. This review draft maps the 27 domains and their entry dependencies. See the [learning overview](docs/learning-overview.md) for lesson blocks, provisional counts, and lab ideas.

Domain IDs are stable. Domains `00`–`19` form the baseline, and `20`–`26` are proposed extensions. An entry dependency means that the relevant foundation is needed for the core work of that domain. Individual lessons will specify the exact prerequisite and depth.

## First learning path

| Order | Work | Checkpoint evidence |
| --- | --- | --- |
| 1. Workspace readiness | Use the necessary parts of `00` for Python, NumPy, Git, and repeatable runs. | Re-run a small exercise from a clean environment and record the command, inputs, and expected result. |
| 2. Mathematical and statistical foundations | Study vectors, projections, gradients, probability, sampling, and uncertainty in `01`. Practice exploratory analysis and data checks from `20` in parallel. | [Mathematics checkpoint](domains/01-math-foundations/README.md#mathematics-checkpoint) with a derivation, a numerical check, and a simulation. |
| 3. Classical ML | Use `02` for regression, classification, baselines, and validation. Pull a small experimental-design exercise from `26` and evaluation concepts from `25` when the lab needs them. | [Classical ML checkpoint](learning-paths/01-core-foundations-and-ml.md#classical-ml-checkpoint) with a tested baseline and a held-out evaluation. |
| 4. Review and choose a branch | Review what can be explained, implemented, and evaluated independently. Choose an extension based on the evidence and interests that emerge. | Link the derivation, runnable code, tests, and evaluation report to the relevant lesson IDs. |

The initial goal is L2 for supporting theory and L3 for selected implementations and evaluations. Set the study calendar after confirming weekly availability.

## Domain map

### Foundations

| ID | Domain and scope | Entry dependencies |
| --- | --- | --- |
| 00 | **Setup and tooling.** Python, NumPy, Git, environments, testing, debugging, and repeatable runs. | — |
| 01 | **Mathematical foundations.** Linear algebra, calculus, probability, statistical inference, optimization, and numerical stability. | 00 |
| 20 | **Data science, analytics, and BI.** SQL, exploratory analysis, metric definitions, data quality, dashboards, and causal reasoning. | 00. Use 01 for inference. |

### Data and model development

| ID | Domain and scope | Entry dependencies |
| --- | --- | --- |
| 02 | **Machine learning fundamentals.** Data splits, baselines, regression, classification, ensembles, unsupervised learning, and validation. | 01. Use exploratory analysis from 20 alongside. |
| 03 | **Deep learning core.** Networks, backpropagation, optimization, training diagnostics, and representation learning. | 02 |
| 04 | **Computer vision.** Image pipelines, classification, detection, segmentation, and visual evaluation. | 03 |
| 05 | **Natural language processing.** Tokenization, lexical baselines, text representations, sequence models, and text evaluation. | 02. Use 03 for neural sequence models. |
| 06 | **Speech and audio.** Signals, spectrograms, recognition, synthesis, and streaming audio. | 01, 03 |
| 09 | **Reinforcement learning.** Bandits, sequential decisions, value and policy learning, and evaluation in simulation. | 01. Use 03 for deep RL. |
| 21 | **Data engineering.** Ingestion, storage, transformations, orchestration, streaming, and data quality. | 00. Apply 20 where analytical definitions shape the pipeline. |

### Generative and intelligent systems

| ID | Domain and scope | Entry dependencies |
| --- | --- | --- |
| 07 | **Transformers.** Attention, masking, positional representations, architectures, and training objectives. | 03. Use relevant language examples from 05. |
| 08 | **Generative AI.** Latent models, autoregressive generation, diffusion, and generative evaluation. | 03. Use 07 for Transformer-based work. |
| 10 | **LLMs from scratch.** Corpus preparation, tokenization, pretraining, decoding, and adaptation. | 07. Use 09 for RL-based alignment lessons. |
| 11 | **LLM engineering and RAG.** Model integration, structured output, retrieval, grounding, and application evaluation. | 07 at conceptual depth. Use 05 for lexical retrieval foundations. |
| 12 | **Multimodal AI.** Cross-modal representations, alignment, fusion, and evaluation across input types. | 07 and a relevant modality from 04–06. |
| 13 | **Tools and protocols.** Interface contracts, client and server integration, transports, and interoperability. | 00 |
| 14 | **Agent and harness engineering.** Tool use, execution loops, state, control boundaries, traces, and evaluation. | 11, 13 |
| 15 | **Autonomous systems.** Persistent execution, scheduling, supervision, checkpoints, and recovery. | 14 |
| 16 | **Multi-agent systems and swarms.** Delegation, coordination, shared state, and trade-off evaluation. | 14. Use 15 for persistent autonomous workers. |
| 22 | **Decision engineering.** Utility, asymmetric costs, uncertainty, sensitivity, and human review policies. | 01. Apply 02 for model-backed policies. |

### AI systems and production engineering

| ID | Domain and scope | Entry dependencies |
| --- | --- | --- |
| 17 | **Infrastructure and production.** Architecture, containers, distributed primitives, capacity, and failure recovery. | 00. Use a model from the selected path in deployment labs. |
| 18 | **Ethics, safety, and alignment.** Responsible use, privacy, oversight, governance, and safety evaluation. | Apply basic principles from the start. Use 02 and the chosen model family for applied evaluation. |
| 23 | **AI compute and inference optimization.** Hardware and memory, profiling, batching, precision, and inference benchmarks. | 17 and a runnable model from 02 or 03. |
| 24 | **ML engineering, MLOps, and LLMOps.** Model serving, versioning, release gates, monitoring, and lifecycle automation. | 02, 17, and relevant pipeline work from 21. Use 11 for LLMOps. |
| 25 | **AI evaluation and observability.** Evaluation sets, slices, regressions, tracing, and failure attribution. | 02 for model evaluation. Use 11, 14, or 17 when evaluating those systems. |

### Research and integration

| ID | Domain and scope | Entry dependencies |
| --- | --- | --- |
| 19 | **Capstone projects.** Scope, build, evaluate, and operate an integrated system. | The chosen path's entry checkpoint, relevant evaluation from 25, and a project-specific review from 18. |
| 26 | **Research methodology and experimentation.** Hypotheses, controls, ablations, replication, and reporting uncertainty. | 01 for experimental analysis. Add the domain knowledge needed for the research question. |

## Parallel branches after the core

| Branch | Suggested progression |
| --- | --- |
| Deep learning and modalities | Start with `03`. Choose vision `04`, NLP `05`, or audio `06`. Use `07` for attention-based architecture, `08` for generative methods, and `12` when combining modalities. Lexical NLP in `05` can start after `02`. |
| LLM applications and agents | Study the relevant Transformer concepts in `07` before `11`. Study `13` in parallel. Bring `11` and `13` together in `14`, then choose persistent autonomy in `15` or coordination in `16`. Use `10` for the model-building branch. |
| Data and production | Study `21` and `17` in parallel once setup is ready. Connect them to model delivery in `24`. Use `23` when compute becomes a constraint and `25` to measure quality and reliability. |
| Decisions and research | Use `22` for decisions under uncertainty, `09` for sequential policies, and `26` for experimental design. Choose a small question before defining an integrated project in `19`. |

## Scope and order review

| Decision | Rationale |
| --- | --- |
| Keep the 20 baseline domains and review the seven extensions as separate tracks. | The baseline covers the full model-to-system range. The extensions make analytics, data pipelines, decisions, compute, operations, evaluation, and research easier to locate and track. |
| Put selected analytics and evaluation work in the first ML labs. | Data quality, leakage, validation, and uncertainty affect the first model comparison. Larger dashboards, tracing systems, and experimental programs can follow later. |
| Give each overlapping topic an owner and link applied examples. | `01` owns statistical inference, `02` validation for classical ML, and `25` cross-system evaluation. `17` owns infrastructure, `23` measured compute optimization, and `24` the model lifecycle. `26` owns experimental design. |
| Keep application engineering, model training, and agent coordination as distinct branches. | An application can begin after the relevant model concepts. Training a language model requires deeper architecture knowledge, and productive coordination builds on a reliable single-agent loop. |
| Select capstones by capability and evidence. | Scope a project around the branch already studied and the evidence it can produce. Use suitable safety and reproducibility checks throughout. |

Before drafting each domain, confirm its required lessons, target depth, and exit checkpoint. Keep shared material in its owning domain and link to it from the paths that need it.
