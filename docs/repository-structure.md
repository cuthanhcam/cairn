---
kind: project-doc
id: repository-structure
title: Cairn repository structure
lang: en
status: draft
---

# Cairn repository structure

Use this layout as lessons and supporting materials are added. The [learning overview](learning-overview.md) covers five knowledge areas with 20 baseline domains and 7 proposed extensions. Each numbered folder in `domains/` owns its lessons. A learning path sets the study order by linking to existing lessons.

Keep baseline domain IDs and slugs stable from `00` to `19`. Preserve the baseline number when onboarding a corresponding lesson. Within those domains, give newly authored lessons numbers above the highest baseline lesson number, including numbers reserved for lessons to be onboarded later. Record the source commit and lesson path in the local reference map. Use `20`–`26` for proposed standalone extensions and link to shared lessons from any related domain.

## Repository tree

The tree shows the intended layout as content grows. Add each directory and supporting file when there is material to put in it.

```text
cairn/
├── README.md
├── ROADMAP.md / ROADMAP.vi.md               # Dependencies, milestones and checkpoints
├── instruction.md
├── .agents/skills/                         # Repository workflows for Codex
├── .github/
│   ├── workflows/
│   └── ISSUE_TEMPLATE/
├── .editorconfig
├── .gitignore
├── .python-version
├── pyproject.toml / uv.lock
├── Makefile
├── configs/                                # Domain registry and article field mapping
├── schemas/                                # Document and progress evidence contracts
├── scripts/                                # CLI entry points
├── tools/                                  # Shared parsing and validation
├── tests/                                  # Repository tool regression checks
├── templates/                              # Domain, lesson, experiment and article starters
├── docs/
│   ├── initialization.md
│   ├── learning-overview.md / learning-overview.vi.md
│   ├── lesson-coverage.md
│   ├── repository-structure.md
│   ├── conventions.md
│   └── architecture.md
├── domains/
│   ├── 00-setup-and-tooling/
│   ├── 01-math-foundations/
│   │   ├── README.md / README.vi.md
│   │   └── 01-linear-algebra-intuition/
│   │       ├── README.md / README.vi.md
│   │       ├── docs/
│   │       │   ├── en.md / vi.md
│   │       │   └── assets/
│   │       ├── code/
│   │       │   ├── projections.py
│   │       │   └── test_projections.py
│   │       ├── notebooks/
│   │       │   └── projection-demo.ipynb
│   │       ├── assessment/
│   │       │   ├── README.md
│   │       │   └── rubric.md
│   │       └── outputs/
│   │           └── projection-reference.md
│   ├── 02-ml-fundamentals/
│   └── ...                                 # See the generated domain index
├── learning-paths/
│   └── 01-core-foundations-and-ml.md / 01-core-foundations-and-ml.vi.md
├── roadmap/
│   └── master-domains.md                    # Generated registry view
├── progress/
│   ├── README.md                           # How to save learner evidence
│   ├── ledger.yaml                         # Recorded evidence
│   ├── ledger.md                           # Generated reader view
│   ├── evidence/                           # Reviewed work, organized by lesson ID
│   └── snapshots/
├── assets/                                 # Shared illustrations
├── articles/
│   └── residuals-and-model-misspecification.md / residuals-and-model-misspecification.vi.md
├── projects/
│   └── tabular-ml-baseline/
│       ├── README.md
│       ├── src/
│       ├── tests/
│       └── reports/
├── research/
│   └── experiments/
│       └── bootstrap-interval-coverage/
│           ├── README.md
│           ├── code/
│           └── results/
├── refs/                                   # Local references and lesson mappings
└── temp/                                   # Local scratch files and generated runs
```

## Names and ownership

