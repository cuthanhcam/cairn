---
kind: overview
id: learning-overview
title: Cairn learning overview
lang: en
status: draft
---

# Cairn learning overview

[Tiếng Việt](learning-overview.vi.md)

This map covers **27 domains across five knowledge areas**. IDs 00–19 are the baseline. IDs 20–26 are proposed extensions under review.

**Start reading** with [01 Mathematics](#01-mathematical-foundations) and [02 Machine Learning](#02-machine-learning-fundamentals). Use the [roadmap](../ROADMAP.md) for study order, entry dependencies, and parallel branches. See the [repository structure](repository-structure.md) for file layout and evidence locations.

Lesson counts are provisional. The **Application and lab** column shows what each block helps the learner do. Confirm lesson counts and depth when designing individual lessons.

## Scope at a glance

| Knowledge area | Domain IDs | Domains | Initial emphasis |
| --- | --- | ---: | --- |
| [I. Foundations](#i-foundations) | 00, 01, 20 | 3 | Mathematical and statistical foundations at L2–L3. Use Python and data analysis in the first labs. |
| [II. Data and Model Development](#ii-data-and-model-development) | 02–06, 09, 21 | 7 | Classical ML and model evaluation at L3. Add deep learning and choose modality-specific work after the core. |
| [III. Generative and Intelligent Systems](#iii-generative-and-intelligent-systems) | 07, 08, 10–16, 22 | 10 | Survey at L1–L2. Choose deeper work after reviewing the foundation checkpoints. |
| [IV. AI Systems and Production Engineering](#iv-ai-systems-and-production-engineering) | 17, 18, 23–25 | 5 | Apply evaluation and reproducibility early. Reserve operating and scaling work for the relevant later path. |
| [V. Research and Integration](#v-research-and-integration) | 19, 26 | 2 | Practice experimental reasoning early. Run sustained research and capstones after the relevant prerequisites. |

## I. Foundations

### 00 Setup and Tooling

`domains/00-setup-and-tooling/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Reproducible workspace | 2 | Shell and files, Git, editor workflow, Python environments, dependency locking | Reproduce a small exercise from a fresh checkout with a documented command and expected result. |
| Python for scientific computing | 3 | Functions and types, iteration, NumPy arrays and broadcasting, tabular IO | Load a messy CSV, validate its columns, and compare a loop with a vectorized calculation. |
| Reliable implementations | 2 | Modules, tests, assertions, debugging, profiling, time and space complexity | Turn an exploratory script into a tested module and profile a slow operation. |

### 01 Mathematical Foundations

`domains/01-math-foundations/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Linear algebra | 5 | Vectors and matrices, norms and inner products, projections, linear systems, eigenvectors, SVD | Implement an orthogonal projection and a least-squares fit. Check the residual and explore nearly dependent features. |
| Calculus and automatic differentiation | 4 | Derivatives, partial derivatives, gradients, chain rule, Jacobians, finite differences | Derive the gradient of squared loss and check it numerically at several points. |
| Probability | 4 | Conditional probability and Bayes' rule, random variables, common distributions, expectation, variance, covariance | Simulate repeated samples, then compare empirical estimates with a calculation from the assumed distribution. |
| Statistics and inference | 5 | Sampling variability, estimation, likelihood, MLE and MAP, confidence intervals, hypothesis tests, bootstrap | Estimate an effect from simulated data. Check interval coverage across repeated experiments and explain the assumptions. |
| Optimization and numerical methods | 4 | Convexity, gradient descent, learning rates, conditioning, floating-point error and numerical stability | Fit the same objective at multiple input scales and explain changes in convergence. |
| Information theory | 2 | Entropy, cross-entropy, KL divergence | Compare predicted probability distributions with equal accuracy and explain how their losses differ. |

### 20 Data Science, Analytics, and BI

Proposed extension. `domains/20-data-science-analytics-and-bi/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Questions, metrics and data quality | 2 | Decision context, unit of analysis, KPI definitions, missingness, duplicates, sampling bias | Write a metric definition and audit a dataset before drawing any conclusions. |
| SQL and exploratory analysis | 3 | Joins, aggregation, window functions, distributions, segmentation and leakage checks | Build reproducible cohort and retention tables and reconcile them with raw event counts. |
| BI and communicating results | 2 | Dimensional modeling, dashboard design, uncertainty, data storytelling | Publish a compact dashboard and a memo describing the finding, uncertainty, and recommended action. |
| Causal reasoning for analytics | 2 | Confounding, selection effects, experiment design, association and intervention | Compare a naive group difference with a randomized or simulated experiment on the same question. |

## II. Data and Model Development

### 02 Machine Learning Fundamentals

`domains/02-ml-fundamentals/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Problem framing and baselines | 2 | Prediction target, splits, leakage, simple baselines, preprocessing pipelines | Define a prediction task and build a baseline with a split that respects time or groups. |
| Regression and classification | 4 | Linear and logistic regression, loss, regularization, decision thresholds, nearest neighbors and margins | Implement linear and logistic regression, compare with a library, and document generalization errors. |
| Trees and ensembles | 3 | Decision trees, bagging, random forests, gradient boosting, feature importance caveats | Compare a linear baseline and a tree ensemble on the same tabular task and inspect failure cases. |
| Unsupervised learning | 3 | PCA, clustering, anomaly detection, cluster stability and interpretation | Compare cluster assignments under different feature scales and report which findings are stable. |
| Validation and model selection | 4 | Cross-validation, tuning, class imbalance, metrics, calibration, bias–variance, time-series validation | Produce a model comparison with uncertainty, subgroup errors, and a threshold justified by the cost of mistakes. |

### 03 Deep Learning Core

`domains/03-deep-learning-core/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Neural networks from first principles | 3 | Neurons, layers, activations, forward pass, losses, backpropagation | Implement a small network and verify selected gradients by finite differences. |
| Training and diagnosis | 4 | Batching, optimizers, initialization, normalization, regularization, training curves and debugging | Train a small model, inject an intentional training error, then diagnose it from logged evidence. |
| Representations and transfer | 3 | Embeddings, autoencoders, contrastive objectives, transfer learning and probing | Compare a frozen representation and a small model trained from scratch under the same evaluation split. |

### 04 Computer Vision

`domains/04-computer-vision/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Images and classification | 3 | Image representation, convolution, augmentation, CNNs and transfer learning | Train a classifier and inspect errors by image quality, class, and augmentation regime. |
| Detection and segmentation | 3 | Bounding boxes, masks, IoU, mAP, pixel metrics and annotation quality | Evaluate a detector or segmenter on a small dataset and label recurring failure modes. |
| Video and deployment constraints | 2 | Frames and temporal signals, resolution and throughput, edge inference | Compare accuracy and inference latency at different input resolutions. |

### 05 NLP Foundations to Advanced

`domains/05-nlp-foundations-to-advanced/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Text preparation and lexical baselines | 3 | Normalization, segmentation, tokenization, n-grams, TF-IDF and lexical retrieval | Build a searchable text corpus and inspect failures caused by vocabulary and segmentation. |
| Text representations and sequence models | 3 | Word embeddings, sequence labeling, recurrent models, encoder–decoder models | Compare a lexical baseline and an embedding-based model for a classification or tagging task. |
| NLP evaluation | 2 | Task metrics, dataset splits, annotation consistency and multilingual error analysis | Evaluate on a held-out text set and group failures by language, length, or intent. |

### 06 Speech and Audio

`domains/06-speech-and-audio/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Signals and audio features | 3 | Sampling, aliasing, Fourier transform, spectrograms and mel features | Visualize the same signal under several sample rates and window sizes. |
| Speech recognition and synthesis | 3 | Audio encoders, alignment, transcription, WER, basic synthesis and evaluation | Measure transcription quality across noise levels and report changes in error types. |
| Streaming audio systems | 2 | Voice activity detection, chunking, latency and turn boundaries | Build a local streaming transcription demo and measure response delay and boundary errors. |

### 09 Reinforcement Learning

`domains/09-reinforcement-learning/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Sequential decision foundations | 3 | Bandits, Markov decision processes, rewards, returns and Bellman equations | Solve a small gridworld by planning and explain the effect of reward and discount changes. |
| Learning policies and values | 4 | Monte Carlo, temporal difference methods, Q-learning, policy gradients and actor–critic methods | Compare two learning approaches across seeds in a small simulated environment. |
| Evaluation and stability | 2 | Exploration, variance, reward design, off-policy pitfalls and reproducibility | Test a policy under an environment shift and document the gap between reward and desired behavior. |

### 21 Data Engineering

Proposed extension. `domains/21-data-engineering/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Ingestion and storage | 3 | Batch and event ingestion, schemas, partitions, columnar formats, warehouses and lakes | Ingest event data into a partitioned table and validate the schema and repeatability. |
| Transformation and orchestration | 3 | SQL transformations, data contracts, orchestration, backfills, logging and lineage | Build a scheduled transformation and demonstrate that a rerun leaves the results consistent. |
| Streaming and data quality | 3 | Event time, windows, late arrivals, deduplication, quality checks and recovery | Feed a stream with duplicates and late events, then reconcile the materialized result against a batch reference. |

## III. Generative and Intelligent Systems

### 07 Transformers Deep Dive

`domains/07-transformers-deep-dive/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Attention from scratch | 3 | Queries, keys, values, masking, scaled dot-product and multi-head attention | Compare a small attention implementation with a framework and test masked positions. |
| Transformer architectures | 3 | Positional representations, residual blocks, normalization, encoder and decoder variants | Assemble a small transformer block and trace tensor shapes, parameters, and masking. |
| Foundation model objectives | 2 | Pretraining objectives, transfer, scaling trade-offs and model families | Compare representations from small pretrained encoders on a constrained downstream task. |

### 08 Generative AI

`domains/08-generative-ai/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Generative objectives | 3 | Likelihood, latent variables, variational autoencoders, adversarial training and autoregressive generation | Fit a small generative model to synthetic data and inspect coverage of the target distribution. |
| Diffusion and conditioning | 3 | Forward noise process, denoising, schedulers, conditioning and sampling trade-offs | Train a toy denoiser and compare sample quality and run time across schedules. |
| Evaluation of generated outputs | 2 | Fidelity, diversity, failure modes, human criteria and automated metric limitations | Evaluate a small output set with a rubric and compare judgments across sampling settings. |

### 10 LLMs from Scratch

`domains/10-llms-from-scratch/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Tokenization and data preparation | 3 | Subword tokenization, corpus cleaning, deduplication, sequence packing and train–test contamination | Train a toy tokenizer and compare token efficiency across text types. |
| Pretraining and decoding | 4 | Causal language modeling, training loops, perplexity, decoding and sampling | Train a tiny language model and compare validation loss and decoding behavior at several settings. |
| Adaptation and alignment | 3 | Instruction tuning, parameter-efficient fine-tuning, preference data and alignment objectives | Evaluate a small model before and after adaptation with a fixed prompt set and examples of regressions. |

### 11 LLM Engineering and RAG

`domains/11-llm-engineering/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Model integration | 3 | Prompt design, structured output, API integration, token budgets and failure handling | Build a structured extraction workflow with typed output and validation. |
| Retrieval and grounding | 4 | Chunking, embeddings, lexical and hybrid search, reranking, context selection and citations | Build a document QA system and compare retrieval variants on labeled questions. |
| End-to-end evaluation and operation | 3 | Retrieval versus generation errors, groundedness, latency, cost and fallbacks | Create a regression set and report quality, cost, and latency after a retrieval change. |

### 12 Multimodal AI

`domains/12-multimodal-ai/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Cross-modal representations | 3 | Modality encoders, embeddings, contrastive alignment and paired data | Build image–text retrieval on a small dataset and inspect modality bias. |
| Fusion and multimodal models | 3 | Early and late fusion, cross-attention, vision–language inputs and modality routing | Compare two approaches to answering questions on images with text context. |
| Multimodal evaluation | 2 | Grounding, missing modalities, OCR and audio failure modes, evaluation slices | Create a small test set with missing or conflicting modalities and report failure categories. |

### 13 Tools and Protocols

`domains/13-tools-and-protocols/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Tool interfaces | 2 | Tool schemas, structured arguments, validation, errors, and results | Build a typed interface for a small local utility and test invalid inputs. |
| Model Context Protocol and integrations | 3 | Clients, servers, tools, resources, transport, capabilities, and lifecycle | Connect a sandboxed client to a local server and verify tool discovery and input validation. |
| Interoperability and boundaries | 2 | Compatibility, timeouts, permissions, and version changes | Exercise a mock integration against a changed schema and document compatible and incompatible behavior. |

### 14 Agent and Harness Engineering

`domains/14-agent-engineering/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Agent execution | 3 | Agent loops, tool schemas, state transitions, planning and workflow boundaries | Build a bounded tool-using workflow with a fixed task set and explicit exit conditions. |
| Harness and reliability | 4 | Context management, permissions, human approvals, trace capture, retries, timeouts and budgets | Test the workflow with failed tools and interrupted runs, then compare traces and final state. |
| Agent evaluation | 2 | Task success, trajectory scoring, regression sets and cost per completed task | Evaluate identical tasks with and without a tool and explain the difference in success and cost. |

### 15 Autonomous Systems

`domains/15-autonomous-systems/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| State, planning, and execution | 3 | Persistent state, planning loops, event-driven operation, and stop conditions | Build a small scheduler with explicit states and a bounded run. |
| Supervision and recovery | 3 | Budgets, checkpoints, retries, interruption handling, and human oversight | Simulate an interrupted job and verify that resuming preserves results and budget limits. |
| Evaluation over time | 2 | Long-running task success, duplicate effects, recovery time, and auditability | Compare uninterrupted and interrupted runs on the same workloads. |

### 16 Multi-Agent Systems and Swarms

`domains/16-multi-agent-and-swarms/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Coordination and communication | 3 | Roles, delegation, shared state, message protocols, and orchestration | Compare a single worker and coordinated workers on a bounded scheduling simulation. |
| Collaboration patterns | 3 | Supervisor hierarchies, peer coordination, swarm patterns, and conflict handling | Compare centralized and decentralized coordination on the same workload. |
| Trade-off evaluation | 2 | Coordination overhead, duplicate work, reliability, and human oversight | Report when delegation improves outcomes and when coordination costs dominate. |

### 22 Decision Engineering

Proposed extension. `domains/22-decision-engineering/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Decision theory | 3 | Utility, expected value, losses, decision thresholds and risk preferences | Choose between actions under unequal false-positive and false-negative costs. |
| Decisions under uncertainty | 3 | Bayes decisions, sensitivity analysis, value of information and scenarios | Build a decision model and identify which uncertain input could change the recommendation. |
| Decision systems and feedback | 2 | Constraints, human review, causal evidence, decision logs and outcome evaluation | Design a review policy and track how the result changes under different workloads. |

## IV. AI Systems and Production Engineering

### 17 Infrastructure and Production

`domains/17-infrastructure-and-production/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Distributed foundations | 3 | Processes and networks, queues, partial failures, retries, idempotency and consistency | Build a small queue-backed workload and reconcile results after worker restarts. |
| Infrastructure and orchestration | 3 | Containers, resource scheduling, storage, infrastructure as code and configuration | Run a model service with resource limits and document recovery from an unavailable dependency. |
| Distributed training | 3 | Data and model parallelism, collectives, synchronization, checkpoints and utilization | Simulate or run a small multi-worker training job and compare speed and recovery overhead. |
| Requirements and boundaries | 3 | Product outcomes, nonfunctional requirements, interfaces, service objectives and failure domains | Write a design for a model-backed feature with explicit latency, cost, and reliability budgets. |
| Architecture and trade-offs | 3 | Data flow, serving topology, caching, consistency, scalability and build-versus-buy choices | Compare two candidate designs against the same workload assumptions and record a decision. |
| Operability and evolution | 2 | Observability, safe migration, degradation paths, incident response and capacity reviews | Walk through a failure scenario and revise the design with evidence from a small prototype. |

### 18 Ethics, Safety, and Alignment

`domains/18-ethics-safety-alignment/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Ethics and alignment | 3 | Fairness, intended model behavior, evaluation of alignment, and limits of current evidence | Compare model behavior across documented evaluation slices and state the limitations of the assessment. |
| Risk and privacy | 3 | Data exposure, permissions, sensitive inputs, model misuse risks, data minimization and review | Inventory the data touched by a sample application and propose safe access and retention controls. |
| Safety and reliability controls | 3 | Human escalation, safe fallbacks, output validation, safe behavior tests and incident handling | Evaluate a toy system on a benign safety test set and document escalation and failure behavior. |
| Governance and documentation | 2 | Dataset and model cards, ownership, auditability, review practices and lifecycle decisions | Write a model card and a deployment review with owners, limits, and monitoring responsibilities. |

### 23 AI Compute and Inference Optimization

Proposed extension. `domains/23-ai-compute-and-inference-optimization/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Compute and memory | 3 | CPU and GPU execution, memory hierarchy, tensor layouts, bandwidth and profiling | Profile a small model and explain whether an operation is limited by compute or memory. |
| Efficient inference | 4 | Batching, mixed precision, quantization, caching, kernel overhead and memory trade-offs | Benchmark a model across batch sizes and precisions, recording quality and memory alongside latency. |
| Performance engineering | 2 | Throughput, tail latency, warmup, reproducible benchmarks and capacity estimates | Produce a performance report with separate measurements for warmup and steady state. |

### 24 ML Engineering, MLOps, and LLMOps

Proposed extension. `domains/24-ml-engineering-and-ops/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Model packaging | 3 | Model artifacts, preprocessing contracts, versioning, validation and reproducible builds | Package a tabular model and verify identical preprocessing during training and serving. |
| Serving patterns | 3 | Batch and online inference, API contracts, concurrency, routing and health checks | Serve the same model in batch and behind an API, then compare operational requirements. |
| Release and reliability | 2 | Shadow traffic, canaries, rollback, timeouts and service objectives | Run a staged release in a local sandbox and roll back a degraded model based on stated criteria. |
| Reproducible lifecycle | 3 | Dataset and model versioning, metadata, experiment tracking, lineage and registries | Recreate a result from a recorded code version, data version, and configuration. |
| Delivery and promotion | 3 | CI/CD, validation gates, environment parity, staged delivery and rollback | Create a pipeline that blocks a model when its evaluation falls below a defined threshold. |
| Continuous operation | 3 | Drift, retraining triggers, cost and quality monitoring, prompt versions and incident response | Simulate a change in incoming data or prompts and trace it through alerting, review, and a deployment decision. |

### 25 AI Evaluation and Observability

Proposed extension. `domains/25-ai-evaluation-and-observability/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Evaluation design | 3 | Baselines, metrics, test datasets, slices, judge reliability and uncertainty | Build an evaluation set and compare aggregate metrics with performance on critical slices. |
| Tracing and diagnosis | 3 | Structured logs, metrics, traces, component attribution and cost monitoring | Trace a set of failures to retrieval, model, or serving components. |
| Regression and feedback | 2 | Thresholds, feedback loops, online signals, evaluation drift and triage | Turn an observed failure into a reproducible regression test with clear pass criteria. |

## V. Research and Integration

### 19 Capstone Projects

`domains/19-capstone-projects/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Project selection and design | 2 | User problem, scope, milestones, prerequisites, evaluation plan and acceptance criteria | Choose a feasible project and define what a passing demonstration must show. |
| Build, evaluate and operate | 4 | Data pipeline, baseline model, evaluation, deployment, observability and iteration | Build a complete system with a repeatable demo, meaningful metrics, and documented failure behavior. |
| Review and transfer | 2 | Design review, reproducibility, limitations, release documentation and follow-up experiments | Deliver a project brief, runnable lab, evaluation results, and a post-project review. |

### 26 Research Methodology and Experimentation

Proposed extension. `domains/26-research-methodology-and-experimentation/`

| Lesson block | Suggested lessons | Modules | Application and lab |
| --- | ---: | --- | --- |
| Questions and experimental design | 3 | Research questions, hypotheses, estimands, controls, metrics, confounds and validity | Write a short protocol with a falsifiable claim, a baseline, and a stopping criterion. |
| Evidence and reproducibility | 3 | Replication, benchmark design, ablations, seeds, uncertainty and error analysis | Reproduce a narrow result and isolate one component with a controlled ablation. |
| Scientific reporting | 2 | Paper reading, method critique, claims and limitations, negative results | Write a concise report separating results, uncertainty, interpretation, and remaining questions. |

## Lesson design review

- Use the [first Learning Path](../learning-paths/01-core-foundations-and-ml.md) to select early topics and define evidence for the regression checkpoint.
- Follow the [roadmap's scope and order decisions](../ROADMAP.md#scope-and-order-review) when two domains use the same concept. Place the primary explanation with its owning domain and link applied lessons to it.
- Review prerequisites and depth against the first lab before opening more lessons. See the [metadata conventions](conventions.md) for IDs and evidence.
