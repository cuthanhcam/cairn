---
name: cairn-author-lesson
description: Draft, revise, or adapt Cairn lessons and knowledge articles. Apply scope and depth criteria, explain notation, align bilingual editions, and verify completion criteria.
---

# Author a Cairn lesson

1. Resolve the requested domain against the [domain index](../../../roadmap/master-domains.md) and the [learning overview](../../../docs/learning-overview.md). Use the [lesson coverage guide](../../../docs/lesson-coverage.md) to define outcomes, target depth, prerequisite IDs and depths, and the boundary between required and optional material. Pick the document template for the task.
2. Reuse a lesson's existing ID when editing it. For a new lesson, follow the numbering rules in the [repository structure](../../../docs/repository-structure.md). When adapting an external lesson, consult the local mapping in `refs/` if available and record its source path or version there. Keep attribution relevant to the published prose.
3. Map each outcome to an explanation, practice, and a check appropriate to its depth. Use the [knowledge article template](../../../templates/knowledge-article.md) when the lesson needs a separate explanation. Define unfamiliar symbols at first use and add a localized notation key before dense formulas when helpful. Keep IDs, symbols, assumptions, examples, commands, and pass criteria aligned across editions.
4. Add runnable code, tests, or an experiment when the outcomes need that evidence. When a lesson yields a reusable result, save it in `outputs/` and link it from both lesson READMEs. Update the domain index and learning path when the lesson changes the sequence.
5. Review coverage against the outcomes and run `uv run --locked python -m scripts.validate_repo`, `uv run --locked python -m pytest`, and the relevant lab commands. Report which results were verified. Follow the [repository conventions](../../../docs/conventions.md) for editorial readiness and publication. Use the [evidence guide](../../../progress/README.md) when recording work demonstrated by the learner.
