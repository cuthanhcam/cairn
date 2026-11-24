# M0 planning foundation review

Date: 2026-11-24. Status: locally and CI-verified implementation slice; full M0 remains in progress.

## Delivered

An installable src-layout Python package with no runtime dependencies; explicit node/input/output definitions; graph validation and deterministic topological planning; immutable canonical JSON bytes and SHA-256 identity; plan CLI; isolated development tooling and lockfile; package build boundaries; and Windows/Linux CI definitions.

Branch: feature/python-foundation, based on synchronized develop including the merged foundation PR. Research branch renamed to research/product-positioning. No implementation was committed directly to main.

## Local evidence

Windows, system CPython 3.12.0 and managed CPython 3.15.2. Project .venv uses 3.15.2. uv 0.13.9. Ruff, mypy, pytest and resolved versions are pinned in uv.lock.

Commands are documented in the [setup guide](../development/setup.md). The acceptance suite covers malformed bindings, cycles, unknown outputs, versions/schema, invalid numbers/Unicode, immutable snapshots, branching order and identical golden export across independent processes/hash seeds. Tests run under both interpreters. A built wheel is installed in an isolated environment for an import/planning smoke test. Archive checks reject references, scratch data, environments and unsafe paths.

An initial source archive unexpectedly included nested .env.example files from ignored references through the packaging ignore matcher. Explicit sdist include paths fixed the issue; distribution checks are now a CI gate. No archive was published.

## Remaining boundaries

B-03/04/05 are in progress rather than complete. TaskContext, ArtifactRef serialization, typed callable IO, executor importability, storage/attempt contracts and architecture review remain open. The planner validates declared graph bindings and entrypoint syntax, not actual Python function signatures.

No task execution, SQLite persistence, artifact publication, evaluation runtime, run comparison, resume, retry, cache or cancellation exists yet. A plan digest is neither a run ID nor a sufficient cache key. Only integers are supported for numeric values in initial schema 1.

Product differentiation, public naming and licensing remain unresolved. See [ADR-0002](../architecture/decisions/0002-python-project-foundation.md) for the implementation baseline and [backlog](backlog.md) for subsequent work. Hosted matrix evidence is separate from local checks and must be reviewed before promotion.

Hosted evidence for implementation commit 5b5629c: [Python matrix](https://github.com/cuthanhcam/cairn/actions/runs/45422434880) passed all four Windows/Linux and Python 3.12/3.15.2 combinations; [documentation matrix](https://github.com/cuthanhcam/cairn/actions/runs/45422434640) also passed. Each Python matrix job ran all 30 tests, lint, formatting, type checking, build and archive-boundary checks. This validates planning and packaging, not an execution runtime.
