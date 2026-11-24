# Evaluation and experiments

Status: proposed design. Reviewed: 2026-11-24.

## Result contract

An evaluator consumes candidate artifacts, dataset/reference snapshot, and EvaluationSpec. It emits a versioned artifact with evaluator identity/version, dataset digest, metric definitions, aggregates, counts, per-item results, errors, and evidence refs.

Each measurement declares name, value or null with reason, unit, direction (higher/lower/target), aggregation, and valid/failed/missing counts. Never silently convert failed samples to zero. Declare denominators, micro/macro averaging, and missing policy. Keep held-out test labels separate from iterative tuning.

v0.1 uses hand-calculated exact-match/accuracy. Retrieval recall@k follows retrieval fixtures. Core imports no ML framework/provider by default. Classification, regression, ranking, numerical tolerance, and data-quality metrics are later adapters.

## Comparisons and gates

Declare baseline/candidate IDs and changed dimensions. Direct comparison requires compatible dataset digest, sample IDs, evaluator version, metric semantics, and measurement protocol. Report incompatibility and allow inspection; never silently select a winner. Retain paired per-item results.

Gates use thresholds or deltas with explicit direction. Illustrative rule: recall@30 >= 0.85 and valid coverage >= 0.99. These are examples, not validated ARR goals. Distinguish evaluator execution failure from a completed evaluation below threshold. Do not collapse quality, latency, and cost into one score without declared weighting.

## Benchmarks

Separate framework overhead from workload performance. Record warm-up, repetitions, batch size, concurrency, workload size, hardware/runtime, cache state, raw samples, and exact measurement interval. Throughput is completed items divided by measured wall time in the declared window. Publish p50/p95 with sample count; small datasets do not establish tail behavior.

GPU timing may require synchronization; shared devices add noise. Training may need multiple seeds and dispersion. Do not claim statistical significance from a single mean difference. Uncertainty estimation is an extension. Every benchmark repeat executes actual work, never a cache hit.

## LLM assessment extension

Record provider/model revision, rubric/prompt version, parameters, redacted raw response, parsing result, and request budget. Allow abstention/insufficient evidence. Calibrate judges against human-reviewed samples: assessments are not automatically ground truth. Credentials and cost controls belong in adapters.

Ordinary workflows need no evaluator.
