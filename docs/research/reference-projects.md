# Reference projects and reading plan

Status: source cloned and README/license entry points inspected, 2026-11-24. No upstream application was installed, executed, benchmarked, or security-audited. Descriptions summarize upstream material; study priorities are Cairn inferences.

## Product scope and visible outcomes

| Project | Product scope | Inspect / Cairn question |
| --- | --- | --- |
| [redun](https://github.com/insitro/redun) | Python workflows, incremental reuse, provenance | Call history, cache invalidation, linked computation evidence |
| [Metaflow](https://github.com/Netflix/metaflow) | Data/ML flows from workstation toward production | First flow, artifacts, inspection and resume experience |
| [MLflow](https://github.com/mlflow/mlflow) | Experiment tracking and evaluation | Runs, parameters, metrics, artifacts, comparison |
| [AiiDA](https://github.com/aiidateam/aiida-core) | Computational science with provenance | Entity/process model and provenance queries |
| [Kedro](https://github.com/kedro-org/kedro) | Structured data-science pipelines/catalogs | Project structure and dataset boundaries |
| [Kedro-Viz](https://github.com/kedro-org/kedro-viz) | Pipeline visualization/inspection | Graph and metadata presentation |
| [DVC](https://github.com/iterative/dvc) | Data/model versioning, pipelines, experiments | Code/data/parameter identity and experiment outcomes |
| [Flyte](https://github.com/flyteorg/flyte) | Distributed execution platform | Resources/execution contracts; beyond initial MVP |
| [Parsl](https://github.com/Parsl/parsl) | Parallel Python dataflow | Separate task logic from resource configuration |
| [Snakemake](https://github.com/snakemake/snakemake) | Rule/file-based reproducible analysis | Scientific workflow structure and file dependencies |
| [ClearML SDK](https://github.com/clearml/clearml) | Client experiment/pipeline management | Task tracking; SDK alone is not the full platform |
| [ClearML Agent](https://github.com/clearml/clearml-agent) | Task execution agent | Worker/environment responsibilities |
| [Dagster](https://github.com/dagster-io/dagster) | Asset-oriented orchestration | Materializations, lineage, asset metadata |
| [Prefect](https://github.com/PrefectHQ/prefect) | Python orchestration/operational visibility | Run states and local/server boundary |
| [Dask](https://github.com/dask/dask) | Parallel Python task graphs/collections | Execution boundaries; not a comparison UI |
| [Nextflow](https://github.com/nextflow-io/nextflow) | Portable pipelines with resume/reuse | Task identity and retained-output requirements |
| [Orcapod](https://github.com/walkerlab/orcapod) | Existing compute pipeline reference | Model/store/orchestration boundaries |

## Reading order and product output

1. Start with redun, Metaflow, and MLflow. Attempt the same transform/evaluate/compare journey separately in each and record extra glue required. Do not assume they form a ready-made combined stack.
2. Read AiiDA for provenance and Kedro/Kedro-Viz for project/inspection experience. The [Kedro-Viz demo](https://demo.kedro.org/) is a viewing entry point; it was not operated or validated here.
3. Use DVC, Parsl, Snakemake, Dask, and Nextflow to challenge identity, files, parallelism, and scientific scope. The [Snakemake catalog](https://snakemake.github.io/snakemake-workflow-catalog/docs/catalog.html) provides real-workflow reading material.
4. Read Flyte, ClearML Agent, Dagster, and Prefect for later operations. Their broad scope is not a requirement to reproduce every platform feature.

The Cairn hypothesis is connected execution → artifacts → evaluation → compatible comparison with low local setup cost. A feature list alone is not differentiation. Use the [discovery protocol](product-discovery.md) and measure friction before expanding [business scope](../product/business.md).

## Inventory and licensing boundaries

The tracked [checkout manifest](reference-checkouts.json) records upstream URLs, exact inspected commits, shallow status, README locations, and observed root licenses. New clones use depth 1 and a single default branch. Orcapod was left unchanged. This is a research snapshot, not a dependency lockfile. References are ignored and are not submodules.

The reference set contains 17 repositories, including Orcapod. Root license labels are observations, not a dependency/asset audit. Additional notices such as Kedro-Viz COPYING.txt apply to their respective content.

ClearML differs by component: SDK and agent root licenses are Apache-2.0, but inspected clearml-server LICENSE declares Server Side Public License v1. The server is excluded from this Open Source reference set and preserved separately at ignored `temp/license-review/clearml-server`. See the [server license](https://github.com/clearml/clearml-server/blob/master/LICENSE) and [SDK license](https://github.com/clearml/clearml/blob/master/LICENSE). Public source availability does not imply uniform licensing across a product.

No upstream code, dependencies, licenses, or application data is included in Cairn commits. Cairn's license remains undecided.

## Recreate or update references

Clone each manifest URL into ref/<name>. Example:

```sh
git -c core.longpaths=true clone --depth 1 --single-branch https://github.com/insitro/redun.git ref/redun
git -C ref/redun rev-parse HEAD
```

Default heads move; compare with the recorded commit. Fetch that exact commit for historical reproduction if the server permits it. Preserve existing local edits. Deliberate reference updates need a new recorded revision and study observations.

Cloning establishes source availability, not installability, runtime compatibility, feature parity, benchmark results, or market fit.
