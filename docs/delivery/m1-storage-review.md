# Local storage foundation review

Date: 2026-11-24. Status: locally verified adapter slice; full M1 remains incomplete.

## Delivered

ArtifactRef and StagedArtifact value contracts, TaskContext with declared artifact IO, filesystem stage/publish/read/verify, SQLite schema v1 with transactionally initialized tables, run/task/attempt transitions, committed output lookup, failed history and descendant blocking.

The implementation uses one trusted local coordinator, one active attempt per run, UUID staging names, SHA-256 byte identity and atomic create-if-absent hard-link publication. Metadata commits exact declared outputs only after verifying published bytes. Repeated bytes share storage while media types remain link metadata.

## Evidence

Local Windows, CPython 3.15.2, uv 0.13.9. All 51 tests pass. Ruff check/format, strict mypy, documentation checks, wheel/source build and distribution-boundary checks pass. Run commands from the [setup guide](../development/setup.md); CI adds Windows/Linux and Python 3.12/3.15.2 evidence on the feature and promotion commits.

The [storage demo](../../examples/storage/README.md) produced a succeeded run with two committed tasks/attempts and verified the downstream read. This demo coordinates adapters explicitly rather than importing task functions through an executor.

Tests cover staging invisibility, deduplication, corrupt staging/content, invalid paths, read-only staged outputs, uncommitted outputs, exact output names, missing/corrupt downstream artifacts, partial-binding rollback, SQL abort rollback, transactional migration rollback, preserved failed history, unknown schema rejection and single-active-attempt policy. These are deterministic logical fault simulations, not process-kill or power-loss tests.

## Remaining work

Complete worker serialization and callable IO contracts, then implement an importable subprocess entrypoint and sequential coordinator (B-08). Add complete input/environment/code provenance, log capture/redaction, CLI run/inspect/export and evaluation/comparison before calling M1 delivered. Resume, retries, cancellation, cache and parallelism remain M2.

Single-coordinator ownership is a usage requirement; no multi-process scheduler lock or remote lease mechanism is provided. Full provenance and power-loss durability are not claimed. Input/output byte APIs currently load whole files into memory. No artifact cleanup or public publishing occurred.

See [ADR-0003](../architecture/decisions/0003-local-storage.md) and the [API guide](../development/local-storage.md) for the canonical publication and lifecycle boundaries.
