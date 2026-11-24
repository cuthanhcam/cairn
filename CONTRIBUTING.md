# Contributing

Cairn currently needs product discovery, contract design, and small experiments. Start with the [decision register](docs/product/decisions.md) and [backlog](docs/delivery/backlog.md). The maintainer is cuthanhcam; no response-time commitment is provided.

## Process

1. Describe the user problem and relevant requirement or decision ID.
2. Synchronize `develop` and create a short-lived topic branch, for example `feature/local-executor` or `docs/product-discovery`.
3. Make a focused change and update contracts, examples, and acceptance evidence together.
4. Run `python ops/scripts/check_docs.py` and `git diff --check`. Add runtime checks when runtime code exists.
5. Integrate verified topic work into `develop`, then open a GitHub PR from `develop` to `main` with behavior, validation, limitations, and backlog IDs. Obtain maintainer review before promotion.

Use concise imperative commit subjects, for example `docs: define local workflow scope`. This describes the intended collaboration process; no GitHub branch protections have been configured by these files.

See [Git guidelines](GIT_GUIDELINES.md) for branch naming, synchronization, integration, bootstrap, and promotion. The documentation CI runs on Linux/Windows; it does not test a Cairn runtime.

## Quality and licensing

Follow the [documentation standard](docs/development/documentation-guide.md). Label non-runnable examples. Semantic changes need rejection and failure cases. Performance claims need a baseline, environment, protocol, and raw measurements. Avoid arbitrary coverage targets.

Dependencies need a concrete purpose, compatibility check, and license review. Core imports must not require ML frameworks or provider SDKs. Licensing is undecided; resolve that gate before public code distribution. Reference projects remain separate inputs.

Never place credentials or private datasets in issues or examples. Until a private reporting channel is published, use a private maintainer contact already known to you for sensitive reports; no dedicated security inbox is claimed.
