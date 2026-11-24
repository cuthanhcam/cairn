# Foundation migration

Date: 2026-11-24. Status: original design translated and reorganized into maintained English topics.

The old `cairn-foundation/` was design input, not implemented software. Originals are preserved locally at ignored `temp/foundation-original/`. This mapping preserves history without requiring that local backup.

| Original path under cairn-foundation/ | Maintained destination |
| --- | --- |
| README.md | [Root README](../../README.md), [charter](../product/charter.md) |
| docs/01-product-charter.md | [Charter](../product/charter.md), [business](../product/business.md), [scope](../product/scope.md) |
| docs/02-domain-model.md | [Domain model](../domain/model.md) |
| docs/03-architecture.md | [Architecture](../architecture/overview.md) |
| docs/04-execution-and-storage.md | [Execution/storage](../architecture/execution-and-storage.md) |
| docs/05-evaluation.md | [Evaluation](../architecture/evaluation.md) |
| docs/06-tech-stack.md | [Technology](../architecture/technology.md) |
| docs/07-mvp-and-roadmap.md | [Milestones](../delivery/milestones.md), [backlog](../delivery/backlog.md) |
| docs/08-developer-experience.md | [Developer experience](../development/developer-experience.md), [layout](../development/repository-layout.md), [contributing](../../CONTRIBUTING.md) |
| docs/09-validation-and-risks.md | [Validation](../delivery/validation.md), [risks](../delivery/risks.md), [decisions](../product/decisions.md) |
| docs/adr/0001-python-first.md | [ADR-0001](../architecture/decisions/0001-python-first.md) |

## Clarifications

v0.1 centers the local evidence loop. Recovery/cache/retry/concurrency remain v0.2. Retrieval metrics follow retrieval fixtures in M3; exact-match synthetic evaluation anchors v0.1. Evaluation runs as tasks, so a standalone evaluate command is optional. The cache table arrives with M2. ADR-0001 remains Proposed. New business/discovery documents separate assumptions from user evidence.

Original invariants and cautions are retained across domain, storage, evaluation, and risks. Translation and reorganization deliver no runtime functionality.
