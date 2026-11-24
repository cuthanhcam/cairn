# Git workflow

Status: accepted repository convention from the maintainer's instructions, 2026-11-24.

## Branch roles

- `main` is the default branch and reviewed publication baseline. Promote changes through a GitHub pull request; do not push implementation commits directly to it.
- `develop` is the pilot and local integration branch. Start work from an up-to-date develop and integrate verified topic work here.
- Topic branches use `feature/<slug>`, `fix/<slug>`, `docs/<slug>`, `chore/<slug>`, or `research/<slug>`, with lowercase hyphenated slugs. Example: `feature/local-executor`.

```mermaid
flowchart LR
    Develop[develop: pilot baseline] --> Topic[feature/slug: focused work]
    Topic --> Integrate[develop: verified integration]
    Integrate --> PR[GitHub PR: develop to main]
    PR --> Main[main: default reviewed baseline]
    Main --> Sync[Sync main back into develop]
```

## Start and update work

Commit or stash your own work before switching. Do not discard another contributor's changes.

```sh
git fetch origin --prune
git switch develop
git pull --ff-only origin develop
git switch -c feature/your-slug
```

Keep a topic synchronized with develop before integration:

```sh
git fetch origin
git merge origin/develop
python ops/scripts/check_docs.py
git diff --check
```

Prefer merge for already shared branches; rebase only your unpublished commits. Avoid force-pushing shared branches. Resolve conflicts semantically and rerun affected checks.

## Integrate and promote

```sh
git switch develop
git pull --ff-only origin develop
git merge --ff-only feature/your-slug
git push origin develop
gh pr create --base main --head develop --title "Describe the release" --body-file temp/pr-body.md
```

If fast-forward integration fails, merge updated develop into the topic, resolve and verify, then use an explicit merge commit into develop. Review scope, CI, and the complete diff before merging the promotion PR. Topic-to-develop PRs may also be used for collaboration.

After a promotion is merged, fetch and merge origin/main back into develop, rerun checks, and push develop. This retains review history and prevents drift after squash/merge commits. New topic branches always start from this synchronized develop, never from an old topic.

## Initial bootstrap

An empty remote needs a shared root before GitHub can compare branches. The initial history uses an empty bootstrap commit on main/develop. Foundation files are committed on `feature/repository-foundation`, integrated into develop, and proposed to main by PR. This one-time bootstrap is not an exception for future implementation pushes.

## Commits and enforcement

Use `type: imperative description`, for example `docs: map workflow reference projects`. Keep commits focused and run `git diff --cached --check`. Never commit ref/, temp/, credentials, or generated runtime data.

The documentation workflow checks pull requests and branch pushes. This file does not itself enable GitHub branch protection. Until protection is configured, maintainer review enforces the workflow.
