# Development setup

Status: runnable planning foundation, reviewed 2026-11-24. Task execution is not implemented.

## Python and environment

Keep existing Python installations for other repositories. Cairn pins managed CPython 3.15.2 in .python-version; the initial package remains compatible with 3.12. Install uv using the existing interpreter, then create the isolated project environment:

```sh
python -m pip install --user uv==0.13.9
python -m uv python install 3.15.2
python -m uv sync --locked
python -m uv run python --version
python -m uv run cairn plan examples/planning/workflow.json
```

Expected interpreter: Python 3.15.2. Bare python may still resolve to the machine's 3.12; use uv run or select .venv in the editor for Cairn. Installing managed Python side by side upgrades this project's environment without replacing system Python or modifying other projects. No application dependencies are installed globally.

The planning example validates without importing/executing tasks. See [example](../../examples/planning/README.md) and [ADR-0002](../architecture/decisions/0002-python-project-foundation.md).

## Verify and build

```sh
python -m uv run ruff check src tests
python -m uv run ruff format --check src tests
python -m uv run mypy
python -m uv run pytest
python -m uv run python ops/scripts/check_docs.py
python -m uv build
python ops/scripts/check_distributions.py
git diff --check
```

uv.lock pins development dependencies; use --locked when syncing or checking CI. Runtime code uses the standard library only. Dist artifacts and .venv are ignored. Do not publish builds: licensing and public naming are unresolved.

Tests import the installed package with importlib mode and run the CLI in independent processes. CI targets Windows/Linux on 3.12 and 3.15.2. Local Windows verification covered 3.12.0/3.15.2; inspect hosted CI for other evidence.

If sync fails, retain the lockfile, verify connectivity/interpreter availability, and rerun the exact command. Do not manually pip-install dependencies into .venv. To use 3.12 deliberately, pass --python 3.12 to uv sync/run; return to the pinned environment with uv sync --locked --python 3.15.2.

## Git and GitHub

Origin is `https://github.com/cuthanhcam/cairn.git`. Main is the default reviewed branch; develop is the pilot/integration branch. Follow the [Git guidelines](../../GIT_GUIDELINES.md) for all changes.

For an existing checkout:

```sh
git fetch origin --prune
git switch develop
git pull --ff-only origin develop
git switch -c feature/your-slug
```

A fresh checkout starts from the default main; switch to develop before creating topic work. Initial bootstrap uses a shared empty root and a foundation topic branch so documentation can reach main through a PR. Never force-push to reconcile unexpected remote history.

The documentation workflow checks Linux/Windows and uses commit-pinned GitHub Actions. It does not establish runtime platform support or configure branch protection.

Check exclusions with `git check-ignore -v ref/orcapod/README.md temp/example.txt .cairn/metadata.sqlite`. Ignore rules do not untrack committed files. Reference cloning and recorded revisions are explained in the [reference catalog](../research/reference-projects.md).