- Use lowercase ASCII kebab-case for directory and file names, with `README.md` as the index convention. Use two digits for domain and lesson folder prefixes. Allocate new lesson numbers after the reserved baseline range where applicable. Show recommended order in the domain index or learning path.
- Store domain and lesson IDs as strings such as `"01"` and `"01.01"`. Retain both IDs when reordering or renaming. Keep an established ID if the lesson changes location and update its index links. Cite lessons by ID with a relative link to their README.
- Use `README.md` and `README.vi.md` for bilingual indexes. Use `en.md` and `vi.md` for a lesson article in `docs/`. Use `<slug>.md` and `<slug>.vi.md` for named documents. Link the language pair below the title.
- Plan Vietnamese editions for the roadmap, learning overview, learning paths, domain and lesson entry points, and lesson explanations. Project rules and operational records default to English. Add a Vietnamese edition to a supporting exercise or artifact when it helps with the lesson.
- Keep scope and conventions in root instructions and `docs/`. Keep a lesson-specific explanation in its own `docs/`. Use `articles/` for an explanation that stands on its own across lessons, such as a synthesis of residual analysis across regression and evaluation. Link to the shared article from each relevant lesson.
- Keep the lesson's required evidence in its README or rubric. Put selected results, reusable examples, or small reports in `outputs/`. Put generated logs, large artifacts, and scratch results in `temp/`. Record commands, inputs, and assumptions so someone can reproduce important results.
- Keep shared evidence once. The progress tracker records the lesson ID, demonstrated L1–L5 depth, and an evidence link. The roadmap records dependencies and checkpoints. The learning path records the chosen sequence. Each links to the authoritative lesson entry.
- Create a dedicated `pyproject.toml` and lockfile at the smallest boundary that actually shares dependencies, such as a project or a group of labs that runs together. Record the working directory and exact command in the relevant README.

## Inside a domain and lesson

| File or directory | Role |
| --- | --- |
| Domain `README.md` and `README.vi.md` | Domain scope, prerequisites, outcomes, lesson table in suggested order, and links to the domain checkpoint. |
| Lesson `README.md` and `README.vi.md` | Short entry point with objectives, prerequisites, routes to article and lab, commands, and completion criteria. |
| Lesson `docs/en.md` and `docs/vi.md` | Explanation in depth. Add the pair when derivations, illustrations, or examples warrant a separate article. Put images used by both languages in `docs/assets/`. |
| Lesson `code/` | Runnable implementation, comparison code, and lesson tests. Keep small tests beside their implementation and group larger suites in `code/tests/` when useful. |
| Lesson `notebooks/` | Exploratory work or an interactive narrative. Import reusable implementation from the lesson code where practical. |
| Lesson `assessment/` | Exercises, quizzes, or a rubric. Use Markdown for human-facing tasks. Add structured quiz data when a tool consumes it. |
| Lesson `outputs/` | Small, reviewed learning artifacts such as a worked derivation, residual analysis, or a reproducible result summary. |

Create `outputs/` when a lesson has a result worth keeping, such as an annotated table, a
worked example, or a reusable checklist. A reference result should identify the input, how to
reproduce it, and what it demonstrates. It belongs with the lesson. The progress ledger can
link to separate evidence that the learner produced. See the
[01.03 unit-square reference](../domains/01-math-foundations/03-matrix-transformations/outputs/transformed-unit-square.md).

For a short lesson, start with the README pair and add folders as needed. The lesson can grow from problem and explanation to implementation, comparison, and evidence. Use the [learning overview](learning-overview.md) for domain scope and lab ideas.

## Authoring templates

| Content | Starting point |
| --- | --- |
| Domain index | [Domain README template](../templates/domain-readme.md) |
| Lesson or lab | [Lesson README template](../templates/lesson-readme.md) |
| Lesson explanation or standalone article | [Knowledge article template](../templates/knowledge-article.md) |
| Experiment | [Experiment template](../templates/experiment-note.md) |
| Reference result | [Reference output template](../templates/reference-output.md) |
| Learner evidence | [Learning evidence template](../templates/learning-evidence.md) |
| Publication review | [Article export checklist](../templates/article-export.md) |

Use the [lesson coverage guide](lesson-coverage.md) to choose the contents for a knowledge area and target depth. Follow the [document conventions](conventions.md) and [metadata schema](../schemas/doc-metadata.schema.json) for frontmatter, language editions, and export status. A lesson README defines the outcome and evidence required. The progress ledger records what was actually demonstrated.

See the [generated domain index](../roadmap/master-domains.md) for every domain name and the [tooling architecture](architecture.md) for how validation, the ledger, and article export fit together.
