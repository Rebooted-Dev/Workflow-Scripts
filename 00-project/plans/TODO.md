# Current Tasks

Keep this file up to date as tasks involving the `00-project/` directory are completed (check off items, add changelog row or troubleshooting entry as needed).

## Reference — filing completed plans

When a plan is finished, file it **only through the canonical terminal gate** — [`04-documentation/03-mark-completed.md`](../../04-documentation/03-mark-completed.md) in **Full completion** mode (gate reconciliation is step 0; never move plan files directly). The gate files the completed package per the host archive policy, including the artifact-inventory moves, index rows, and link effects; see [`plans-completed/README.md`](../plans-completed/README.md) for categories and layout. **Alternate:** `changelog/plans/` only when explicitly requested by the user.

## Active

- [ ] Review [Autonomous engineering with bounded agent learnings](autonomy-improvements/2026-12-26-unified-autonomy-and-agent-learnings-plan.md) as the proposed joint work queue for the two December drafts. — Open: pending — design review only; no pilot or implementation approved.
- [ ] **Consumer health-check Deferred & Debt** (from completed [implementation plan](../plans-completed/implementation/2026-10-14-consumer-health-check-implementation-plan.md); triggers unchanged):
  - [ ] Windows symlink support — `scripts/validation/health-check.sh`; trigger: a Windows consumer is in scope; severity: low.
  - [ ] Machine-readable `--json` output — health-check CLI; trigger: another tool needs structured output; severity: low.
  - [ ] Run the check across every consumer in the repo map — acceptance suite; trigger: the NuBible-App first-consumer run is stable; severity: low.
  - [ ] Reconcile the remaining GEMINI references and decide whether a presence/absence check is appropriate — setup docs and health-check catalog; trigger: `00-project-setup/README.md` and `skills/README.md` policy is reconciled; severity: medium.
  - [ ] Define backup retention/cleanup policy — consumer `project/build/health-check/`; trigger: backups accumulate enough to warrant a documented cleanup action; severity: low.
- [✅] [Consistent plan checkboxes and completion ticks](../plans-completed/implementation/2026-10-05-plan-checkbox-and-tick-consistency-implementation-plan.md) — verified complete 2026-10-05; committed and pushed (`28be480`, `v1.82`); filed to `plans-completed/implementation/`. Open Deferred & Debt carried below.
- [ ] **Consistent plan checkboxes Deferred & Debt** (from archived [`../plans-completed/implementation/2026-10-05-plan-checkbox-and-tick-consistency-implementation-plan.md`](../plans-completed/implementation/2026-10-05-plan-checkbox-and-tick-consistency-implementation-plan.md); triggers unchanged):
  - Refresh other host projects' `AGENTS.md` **Plans** rule and filing step — each host repository; trigger: next setup or update run in that host; S3.
  - Harness hook that ticks automatically — per-harness configuration; trigger: a silent open box reaches the owner after this fix; S3.
  - Retrofit archived plans — `plans-completed/` in each repository; trigger: an archived plan is reopened; S3.
  - `--state` in host pre-commit hooks — host repositories; trigger: the Workflow-Scripts hook proves stable; S3.
  - First unrelated plan executed under the new rules in a host — confirm it ends `check-plan.sh --state` OK with no follow-up scan; S3.
