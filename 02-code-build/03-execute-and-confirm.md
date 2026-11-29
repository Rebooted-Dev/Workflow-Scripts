# Workflow: Execute and Confirm

## Purpose
Run [`01-execution.md`](./01-execution.md) followed by [`02-confirm-execution.md`](./02-confirm-execution.md) in one pass, ending at the mandatory terminal gate [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md).

## Completion Bar & Steps
1. **Execute (`01-execution.md`):** implement in phases, meet the Verification Bar per phase and at finalization, update plan ticks and owning-repo logs.
2. **Confirm (`02-confirm-execution.md`):** audit every task and criterion against code and verification evidence, fix ticks in both directions, append the addendum.
3. **Resolve terminal outcome and run [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md) (mandatory for every outcome):**
   - **`Verified Complete`** — all Verification Bar items pass and every committed in-scope task/criterion is verified except the terminal filing pair → **Full completion** mode (reconcile ticks/logs/TODO, run `wf archive` per `## Artifact lifecycle`, apply `✅ COMPLETED` only after filing verifies).
   - **`Not Eligible`** — any check blocked, skipped, failed, partial, or under-evidenced → **Reconcile only** mode (tick verified tasks, reconcile logs/docs/TODO, no further moves; plan stays active with no completion marker or archive).
4. **Final check before reporting:** run `wf plan lint --require-tier --state <plan-at-actual-current-path>` (or `check-plan.sh --require-tier --state`), confirm `OK`, and report `Implementation verification`, `Package filing`, and the actual current plan path.

## Related
[`01-execution.md`](./01-execution.md) · [`02-confirm-execution.md`](./02-confirm-execution.md) · [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md)
