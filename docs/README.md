# Documentation

Status: maintained foundation, 2026-11-24. Planning, TaskContext IO and local storage adapters are implemented; task execution/evaluation remain proposed.

| Reader goal | Reading path |
| --- | --- |
| Understand the product | [Charter](product/charter.md), [business](product/business.md), [scope](product/scope.md) |
| Resolve direction | [Decision register](product/decisions.md), [discovery protocol](research/product-discovery.md) |
| Understand contracts | [Requirements](product/requirements.md), [domain model](domain/model.md), [evaluation](architecture/evaluation.md) |
| Plan implementation | [Architecture](architecture/overview.md), [execution/storage](architecture/execution-and-storage.md), [technology](architecture/technology.md), [ADR-0001](architecture/decisions/0001-python-first.md) |
| Choose work and assess completion | [Milestones](delivery/milestones.md), [backlog](delivery/backlog.md), [validation](delivery/validation.md), [risks](delivery/risks.md) |
| Work in this repository | [Git workflow](../GIT_GUIDELINES.md), [setup](development/setup.md), [layout](development/repository-layout.md), [documentation standard](development/documentation-guide.md), [developer experience](development/developer-experience.md) |
| Review evidence and history | [Reference catalog](research/reference-projects.md), [sources](research/sources.md), [Orcapod analysis](research/orcapod.md), [foundation migration](research/foundation-migration.md) |

Use the [ADR template](templates/adr.md) and [experiment template](templates/experiment.md) for new decisions and investigations.

Current material explains product and design choices. Following [Diataxis](https://diataxis.fr/), add tutorials for learning, how-to guides for tasks, and precise API/CLI reference when runnable capabilities exist. Do not turn design sketches into false installation guides. Keep this index current and use stable topic paths rather than an expanding numbered sequence.

Implementation baseline: [ADR-0002](architecture/decisions/0002-python-project-foundation.md) records Python versions, packaging, canonical manifest rules, and limits.

Local storage: [API guide](development/local-storage.md), [ADR-0003](architecture/decisions/0003-local-storage.md), and [runnable adapter demo](../examples/storage/README.md).

Implementation evidence: [local storage review](delivery/m1-storage-review.md). M1 remains incomplete until executor and evaluation journeys work.
