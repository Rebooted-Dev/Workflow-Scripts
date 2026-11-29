# Workflow: Execution

## Purpose
Execute a plan in dependency-ordered phases with verification, plan ticks, and owning-repo logs. Use when implementing an agreed plan.

## Preparation
1. Check `git status`, confirm goal/acceptance criteria, and locate the plan under `<metadata-root>/plans/` (or host-permitted `build/`) via [`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md#metadata-root-resolution).
2. Run `wf plan lint --require-tier <plan>` (or `check-plan.sh --require-tier`). Fix missing checkboxes, `**Tier:**`, or proportional `## Artifact lifecycle` inventory + terminal filing pair per [`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md#artifact-lifecycle-and-terminal-filing) without raising the tier.
3. Load tier-required Design/Decision sections and [engineering standards §1–§5](../00-Meta-Workflow/00-meta/engineering-standards.md). Size delegation via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md); the orchestrator is the sole writer of the plan file.

## Verification Bar (every phase and finalization)
1. **Project verify command** from `AGENTS.md`/scripts/Makefile (state explicitly if none exists).
2. **Automated tests** covering the change (add a regression test for bug fixes when practical).
3. **Acceptance / runtime smoke** when changing UI, APIs, CLI, IPC, providers, or export/render.
4. **Static hygiene:** lint/types + `git diff` review for unintended changes or secrets.
5. **No skipped success:** blocked/unrun checks stay `[ ]` with residual risk recorded; never tick `[✅]` without evidence.

## Implementation Loop (Per Phase)
1. **Define phase:** scope, out-of-scope, touch points, and concrete exit criteria mapped to the Verification Bar.
2. **Implement:** reuse existing helpers per [engineering standards §2](../00-Meta-Workflow/00-meta/engineering-standards.md); re-run Change Surface searches after edits and classify hits (unexplained stale hits leave the task incomplete). Record shortcuts in `## Deferred & Debt` (location, trigger, severity).
3. **Post-edit review & verify:** check boundaries/error handling against [engineering standards §1–§3](../00-Meta-Workflow/00-meta/engineering-standards.md); run the Verification Bar; on failure, fix before retrying.
4. **Update plan & logs immediately:**
   - **Must** tick (`[✅]`) every verified task (`Verify:` + Verification Bar) and `## Success Criteria` item now — except the gate-owned terminal filing pair, which stays `[ ]` (`Open: pending`). Give every open box an `Open:` reason (`pending`, `blocked`, `deferred`, `retired`).
   - Run `wf plan lint --state <plan>` (or `check-plan.sh --state`) and fix every reported line; include verification evidence and phase checkpoint SHA/`git stash create` ref per [engineering standards §5](../00-Meta-Workflow/00-meta/engineering-standards.md).
   - Log in the repository that **owns the changed files** via `wf log` (and `wf trouble` **only** for bugs or non-trivial investigation; skip for routine changes).

## Finalization
- Re-run the Verification Bar across the full change set and check `git diff` for secrets.
- Always hand off the updated `## Artifact lifecycle` inventory and evidence to [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md) (Full completion if all committed in-scope items verify; Reconcile only otherwise). Execution never moves artifacts, applies `✅ COMPLETED`, or ticks the filing pair.

## Related
[`02-confirm-execution.md`](./02-confirm-execution.md) · [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) · [`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md) · [`../05-review/01-code-review.md`](../05-review/01-code-review.md)
