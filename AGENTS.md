# Working in Cairn

Read README.md and docs/product/decisions.md before changing direction. The initial planner is implemented; do not imply the execution/evaluation runtime exists.

Follow GIT_GUIDELINES.md. Main is the default reviewed branch; develop is the pilot/integration branch. Start named topic branches from synchronized develop, keep them updated with develop, and promote develop to main by GitHub PR. Respond in Vietnamese in this conversation unless the user changes preference; repository content stays English.

- Write maintained prose, code identifiers, and comments in English.
- Keep requirements in docs/product/requirements.md, domain invariants in docs/domain/model.md, unresolved choices in docs/product/decisions.md, and work items in docs/delivery/backlog.md. Link instead of duplicating.
- Distinguish working baseline, proposed, accepted, implemented, and verified. Do not accept a maintainer decision without recorded review evidence.
- Semantic changes need an ADR and acceptance scenarios. Preserve explicit attempt, artifact, failure, and evaluation contracts.
- Keep ref/ and temp/ ignored. Reference projects are research input; do not copy code without attribution and license review.
- Use UTF-8, LF, final newlines, relative Markdown links, and fenced Mermaid diagrams.
- Run python ops/scripts/check_docs.py and git diff --check for maintained documentation changes.
- Introduce services, extra languages, or domain dependencies only for a scoped, evidenced need.
- Use the src layout, keep domain/planning independent of CLI and future storage/execution, and create modules only with concrete responsibilities. Pin development Python in .python-version and tooling in uv.lock. Run Ruff, mypy, pytest, build and distribution-boundary checks for Python changes; see docs/development/setup.md.
