# Product charter

Status: working baseline for discovery. Owner: cuthanhcam. Reviewed: 2026-11-24.

## Purpose

Cairn helps developers turn batch computations into inspectable runs and assess changes using explicit evidence. The unit of value is an understandable result: which input snapshot, implementation, configuration, environment, and evaluation produced it.

The name evokes stones marking a path, reflecting a computation's trail back to its inputs. Cairn is a working project name; trademark, domain, distribution, and import-name suitability have not been established.

## Initial user and problem

The initial user is a Python-capable developer or research engineer running trusted code on one workstation. Today that person coordinates scripts, output directories, and comparison reports manually. A computation can finish without leaving enough evidence to explain or compare its result after code and data change.

The maintainer is the first design partner. External demand, paying customers, and product-market fit have not been demonstrated.

| Trigger | User job | Observable value |
| --- | --- | --- |
| Scripts acquire dependencies | Declare the computation explicitly | A validated graph and bound inputs |
| A result looks wrong | Inspect its origin | Trace inputs, versions, attempts, artifacts, and errors |
| A parameter changes | Assess the change | Compatible baseline/candidate evidence and metric deltas |
| A run fails | Understand completed work | Preserved committed outputs and clear failure boundaries |

## Principles

Correctness precedes concurrency. Explicit contracts precede inferred dependencies. Local operation precedes services. Evaluation uses the ordinary task mechanism with a specialized result schema and remains optional. Domain integrations belong in plugins. Performance, durability, and reproducibility claims require evidence.

The core supports general computations. Synthetic data processing proves independence from ML; retrieval evaluation tests the value of comparisons. Model inference and scientific computing are later validation domains.

## Success and boundaries

The MVP succeeds when another developer completes the [acceptance journey](scope.md), explains a failure, and compares two compatible runs without a server or manual metadata reconstruction. Adoption thresholds are hypotheses in the [business document](business.md).

The [scope document](scope.md) owns exclusions and milestone boundaries. Cairn initially avoids cluster scheduling, streaming, durable business transactions, visual editing, and multi-tenant hosting. Integrate specialized tools when their capabilities fit the user's job better.
