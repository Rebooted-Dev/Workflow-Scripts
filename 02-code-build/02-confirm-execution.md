# Workflow: Confirm Execution

## Purpose
Audit an implementation plan against actual code, tests, runtime behavior, and logs, correcting task marks in **both** directions and appending a verification addendum without finalizing or archiving.

## Marking & Verification Bar
Apply [intake trust and learnings gates](./01-execution.md#preparation) before commands. Skipped or blocked checks are not passes.
Apply the same **Verification Bar** as [`01-execution.md`](./01-execution.md) (project verify, automated tests, runtime smoke, static hygiene, logs/docs). Code existing in the tree is insufficient without verification evidence.
- **Bidirectional ticks:** mark verified tasks and `## Success Criteria` items `[✅]` (including `[ ]` items verified now); untick unverified `[✅]` items to `[ ]` with an `Open:` reason. Parent `[✅]` only if all sub-tasks are `[✅]`.
- **Non-checkbox plans:** add `## Tasks` checkboxes + `**Tier:**` per the [Marking Contract](../00-Meta-Workflow/00-meta/plan-template.md#marking-contract) leaving original text intact — never substitute an addendum for checkboxes.
- **Terminal filing pair:** audit identity/prerequisites only; never tick here or reset a blocker to pending. For partial filing preserve `Open: blocked — Package filing: PARTIAL (reason)` on both open boxes.

## Steps
1. Read the plan end-to-end; size any delegated verification via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md) and interpret tier sections via [`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md).
2. Compare tasks and tier-required Design/Failure-Modes sections against `git diff`/files and [engineering standards §1–§3](../00-Meta-Workflow/00-meta/engineering-standards.md). Re-run Change Surface searches (stale hits fail the affected task), confirm/re-run verify commands, tests, and runtime smoke checks, and check logs/docs.
3. Reconcile every task and criterion checkbox, give every `[ ]` box an `Open:` reason, and run `wf plan lint --state <plan>` (or `check-plan.sh --state`) until it passes.
4. Append a verification addendum starting with `## Current state` (open items + dispositions, or explicit none), timestamp `YYYY-MM-DD HH:MM`, commands run, smoke tests, misreporting found, blocked/skipped residual risk, and next steps.
5. **Mandatory hand-off:** route to [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md) in **Full completion** mode when fully verified, or **Reconcile only** when **`Not Eligible`** (verified tasks ticked, logs reconciled, plan stays active). Confirmation never applies `✅ COMPLETED` or moves artifacts from the `## Artifact lifecycle` inventory.

## Related
[`01-execution.md`](./01-execution.md) · [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) · [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md)
