# Cairn

> Build computations. Trace results. Evaluate changes.

Cairn is a computational workflow framework being designed for developers and research engineers who need inspectable local batch runs, immutable artifacts, and evidence-based evaluation of changes.

**Status: initial Python planning implementation, 2026-11-24.** An installable local package validates static DAGs, exports frozen plans, and provides local artifact/SQLite adapters with TaskContext IO. Task execution, evaluation, and comparison remain proposed. No stable public API or published package exists.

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

Implemented source lives in src/cairn/domain/, src/cairn/planning/, src/cairn/cli/, src/cairn/storage/, and src/cairn/runtime/, with unit/integration tests and a runnable planning example. See the [layout](docs/development/repository-layout.md) and [storage demonstration](examples/storage/README.md).

## Check and contribute

Development uses Python 3.15.2 and standalone uv, independent of the default Python interpreter. See [setup](docs/development/setup.md) for installation. After installing uv, run:

```sh
uv sync --locked
uv run cairn plan examples/planning/workflow.json
uv run pytest
uv run python ops/scripts/check_docs.py
git diff --check
```

See [CONTRIBUTING](CONTRIBUTING.md), [Git workflow](GIT_GUIDELINES.md), [reference catalog](docs/research/reference-projects.md), the [backlog](docs/delivery/backlog.md), and [Git setup](docs/development/setup.md). The intended GitHub repository is [cuthanhcam/cairn](https://github.com/cuthanhcam/cairn). No release date, production support, or performance result is claimed.

## Licensing

A license has not been selected; no open-source license grant is asserted.
