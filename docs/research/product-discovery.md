# Product discovery protocol

Status: planned study; no interviews/trials completed. Owner: cuthanhcam. Reviewed: 2026-11-24.

## Questions

Is reconstructing computational results a recurring enough problem to justify a framework? Is the initial user a solo Python developer? Does connected execution/evaluation evidence reduce work compared with scripts or existing tools?

## Procedure

1. Ask the maintainer and two independent potential users to show a recent workflow and a result they struggled to explain. Record actual behavior/frequency instead of hypothetical feature votes.
2. Capture inputs, changed code/config, storage, evaluation, reconstruction time, and privacy constraints. Use sanitized descriptions, not copied proprietary data.
3. Recreate a small synthetic/public version using scripts and Git/JSON. Try one relevant existing tool. Record setup, missing capabilities, and ongoing maintenance.
4. Test a paper walkthrough or prototype of the Cairn journey. Observe help required, missing evidence, and understanding of incompatible comparison.
5. After M1, repeat with runnable code and the adoption thresholds in [business](../product/business.md). Seek use on a second workflow, not just demo completion.

## Evidence and decision

Use the [experiment template](../templates/experiment.md): participant role without unnecessary personal information, date, existing alternative, observed pain, protocol, measurement boundaries, interventions, outcomes, limits. Separate observed behavior, opinion, and maintainer inference.

If recurring pain and reduced effort are observed, review PD-01/02/05 and freeze M1. If tracking UI is primary, evaluate MLflow integration. If cluster/container execution dominates, evaluate a specialized orchestrator. If scripts remain simpler, narrow Cairn or stop duplicating orchestration. Qualitative samples guide a decision, not market-size claims.
