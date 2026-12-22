# Lesson coverage and authoring

Use the [learning overview](learning-overview.md) to locate the topic in its domain and the [learning path](../learning-paths/01-core-foundations-and-ml.md) to check when the learner will need it. The depth model in the [project instructions](../instruction.md#5-knowledge-depth-model) sets what the learner should demonstrate.

## Scope a lesson

1. State what the learner should be able to explain, calculate, build, or evaluate after the lesson. Set the target depth and identify the prerequisite lesson IDs and minimum depths. Where a concept belongs to another lesson, link to the primary explanation.
2. List the concepts, assumptions, and skills each outcome depends on. Include the definitions and intermediate reasoning a learner needs to follow the first example. Label useful follow-ups as optional or deferred and name their owning lesson or domain when known.
3. Map each outcome to where it is taught, where it is practised, and how it is checked. Use that map during review. Keep the durable outcomes, prerequisites, and pass criteria in the lesson README. A separate assessment can own detailed exercises and rubrics.
4. Let depth and prerequisites determine the length. Start with one central question or task per lesson. A focused lesson may need a short explanation and a prediction. Consider splitting a lesson when its required concepts serve different tasks and each can be taught and assessed on its own. When a lab uses a concept absent from both the article and its prerequisites, teach it, add a prerequisite, or narrow the lab.

For example, [01.03 Matrix transformations](../domains/01-math-foundations/03-matrix-transformations/README.md) teaches the learner to predict the effect of composing two transformations. They follow the basis vectors through scaling and rotation, compute the image of a new vector, and compare it with the Python result. One check is that reversing the order changes the result for the chosen matrices. The worked example stays in two dimensions so the learner can check each step by hand.

## Match evidence to depth

| Depth | What the lesson should enable the learner to demonstrate |
| --- | --- |
| L1 Awareness | Recognize the concept and identify a suitable use or distinguish it from a nearby concept. |
| L2 Understanding | Explain the mechanism and its assumptions. Predict or derive the result of a small example and explain a relevant boundary case. |
| L3 Implementation | Implement or apply the method and verify expected behavior. Include an ordinary case and a meaningful edge or failure case when the method has one. Use an independent calculation, invariant, or baseline when it supports the claim. |
| L4 Engineering | Design or integrate a solution under stated constraints. Show measured behavior and explain operational trade-offs and relevant failures. |
| L5 Research | Investigate a specific question with a reproducible comparison. Report the result, variability or uncertainty where relevant, and limits on the conclusion. |

For a stochastic lab, record the seed, sample size, and expected variation or comparison rule. Where possible, test a deterministic case as well so implementation errors are easier to diagnose.

Review the evidence required by the target depth before marking the document `ready`. A reference solution or successful lab run checks the material. Record a learner's achieved depth with [evidence they produced](../progress/README.md).

## Adapt the article to the knowledge area

Start with the [knowledge article template](../templates/knowledge-article.md). Use the sequence below to adapt its five parts to the topic. The suggested checks apply when they support the outcome and target depth.

| Knowledge area | Suggested article sequence | Useful check |
| --- | --- | --- |
| Foundations | Question → definitions and notation → reasoning from first principles → small example → assumptions and limits | Derive a result by hand and confirm it with an invariant, counterexample, or numerical check. For tooling, verify the expected command output and explain a failure. |
| Data and Model Development | Task and baseline → data and target → method → evaluation → error analysis | Explain how the split and metric fit the task. Inspect representative errors or a leakage risk when relevant. |
| Generative and Intelligent Systems | Task → inputs, outputs, and contracts → mechanism → representative cases → failure analysis | Compare expected and observed behavior on a representative case and a relevant failure, such as missing context or malformed output. |
| AI Systems and Production Engineering | Requirement → constraints and interfaces → design → measurements and failures → trade-offs | Use a test or measurement of relevant latency, throughput, resource use, reliability, or safety, with the conditions stated. |
| Research and Integration | Question → hypothesis or acceptance criteria → protocol or design → results → limits and next question | Compare against a baseline under stated conditions. For research, report uncertainty or confounders. For a capstone, show the evidence for its acceptance criteria. |

## Choose the document form

| Document | Starting point | Contents in reading order |
| --- | --- | --- |
| Domain index | [Domain README](../templates/domain-readme.md) | Scope, prerequisites, domain outcomes, lesson sequence, checkpoint. |
| Lesson entry or lab | [Lesson README](../templates/lesson-readme.md) | Outcomes, prerequisites, explanation, runnable task, pass criteria, reference output if available. |
| Knowledge explanation or standalone article | [Knowledge article](../templates/knowledge-article.md) | Question, concepts and notation, mechanism, worked example and verification, interpretation and limits. |
| Experiment or benchmark | [Experiment note](../templates/experiment-note.md) | Question and baseline, reproducible protocol, results, uncertainty and limitations. |
| Reusable reference result | [Reference output](../templates/reference-output.md) | Purpose, inputs and reproduction method, result, interpretation. |

## Explain notation in context

- Define unfamiliar symbols, abbreviations, subscripts, and operators at first meaningful use. When several recur, put a short `Notation` / `Ký hiệu` section before the derivation or first dense block of formulas. Use the form `Symbol | How to read it | Meaning here`. In a short document, an inline definition can serve the same purpose.
- Distinguish the name from the role. For example, `a` and `b` are Latin letters and could be matrix entries. `α` (alpha) and `β` (beta) are Greek letters whose roles depend on the formula. In a regression lesson, `b` might be a bias and `β` might be a coefficient vector. Include only symbols the document uses.
- State the shape, units, index range, or held-fixed variables when they affect interpretation. If code or a diagram uses another name for the same quantity, explain the correspondence where it helps the learner follow the example.
- Keep symbols, assumptions, numerical examples, and pass criteria aligned across English and Vietnamese. If an example or diagram can be read on its own, define any unfamiliar labels it needs in the caption or nearby prose.
