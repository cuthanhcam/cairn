# Business and positioning

Status: product hypotheses, not validated market research. Owner: cuthanhcam. Reviewed: 2026-11-24.

## Proposition

For developers iterating on local batch computations, Cairn connects execution history, immutable artifacts, and comparable evaluation evidence. The intended benefit is less manual reconstruction and fewer misleading comparisons after inputs, code, or evaluation change.

Cairn is initially a developer framework and research project. No SaaS offering, pricing, paying customer, revenue projection, or market-size estimate is established.

## First segment and workloads

| Workload | Priority | Reason |
| --- | --- | --- |
| Versioned JSON/CSV processing on one workstation | v0.1 validation | Small deterministic fixture, no providers or accelerators |
| Comparing retrieval configurations | M3 validation | Dataset identity, per-query evidence, quality trade-offs |
| Inference performance research | Later | Requires timing discipline, hardware metadata, repeated real execution |
| Shared enterprise cluster orchestration | Outside initial scope | Tenancy, operations, identity, and recovery would dominate development |

ARR retrieval from the foundation is only a possible reference workload. Its business rules and private data do not belong in the core. Validate with synthetic or public fixtures and do not assume company-system access.

## Alternatives and build-versus-adopt

| Alternative | Existing capability | Cairn hypothesis / decision rule |
| --- | --- | --- |
| Scripts, Git, JSON reports | Low-overhead direct execution | Build only if linked provenance and comparison remove recurring manual work |
| Dask | Python task graphs and parallel computing | Focus on execution evidence and evaluation contracts; make no scheduler speed claim |
| Nextflow | Workflow execution, caching, resume | Learn identity/output-retention lessons; evaluate it when container/HPC workflows dominate |
| MLflow Tracking | Runs, parameters, code versions, metrics, artifacts | Consider integration before duplicating tracking facilities or UI |
| Orcapod | Local reference has model/store/orchestration boundaries and Rust bindings | Learn separation of concerns without inheriting all packaging costs |

The expanded [reference catalog](../research/reference-projects.md) covers redun, AiiDA, Metaflow, Kedro, DVC, Flyte, Parsl, Snakemake, ClearML, Dagster, and Prefect, with reading priorities and evidence boundaries. Evaluate redun, Metaflow, and MLflow first before treating the combined journey as differentiation.

Capability descriptions derive from [primary sources and local inspection](../research/sources.md); differentiation and fit are Cairn's inferences. This is a focused comparison, not an exhaustive competitive ranking. If alternatives complete the journey with less maintenance, narrow Cairn to an evaluation/provenance layer or stop duplicating orchestration.

## Adoption hypothesis

Start with a Git repository and runnable local example, then a Python package after naming and licensing gates. The adoption loop is run an example → replace one task → inspect evidence → compare a change → repeat on another day.

Proposed discovery thresholds: two independent developers complete the journey without maintainer intervention; at least one applies it to a second real workflow; both can explain a failed or incompatible comparison from its report. Record setup time, manual interventions, missing evidence, and preference against the current workflow. These small thresholds guide an experiment, not a market-fit claim.

## Cost and future commercial choices

Initial costs are maintainer time, packaging, cross-platform tests, contract maintenance, and storage growth. Measure bytes per run and debugging time. Avoid recurring service operations until shared remote execution has a demonstrated user need.

An open framework with support or a managed service are possible later models, both unselected. Resolve licensing before distribution. Validate a buyer, operational problem, and willingness to pay before designing commercial infrastructure. The [decision register](decisions.md) owns these choices.
