# Repository layout

Status: domain/planning/CLI/storage and TaskContext implemented; executor/coordinator/evaluation remain proposed. Reviewed: 2026-11-24.

The repository root is Cairn, with one canonical `docs/` tree and one `ops/` automation root. Topic responsibilities are listed in the [documentation index](../README.md).

Implemented: src/cairn/domain/, planning/, cli/, storage/, runtime/context.py; tests/unit/, integration/, fixtures/; examples/planning/ and storage/. Root pyproject.toml owns build/tool configuration, uv.lock owns resolved dependencies, and .python-version pins development Python. The src layout prevents tests accidentally importing uninstalled root packages.

Target layout, creating remaining directories only with meaningful implementation files:

```text
src/cairn/
  domain/       # Definitions, identities, attempt/run models
  planning/     # Validation and frozen plans
  runtime/      # Coordinator and state transitions
  executors/    # Local subprocess adapter
  storage/      # Metadata/artifact contracts and adapters
  evaluation/   # Results, gates, compatibility, comparison
  cli/          # Presentation and exit outcomes
tests/
  unit/
  integration/
  fixtures/
examples/
  data_processing/
  retrieval_eval/
```

Documentation filenames use lowercase hyphenated topic names; source follows Python module conventions. Future .NET/Rust boundaries require a concrete use case and ADR; no empty projects now.

`ref/` is ignored local research input. `temp/` is ignored scratch and original-foundation backup. `.cairn/` is ignored runtime data. Track lockfiles, schemas, migrations, deliberate small fixtures, and shared editor settings. Avoid blanket exclusions of JSON, CSV, databases, or lockfiles because fixtures may legitimately use them.
