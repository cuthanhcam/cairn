# Documentation standard

Status: repository convention. Reviewed: 2026-11-24.

Write English prose/comments/examples, UTF-8, LF, final newlines, relative repository links, and meaningful headings. Use fenced Mermaid for small diagrams and tables for comparisons. Prefer concrete language.

## Truth and ownership

State status/review date, and owner for decisions/operations. Working baseline guides discovery. Proposed is not accepted. Implemented needs code. Verified needs a command, revision/environment, outcome, and limitations. Deferred features never appear as installation steps.

Canonical ownership: requirements in product/requirements.md, invariants in domain/model.md, tasks in delivery/backlog.md, unresolved choices in product/decisions.md. Link rather than duplicate. Update docs/README.md for new topics.

| Document purpose | Minimum content |
| --- | --- |
| Product decision | User problem, options, evidence, outcome/status, owner, revisit trigger |
| Requirement | Actor/trigger, behavior, acceptance ID, dependencies, status |
| ADR | Context, alternatives, decision/status, consequences, revisit trigger |
| Experiment | Question, baseline, protocol, environment/revision, observations, limits, next decision |
| Runnable guide | Prerequisites, commands, expected output, failure handling, verification date |

Use [Diataxis](https://diataxis.fr/) to separate future tutorials, how-to, reference, and explanation. Current designs are not runnable tutorials. Label future diagram components and keep them consistent with prose.

## Review

Run `python ops/scripts/check_docs.py` and `git diff --check`. The checker also checks maintained GitHub configuration text and parses documentation JSON. Manually review workflow semantics, examples, diagram readability, and external sources. The checker does not validate YAML semantics, render diagrams, or validate anchors. Documentation quality is not evidence of runtime correctness or market demand.
