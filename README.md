# Cairn

A personal AI learning and research project, from mathematical foundations to production-grade systems. The first path focuses on mathematics, statistics, and classical machine learning.

## Start here

- **Roadmap** ([English](ROADMAP.md) · [Tiếng Việt](ROADMAP.vi.md)) maps the first learning path, entry dependencies, and parallel branches.
- **Learning overview** ([English](docs/learning-overview.md) · [Tiếng Việt](docs/learning-overview.vi.md)) details the proposed 27-domain scope, lesson blocks, and labs.
- **First learning path** ([English](learning-paths/01-core-foundations-and-ml.md) · [Tiếng Việt](learning-paths/01-core-foundations-and-ml.vi.md)) defines the starting work and its evidence.
- The [progress ledger](progress/ledger.md) records demonstrated learning with links to evidence.

See the [project instructions](instruction.md) for learning principles and the
[initialization plan](docs/initialization.md) for readiness decisions.

## Repository tools

Run from the repository root with uv. The project selects Python 3.15 by default and
checks the tooling on 3.12 and 3.15. Individual labs can select a Python version based
on their own dependencies.

```shell
uv sync --locked
uv run --locked python -m scripts.validate_repo
uv run --locked python -m scripts.sync_roadmap --check
uv run --locked python -m scripts.build_ledger --check
uv run --locked python -m scripts.export_articles
```

The export command previews a local Markdown bundle. Use `--write` from a committed,
clean checkout when preparing a bundle. Make shortcuts are available when GNU Make is installed.

See the [repository structure](docs/repository-structure.md), [document conventions](docs/conventions.md),
and [tooling architecture](docs/architecture.md) for authoring and automation.