- [ ] [Claude Code subagent model routing](2026-09-27-claude-md-model-routing-implementation-plan.md) (T2, DRAFT, revised 23:42): approve, then add `sweeper`/`tracer` agent templates with fixed models, a short `CLAUDE.md` pointer plus documented fallback, a live check repeated per Claude Code upgrade, conditional create on update, warning-only checks, and token-efficiency cross-link.
- [ ] [Drag-Free-v2 engineering-quality and lifecycle proposal](Drag-Free-v2/2026-07-06-engineering-quality-and-lifecycle-proposal.md): decide the remaining open KIs recorded in its 2026-09-26 review addendum. Only KI-13 code-design/error-handling and KI-14 tiered plan sections are superseded; observability, architecture/ADR, greenfield, deployment, full debt ledger/budget, and registry work remain open. **Open KI-12 debt:** standalone ADRs in `<metadata-root>/decisions/`, location policy in `00-Meta-Workflow/00-meta/naming-conventions.md`; trigger: first T3 plan or first one-way decision; severity S3.
- [ ] Flash-UI forward plan-template pilot — deferred to the Flash-UI owner. Named follow-up: owner selects and explicitly authorizes the next non-trivial Flash-UI plan; then run the host-side `check-plan.sh` and post-build Change Surface searches in that host. No host edits before approval.
- [ ] **Quality-plan Deferred & Debt** (from archived [`../plans-completed/implementation/2026-09-25-planning-and-build-workflow-quality-implementation-plan.md`](../plans-completed/implementation/2026-09-25-planning-and-build-workflow-quality-implementation-plan.md); triggers unchanged):
  - Behavioral evidence — v1.82 Plan 03 harness; trigger: concept test passes; S2.
  - Superseded-plan lint — `scripts/validation/check-plan.sh`; trigger: first observed stale-TODO case; S3.
  - Research filename convention — `00-project/research/`; trigger: next meta-hygiene plan; S3.
  - Host-project verify gates — `00-project-setup/`; trigger: next project setup; S3.
  - Flash-UI forward plan-template pilot — host owner authorization; S3.
  - Standalone ADRs — `<metadata-root>/decisions/`; trigger: first T3 plan or one-way decision; S3.
- [ ] [v1.82-fixes plan set](v1.82-fixes/00-meta-v1-82-fixes-roadmap.md): Plan 01 source integrity Verified Complete (`9714c15`); Plan 02 audit filed Verified Complete; continue harness discovery (Plan 03); keep Astra evaluation blocked until arm gates pass (Plan 05); behavior-rule work remains approval-gated (Plan 04); skills adoption is KIV/deferred by user.
- [ ] Execute the [Astra Instruction Evaluation Plan](../research/v1.82-fixes/2026-09-10-astra-instruction-evaluation-plan.md) only after required Plan 05 gates pass (protocol filed on `9714c15`; arm selection still pending). Route execution through [Plan 05](v1.82-fixes/05-run-astra-instruction-evaluation.md). Baseline pinned to `64acb75`. No experiment or arm selection is authorized now.
- [ ] Review `2026-07-06-workflow-system-v2-redesign-proposal.md` (full-autonomy v2 redesign: frontmatter+catalog, core partials, `wf` CLI, harness compiler, CI enforcement; drafted 2026-07-06). Run `01-plan-review.md` with a different model, then finalise.
- [ ] Execute `2026-07-03-multi-model-plan-review-pass-system-implementation-plan.md` (multi-model plan-review fan-out + reconciler; finalised 2026-07-03 from the 2026-06-03 research proposal + its review addendum). Start with Phase 1 (schema/conventions spec).
- [ ] Migrate legacy meta content from `00-Meta-Workflow/` into `00-project/` (optional follow-up)
- [ ] Battle-test the deep-review workflow set (`2026-07-03-deep-review-00-overview.md`, `-01-review-pass.md`, `-02-verification-pass.md`) on a consumer repo, then promote it to a numbered workflow (e.g. `05-review/05-deep-review.md`) and index it in `05-review/README.md`
- [ ] Measure `scripts/sync-workflow-scripts.sh --status` across at least 5 configured projects before considering parallel fetch optimization; if implemented later, keep fetch parallelism separate from status rendering and preserve `scripts/validation/check-sync-workflow-scripts.sh` behavior.
- [✅] [Plan-artifact completion filing](../plans-completed/implementation/2026-10-06-plan-artifact-completion-filing-proposal-261006-1504-gpt6sol.md) (T3) — implemented, archived, and **verified complete** 2026-10-06: artifact inventory + gate-owned terminal filing lifecycle adopted; scoped archive-aware link checking (31 CLI cases + legacy built-in selftest), lifecycle policy guards (29 negative mutations + baseline), and filing rehearsal S1–S5 + S2b green in the final merged CI-equivalent suite. Final gate VERIFIED: ✅ COMPLETED, Implementation VERIFIED + Package VERIFIED, all 7 tasks + 6 Success Criteria ticked, post-edit combined lint + archived scoped/full active link checks + `git diff --check` pass; committed (`c4b4d15`) and pushed to `v1.82`).
