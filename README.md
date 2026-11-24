# Cairn

> Build computations. Trace results. Evaluate changes.

Cairn is a computational workflow framework being designed for developers and research engineers who need inspectable local batch runs, immutable artifacts, and evidence-based evaluation of changes.

**Status: foundation and product discovery, 2026-11-24.** This repository contains design documentation and repository checks. No runtime, installable package, or stable API exists yet. Runtime capabilities described here are targets.

## Why Cairn

Scripts often mix computation, orchestration, output storage, and evaluation. After data or code changes, reconstructing which result belongs to which configuration becomes manual work. Cairn aims to connect the computation graph, execution history, artifacts, and evaluation evidence.

The first acceptance journey is **snapshot input → transform → evaluate → inspect → change configuration → run again → compare**. Start with a synthetic data-processing workflow, then validate retrieval experiments. Evaluation remains optional for ordinary workflows.

```mermaid
flowchart LR
    Input[Input snapshot] --> Plan[Frozen workflow plan]
    Plan --> Run[Local execution]
    Run --> Evidence[Artifacts and provenance]
    Evidence --> Evaluation[Evaluation evidence]
    Evaluation --> Compare[Compatible run comparison]
```

## Initial direction

- Python-defined static DAGs with explicit inputs, outputs, and task versions.
- Sequential local subprocess execution, SQLite metadata, and filesystem artifacts.
- Inspectable runs, attempts, errors, provenance, and JSON exports.
- Versioned evaluation results, per-item evidence, quality gates, and comparison compatibility.

Resume, retries, caching, and parallelism follow the first working journey. Remote services, dashboards, and native acceleration require evidence before implementation.

## Start here

1. [Product charter](docs/product/charter.md): users, problem, and purpose.
2. [Business and positioning](docs/product/business.md): adoption hypothesis and build-versus-adopt choices.
3. [MVP scope](docs/product/scope.md): boundaries and acceptance journey.
4. [Decision register](docs/product/decisions.md): working direction and unresolved choices.
5. [Documentation index](docs/README.md): architecture, contracts, delivery, and research.

## Repository

| Path | Purpose |
| --- | --- |
| docs/product/ | Charter, business assumptions, scope, requirements, decisions |
| docs/domain/ | Vocabulary, identities, and invariants |
| docs/architecture/ | Proposed runtime, storage, evaluation, technology, ADRs |
| docs/delivery/ | Milestones, canonical backlog, validation, risks |
| docs/development/ | Setup, documentation conventions, proposed developer experience |
| docs/research/ | Discovery protocol, sources, reference analysis, migration history |
| docs/templates/ | Reusable ADR and experiment structures |
| ops/scripts/ | Portable repository checks |

Source and example directories will be created with meaningful implementation files. See the [layout](docs/development/repository-layout.md).

## Check and contribute

With Git and Python 3.12+ installed, run:

```sh
python ops/scripts/check_docs.py
git diff --check
```

See [CONTRIBUTING](CONTRIBUTING.md), [Git workflow](GIT_GUIDELINES.md), [reference catalog](docs/research/reference-projects.md), the [backlog](docs/delivery/backlog.md), and [Git setup](docs/development/setup.md). The intended GitHub repository is [cuthanhcam/cairn](https://github.com/cuthanhcam/cairn). No release date, production support, or performance result is claimed.

## Licensing

A license has not been selected; no open-source license grant is asserted.
