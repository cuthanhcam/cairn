---
name: cairn-author-lesson
description: Draft, revise, or selectively adapt a Cairn domain lesson with bilingual content, stable metadata, and verifiable completion criteria.
---

# Author a Cairn lesson

1. Resolve the requested domain against the [domain index](../../../roadmap/master-domains.md) and find its scope in the [learning overview](../../../docs/learning-overview.md). Read the relevant [conventions](../../../docs/conventions.md) and [lesson template](../../../templates/lesson-readme.md). Confirm the intended skill and minimum prerequisites against existing lesson IDs.
2. Reuse a lesson's existing ID when editing it. For a new lesson, follow the numbering rules in the [repository structure](../../../docs/repository-structure.md). When adapting an external lesson, consult the local mapping in `refs/` if available and record its source path or version there. Keep attribution relevant to the published prose.
3. Write the outcome and pass criteria before the article or code. Use a problem, the minimum theory or derivation needed, and a way for the learner to verify the result. Add runnable code, tests, or an experiment when the outcome needs that evidence. When the lesson yields a durable reference result or reusable artifact, place it in `outputs/` and link it from both lesson READMEs. Keep IDs, commands, facts, and assessment criteria aligned across the language editions.
4. Update the domain index and the learning path when the new lesson belongs there. Run `uv run --locked python -m scripts.validate_repo` and the relevant lab commands. Report which results were verified. Keep curriculum readiness, publication status, and learner achievements in their respective records.
