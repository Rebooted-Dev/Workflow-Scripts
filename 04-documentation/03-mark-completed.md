# Workflow: Mark Completed and Verify Implementation

## Purpose & Terminal Authority
Verify every plan task (ticked or `[ ]`) against code and evidence, reconcile owning-repo logs/docs/TODO, and — in Full completion mode — file the completed plan package. This is the **sole** workflow that applies `**Status:** ✅ COMPLETED`, ticks the designated gate-owned terminal filing pair ([Artifact Lifecycle and Terminal Filing](../00-Meta-Workflow/00-meta/plan-template.md#artifact-lifecycle-and-terminal-filing)), and archives packages per the **host repository's** policy.

## Modes
| Mode | When | Scope |
|------|------|-------|
| **Full completion** | `Verified Complete`: all committed in-scope tasks/criteria verified except the terminal filing pair (external/non-goal debt stays open and routed without blocking) | Phases 1–5; Phase 4 steps 1, 2, 4, 5, 6, 7 then deferred step 3 (`wf archive`) |
| **Reconcile only** | `Not Eligible`: any check blocked, skipped, failed, partial, or under-evidenced | Phases 1–3; Phase 4 steps 1, 2, 4, 5, 6, 7; Phase 5 (no marker, no filing) |

In Reconcile only mode, individually verified tasks still get `[✅]`; the terminal filing pair stays `[ ]` until step 3 verifies filing. Use `Open: pending` only if unblocked; preserve blockers. For partial filing use `Open: blocked — Package filing: PARTIAL (reason)` on both boxes.

## Steps

### Phase 1: Locate Plan & Artifact Lifecycle Intake
Apply [trust and learnings gates](../02-code-build/01-execution.md#preparation) before commands. Verifiers are read-only; the orchestrator verifies findings directly and owns plan, log and filing writes.
1. **Named target first:** use the supplied plan path, else search only `<metadata-root>/plans/**` (never archive directories by default). Exclude `README.md`/`TODO.md`; ask if multiple candidates remain.
2. **Extract all tasks & criteria:** **Unticked tasks are in scope** (`- [ ]` and `1. [ ]`), plus `## Success Criteria`. Convert prose/todo plans additively per the [Marking Contract](../00-Meta-Workflow/00-meta/plan-template.md#marking-contract). Use `[✅]` only (normalize `[x]`/`[✓]` when verified, reset to `[ ]` when not).
3. **Artifact lifecycle intake (before any task-coverage, eligibility, or lint decision):** ensure a proportional `## Artifact lifecycle` table exists (never raise tier or rewrite history) and validate **exactly one** gate-owned filing task paired with **exactly one** filing criterion (repair missing half; block on duplicates).

4. Apply the [legacy conversion rule](../00-Meta-Workflow/00-meta/plan-template.md#tier-rule--status-set), retaining all exit criteria, and require `wf plan lint --require-tier <plan>` to pass.

### Phase 2: Sized Verification
Size verification via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md) and [`agent-spawning-policy.md`](../00-Meta-Workflow/00-meta/agent-spawning-policy.md) (localized: 1 verifier; bounded: 2–3; broad: evidence-justified parallel roles within host cap). Map every task to a verifier reading actual source files and citing command/snippet evidence or flag (`False completion`, `Incomplete`, `Not implemented`, `Docs not updated`).

For each implementation task and criterion cite **both** inspected source locations and observed command/test results. Rerun missing or stale checks. If either form of proof remains unavailable for committed scope, reset affected boxes to `[ ]` and use **Reconcile only**.

### Phase 3: Mark Tasks vs Flag
Tick `[✅]` for verified tasks (parent `[✅]` only if all sub-tasks are `[✅]`); leave open/blocked/deferred/retired tasks `[ ]` with an `Open:` reason; leave unverified claims `[ ]` and flag. Assess the terminal filing pair for identity/prerequisites only — never tick it here.

### Phase 4: Reconcile Logs, Docs, TODO, and Archive (Order: 1, 2, 4, 5, 6, 7, then deferred 3)
1. **Changelog:** add/update entries via `wf log` in the owning `<metadata-root>/changelog/` per [`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md) (or documented single-file legacy fallback) for verified work only.
2. **Troubleshooting:** for verified fixes check that `wf log fixed` and `wf trouble` entries and index rows accompany the fix in the same commit (documented [zero-investigation waiver](../03-debugging/02-bug-fix-workflow.md) excepted; never waive security fixes). Reconcile missing records and report any prior omission.
   - Check [Agent Learnings](../02-code-build/01-execution.md#agent-learnings) in both modes; validate warranted new `NOTED` entries with cited sources.
4. **Related docs:** remove or fix `docs/` claims contradicted by verification.
5. **Reconcile host task tracking and open Deferred & Debt (both Full completion and Reconcile only):** resolve tracker via [`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md). Reconcile **verified plan tasks** in TODO as complete; transfer/preserve **open Deferred & Debt** with location, trigger, and severity (a trigger prompts **reassessment**, not closure — close only when remediated + **acceptance criteria** verified or **retired**). Report **unresolved** tracker routing without claiming transfer.
6. **Plan status lines (no final marker yet):** write `Implementation verification: VERIFIED` (or `NOT VERIFIED`) and `Package filing: PENDING` (preserve prior `BLOCKED`/`PARTIAL` unless contrary evidence), plus `Open:` reasons on all `[ ]` boxes.
7. **Pre-filing lint (both modes, before any move):** run `wf plan lint --require-tier --state <plan>` (or `check-plan.sh --require-tier --state`) on the current path; resolve every reported line before deferred step 3.
3. **Plans-Completed package filing — Full completion only (after steps 1, 2, 4, 5, 6, 7 pass):**
   - Resolve archive policy from the **host repository** (`AGENTS.md`, `wf.conf`). If host policy is absent or contradictory, block filing (`archive blocked: policy unresolved`, `Package filing: BLOCKED`, no moves, no `✅ COMPLETED`). Never overwrite existing destinations or create duplicate index rows; sanitize or exclude sensitive/privacy evidence before archiving (record safe metadata only).
   - **Automated primary path:** run `wf archive <plan> [--category <cat>] [--bundle | --flat]`. It executes the journaled 8-step move (without overwrites), rebases outgoing/inbound links, prepends idempotent locked rows to `completed/index.md` and `changelog/index.md`, updates `TODO.md`, sets `Package filing: VERIFIED` before ticking the filing pair and writing `**Status:** ✅ COMPLETED`, and verifies `wf plan lint --require-tier --state` + scoped link check on the **actual current plan path**. Interrupted runs are **resumable** from `<metadata-root>/.wf/archive-<slug>.json` without duplicate rows.
   - **Manual fallback (when `wf` is unavailable — ≤40 lines):**
     1. Inspect `## Artifact lifecycle`: retain live docs, logs, and external-repo records in place with their reason; record source→destination mappings for task-exclusive artifacts before moving (`os.rename`, no overwrite).
     2. Move task-exclusive artifacts to `<host-archive>/<category>/`, moving the main plan last; rebase outgoing links and inbound references in active metadata/`docs/`.
     3. Prepend one row at top of `completed/index.md` and one `plan` row at top of `changelog/index.md` (check for existing rows to avoid duplicates), and mark the matching `TODO.md` item `[✅]` with the new path.
     4. Verify inventory, indexes, and run `wf plan lint --require-tier --state` (or `check-plan.sh --require-tier --state`) + `check-active-markdown-links.sh --root <repo> --scope <dst> --scope <inbound>` with filing pair still unchecked; only then record `Package filing: VERIFIED`, tick the filing pair, and apply `**Status:** ✅ COMPLETED` (only if `Implementation verification` is also `VERIFIED`).
     5. **After final marking:** re-run the combined lint on the **actual current plan path**. If any final-path check or filing step fails, stop moves, remove `✅ COMPLETED`, reopen both filing boxes with `Open: blocked` and the reason, set `Package filing: PARTIAL` if anything moved (otherwise `BLOCKED`), and report actual paths for recovery.
     6. **Already-filed revalidation:** never blindly reset a previously verified pair or `BLOCKED`/`PARTIAL` reason when revalidating an already-filed plan.

### Phase 5: Output & Flagged Issues Report
Order flagged issues P0→P3, S0→S3 ([`severity-priority-rubric.md`](../00-Meta-Workflow/00-meta/severity-priority-rubric.md)). Always report `Implementation verification: VERIFIED | NOT VERIFIED`, `Package filing: PENDING | BLOCKED | PARTIAL | VERIFIED`, the actual current plan path, and the `--require-tier --state` lint result.

## Related
[`01-create-docs.md`](./01-create-docs.md) · [`02-sync-documentation.md`](./02-sync-documentation.md) · [`../01-planning-and-organizing/02-finalise-plan.md`](../01-planning-and-organizing/02-finalise-plan.md)
