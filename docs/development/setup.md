# Development setup

Status: runnable planning foundation, reviewed 2026-11-24. Task execution is not implemented.

## Python and environment

Cairn pins CPython 3.15.2 in .python-version and retains package compatibility with 3.12. Install standalone uv rather than attaching it to a particular Python installation. In PowerShell:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/0.13.9/install.ps1 | iex"
```

Reopen the terminal if the installer adds a new PATH entry. For other platforms see the [official installation guide](https://docs.astral.sh/uv/getting-started/installation/).

From the repository root:

```sh
uv --version
uv python install 3.15.2
uv sync --locked
uv run python --version
uv run cairn plan examples/planning/workflow.json
```

Expected project interpreter: Python 3.15.2. Standalone uv is available regardless of which interpreter bare python selects. Select .venv in the editor for Cairn. The machine default can also be 3.15.2; keeping 3.12 globally is optional.

If `python -m uv` reports No module named uv after changing default Python, use `uv` directly. Python modules belong to specific interpreters, whereas the standalone uv executable is independent. uv-managed Python may reject pip installation as externally managed; do not override that protection to install uv. Check `Get-Command uv` in PowerShell or `where uv` in Command Prompt; the standalone Windows installer normally uses the user's .local/bin directory.

The planning example validates without importing/executing tasks. See [example](../../examples/planning/README.md) and [ADR-0002](../architecture/decisions/0002-python-project-foundation.md).

## Verify and build

```sh
uv run ruff check src tests examples
uv run ruff format --check src tests examples
uv run mypy
uv run pytest
uv run python ops/scripts/check_docs.py
uv build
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
