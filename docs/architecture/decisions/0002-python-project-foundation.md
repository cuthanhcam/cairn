# ADR-0002: Python project and planning foundation

Date: 2026-11-24. Status: implemented development baseline; architecture review remains open. Owner: cuthanhcam.

## Context and authorization

The maintainer requested starting implementation with maintainable project structure and evaluating a Python upgrade. Product discovery and the standalone-versus-integration decision remain open; this initial planner does not settle long-term engine ownership.

## Choices

Use a src-layout package with domain, planning, and CLI boundaries. Distribution name `cairn-workflow` and import name `cairn` are local placeholders, not verified public names. Build with Hatchling; lock development tooling with uv. Core has no third-party runtime dependencies. Dataclasses represent graph declarations and argparse provides the initial CLI; defer Typer/Pydantic until justified by actual schema/API complexity.

Pin development to stable CPython 3.15.2, as listed by [Python downloads](https://www.python.org/downloads/) on 2026-11-24. Keep Python 3.12 compatibility; declared range is >=3.12,<3.16. Local Windows tests cover 3.12.0 and 3.15.2; CI targets 3.12 and 3.15.2 on Windows/Linux. No support claim is inferred for untested intermediate versions.

Use managed side-by-side Python and a repository .venv. Do not remove system Python 3.12 or change other repositories' interpreter selection. uv is installed in the current user's packages; invoke it as `python -m uv` when its command directory is absent from PATH.

## Manifest v1 boundary

The initial manifest freezes scalar/array/object JSON workflow inputs, node import identities, explicit versions, named bindings and outputs. Schema 1 permits null, booleans, strings, lists, string-keyed objects and integers in [-(2^53-1), 2^53-1]. Floats/NaN/Infinity are rejected pending a separate numeric representation decision.

Canonical bytes use sorted keys, compact separators, UTF-8 without BOM, no Unicode normalization, and no trailing newline. Node order is deterministic topological order with lexical ties; output names are sorted. SHA-256 identifies plan content, never a run or complete cache identity. Code/environment/build digests are not yet included; reuse is not implemented.

## Consequences and limits

FrozenPlan stores bytes, avoiding mutable input aliases after planning. Tasks are never imported or executed during validation. Module:function syntax is checked; callable existence/signature and typed IO validation await executor/TaskContext work. No artifacts, persistence, retries, cancellation, cache, or evaluation runtime exists yet.

The CLI supports plan only; stdout reports digest/order and optional output contains canonical bytes. Contract/IO errors use exit code 2. New JSON keys and unsupported schema versions are rejected. Revisit numeric encoding, task IO, and public version compatibility before M1. Public publishing remains blocked on naming and license decisions.

## Evidence and sources

30 tests pass locally on Windows under Python 3.15.2 and 3.12.0. Tests include invalid graphs, changed identity, mutation isolation, malformed JSON and identical golden bytes across independent processes/hash seeds. Ruff, mypy and local build pass. Hosted results must be inspected separately.

[PyPA src-layout guidance](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) explains import/packaging isolation. [uv project structure](https://docs.astral.sh/uv/concepts/projects/layout/) informs environment/lockfile management. These sources support tooling choices, not runtime correctness claims.

Environment follow-up: the maintainer switched the machine default to Python 3.15.2. Use standalone uv installed independently of Python and invoke `uv run`; the earlier Python 3.12 pip/module bootstrap is historical. The project pin and 3.12 compatibility checks are unchanged. See the current setup guide for installation and troubleshooting.
