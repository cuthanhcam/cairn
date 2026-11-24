# Sources and rationale

Reviewed: 2026-11-24. Sources inform choices; product fit and implementation remain unverified.

The expanded [reference catalog](reference-projects.md) and [checkout manifest](reference-checkouts.json) record the additional upstream projects, exact locally inspected revisions, and observed licenses. Source availability is verified; runtime capabilities have not been exercised.

| Primary source | Finding used | Cairn interpretation |
| --- | --- | --- |
| [Dask delayed best practices](https://docs.dask.org/en/stable/delayed-best-practices.html) | Guidance against hidden globals and input mutation | Explicit dependencies and separate graph declaration |
| [Nextflow caching/resume](https://docs.seqera.io/nextflow/cache-and-resume) | Reuse depends on task identity and retained work outputs | Verify identity and artifacts; distinguish Cairn resume/cache |
| [W3C PROV overview](https://www.w3.org/TR/prov-overview/) | Provenance concerns entities, activities, and people producing data | Link artifacts and execution; no PROV conformance claim |
| [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/) | Runs record parameters, code versions, metrics, and files | Evaluate integration before duplicating tracking/UI |
| [Diataxis](https://diataxis.fr/) | Tutorials, how-to, reference, explanation serve different needs | Separate design from future runnable guides |
| [uv projects](https://docs.astral.sh/uv/guides/projects/) | Environment and lockfile workflow | Candidate workflow; commit lockfile during scaffold |
| [Python subprocess](https://docs.python.org/3/library/subprocess.html) | Process creation, completion, timeout handling | Explicit process boundary; test OS-specific tree cleanup |
| [SQLite atomic commit](https://www.sqlite.org/atomiccommit.html) | Durability has filesystem/hardware assumptions | Do not equate DB transaction with artifact+DB atomicity |

## Workspace references

The user-requested repositories supplied organizational examples; authorship is not assumed:

- `D:/Workspace/Aegis`: product-first README, navigation, architecture communication, ignore conventions.
- `D:/Workspace/cinis`: explicit delivered/planned status, product/domain/architecture/delivery/development boundaries, canonical backlog, ADRs, evidence limits.
- `D:/Workspace/learn-dotnet`: concise entry point, contribution navigation, editor conventions, reproducible checks.
- Orcapod: [pinned local review](orcapod.md).

Cairn adopts conventions appropriate to its stage, not neighboring licenses, branch policies, language versions, services, or verification claims. Findings and Cairn inferences are separated above. No external certification or feature-parity claim is made.
