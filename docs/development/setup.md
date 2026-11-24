# Repository setup and first publication

Status: documentation-only repository. Reviewed: 2026-11-24.

## Local checks

Requires Git and Python 3.12+ for the repository checker, not a runtime support commitment. From the root:

```sh
python ops/scripts/check_docs.py
git diff --check
git status --short
```

No installable Cairn package, uv project, runtime CLI, or application build exists. Source scaffolding and dependency choices belong to M0.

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
