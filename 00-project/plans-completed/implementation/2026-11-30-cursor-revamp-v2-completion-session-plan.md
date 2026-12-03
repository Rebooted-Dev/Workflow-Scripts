# Complete Workflow-Scripts Revamp v2 (Cursor session plan)

**Created:** 2026-11-30 (Singapore)
**Status:** ✅ COMPLETED
**Kind:** Cursor session execution plan (`~/.cursor/plans/revamp_v2_completion_7ac1f25d.plan.md`)
**Package filing:** VERIFIED — 2026-11-30 filed into `00-project/plans-completed/implementation/`

**Authoritative Workflow-Scripts plan:** [2026-11-29-workflow-scripts-revamp-v2-plan.md](./2026-11-29-workflow-scripts-revamp-v2-plan.md)
**Host hub:** `RadioMan-Podcaster/project/plans-completed/implementation/orchestration-revamp/`

**Overview:** Finish the Workflow-Scripts revamp v2 plan by recording owner defaults (D-0–D-6), closing S1.4/S1.5, then implementing S2–S5 on the existing v1.83 worktree through contract unification, plan/archive verbs, promotion, and terminal filing.

## Session todos (all completed)

| ID | Content | Status |
|---|---|---|
| s0-decisions | S0.3: Record D-0–D-6 defaults; SUPERSEDE two source plans | completed |
| s1-nhw | S1.4: Fix No-Hands-Writer H11 learnings row via wf | completed |
| s1-digest | S1.5: Digest review — promote batch or record keep-zero | completed |
| s2-contracts | S2.1: Unify C-1–C-14 in 00-meta and dependent SOPs | completed |
| s2-plan-verbs | S2.2: Implement wf plan init/lint/set-status/tasks/split + thin check-plan | completed |
| s2-v182-fixes | S2.3: Settle v1.82-fixes Plans 03/04; leave 05/06 | completed |
| s3-archive-validate | S3.1: wf archive + wf validate with policy fixture parity | completed |
| s3-condense-ci | S3.2–S3.3: Condense prose; swap CI; delete four policy scripts | completed |
| s3-residue-health | S3.4–S3.5: Residue eviction + health-check/wf sync portability | completed |
| s4-promote-seam | S4.1–S4.3: Promote consumers; update AGENTS.md; hand scheduler seam | completed |
| s5-file | S5.1: Terminal gate — wf archive plan package and verify | completed |

---

## Locked owner inputs (this session)

- **D-0–D-6:** accept the plan’s recommended defaults (supervisor pilot + v1.83 policy; troubleshooting = “investigation was needed”; free-text `Source` + digest now / prune later; status set as listed; T1 filing pair via `wf plan init`; residue = archive branch + redirect stubs).
- **S1 gates:** include No-Hands-Writer S1.4 repair **and** RadioMan S1.5 digest review (promote a small batch or explicitly keep zero ACTIVE).
- **D-7:** initial push already done; treat further `origin` pushes as owner-gated per slice.

Authoritative task list: [2026-11-29-workflow-scripts-revamp-v2-plan.md](./2026-11-29-workflow-scripts-revamp-v2-plan.md). Session work used the `v1.83` worktree / shared checkout; consumers were promoted to `v1.83` in S4.1.

```mermaid
flowchart TD
  s0[S0.3 record D-0..D-6]
  s14[S1.4 NHW row]
  s15[S1.5 digest review]
  s21[S2.1 unify C-1..C-14]
  s22[S2.2 wf plan verbs]
  s23[S2.3 v1.82-fixes fold]
  s31[S3.1 archive plus validate]
  s32[S3.2 condense prose]
  s33[S3.3 CI swap]
  s34[S3.4 residue]
  s35[S3.5 health sync]
  s41[S4.1 promote consumers]
  s42[S4.2 host AGENTS]
  s43[S4.3 scheduler seam]
  s51[S5.1 file package]
  s0 --> s21
  s14 --> s21
  s15 --> s21
  s21 --> s22 --> s23
  s22 --> s31 --> s32 --> s33
  s33 --> s34
  s33 --> s35
  s35 --> s41 --> s42 --> s43 --> s51
```

## Phase 0 — Unblock (RadioMan + NHW host work)

### S0.3 — Record decisions
- In the v2 plan’s Owner decisions table, write the accepted answer for each of D-0–D-6 (and note D-7 initial push done).
- Set `**Status:** SUPERSEDED` on the critique and v1.83 upgrade source plans (now in the host orchestration-revamp hub).
- Tick S0.3 with evidence.

### S1.4 — No-Hands-Writer row
- From NHW root, diagnose why H11 rejects row 1 for `facts/2026-11-29-facts-haru-quiet-nonzero-frames.md` (file exists; likely path/root/`wf` resolution).
- Repair via `wf` (prefer `wf learn adopt` / index fix; no hand-edited index if `wf` can do it).
- Verify: `check-learnings.sh` / health H11 clear for that row; do **not** expand into NHW’s broader `testing`-category backlog.

### S1.5 — Digest cycle
- Re-run `wf learn digest --top 12` on RadioMan; present candidates.
- Owner either approves a small `wf learn approve` batch **or** records “keep zero ACTIVE this cycle” in the plan/baseline.
- Update host baseline with the decision and any approve command used.

**Exit:** S0.3, S1.4, S1.5 ticked; S2 unblocked.

## Phase 1 — S2 Contract unification and plan verbs (worktree)

### S2.1 — One rule per contradiction (Design 5)
Edit contracts/SOPs under the worktree (`00-Meta-Workflow/00-meta/*`, dependent `01-*`–`04-*`, `AGENTS.md`, `orchestrator-review.sh:220`, etc.) using D-0/D-1/D-4/D-5.
- **Wording-lock order:** do not reword locked sentences in `01-*`–`04-*` until either those strings stay intact or S3.3’s `wf validate` parity is ready. Prefer keeping locked tokens intact through S2.1; put structural/contract fixes in `00-meta` and non-locked sites first.
- AC-4 search: one agent-cap statement, no model names, one troubleshooting trigger, one ACTIVE rule, one changelog location, one naming rule per artifact; every C-14 ref resolves.

### S2.2 — `wf plan {init,lint,set-status,tasks,split}`
Implement in `scripts/wf` + `scripts/wflib/` + `scripts/wf_tests/` per Design 3:
- Case-insensitive criteria; `--fix` never writes `[✅]`; DRAFT-aware `--state`; last `Open:` is the reason; remove `minimal` vocabulary rule; boxes outside Tasks/criteria → warning.
- `set-status` enforces reasons from `APPROVED` on; normalize `IN PROGRESS` / `IN_PROGRESS`.
- `split` updates `TODO.md` + Artifact lifecycle on parent and child.
- Thin-wrap `check-plan.sh` as caller of the same rules.
- Verify AC-3 remainder + AC-8 (`wf plan tasks --format json` vs `--state` on active host plans).

### S2.3 — Fold v1.82-fixes 03/04
Settle Plans 03/04 per their gates (04 needs its own approval); leave 05 blocked, 06 KIV; roadmap statuses updated; 05/06 byte-identical to pre-edit baseline if untouched.

**Exit:** AC-3, AC-4, AC-8; commit range on `v1.83` worktree; RadioMan still pinned to worktree pilot.

## Phase 2 — S3 Archive, condense, CI, residue

### S3.1 — `wf archive` + `wf validate`
- Implement Design 4 journaled archive (flat + hub bundle); fault-injection tests for AC-5.
- Port every negative fixture from the four `check-*-policy.sh` selftests into `wf validate` fixtures; keep a parity map.

### S3.2 — Condense prose
Only after verbs replace removed text: shrink setup/planning/debug/docs SOPs and autonomous-execution / User-Manual paths; `03-mark-completed.md` → `wf archive` + ≤40-line manual fallback; strip personal paths. Measure AC-6 vs baseline **685** lines (target ≤ half).

### S3.3 — CI swap (needs push authorization)
Same commit: `validation.yml` + `pre-commit` → `wf validate` + selftests; delete the four policy scripts. Verify AC-1 on GitHub Actions after owner-authorized push.

### S3.4 — Residue (D-6)
Per-file classify `07-deployment` / `08-API-Integration` / SEO dashboard / `11-Skills`; inbound-link census across four consumers; archive branch + redirect stubs for one release; `MOVED.md`.

### S3.5 — Health + `wf sync`
Portable `stat`; harness awareness (`GEMINI.md`, `.agents/skills/`); wrapper `.` vs inner-repo `H03`; symlink-safe `wf sync`.

**Exit:** AC-1, AC-5, AC-6; wording locks retired only with fixture parity.

## Phase 3 — S4 Promotion and seam

### S4.1 — Promote all consumers
Pre-switch: health-check four consumers from worktree; `git merge v1.82` into worktree (resolve `VERSION` + stage README conflicts favoring `v1.83`); re-check. Owner-authorized: switch master to `v1.83`. Post-switch re-check; rehearse `git switch v1.82`. Record before/after in baseline. Targets: RadioMan + NHW 0 FAIL (H11 genuine only); Info-Visualizer + prompt-formatter no new FAIL/WARN. Onboarding those two stays out of scope.

### S4.2 — Host `AGENTS.md`
Route index writes through `wf`; name `wf plan lint`; drop `@PROJECT.md` reliance (C-12 explicit read stays). Keep `report-plan-goal-status.py`; retire/wrap `file-multi-format-shows-plan.py` only if the 2026-11-16 multi-format plan is already filed (it is — wrap or retire `copy2`).

### S4.3 — Scheduler seam
Hand Design 7 (status set, `wf plan tasks`, `set-status`, `archive`, `Open:` dispositions) to the autonomous orchestration plan; run that plan’s authorized pilot slice through `wf` only (no hand-edited indexes).

**Exit:** AC-7, AC-8; `PROJECT.md` names `v1.83` on the shared checkout.

## Phase 4 — S5 Close-out

- Run terminal gate: `wf archive` on this plan’s hub bundle to `project/plans-completed/implementation/orchestration-revamp/`; update TODO + completed/changelog indexes in both repos as required.
- Verify: `Package filing: VERIFIED`, `wf plan lint --require-tier --state`, scoped link check at final path.

## Working rules (do not violate)

- Repo boundaries: WS commits + `Workflow-Scripts/00-project/` logs; RadioMan/NHW host records in their own `project/`.
- No UI product code changes.
- Consumers stay on `v1.82` until S4.1; do not `git switch` the master without the promotion protocol.
- After code changes: changelog (and troubleshooting only for bugs/non-trivial debug); follow ACTIVE learnings (after S1.5, any newly ACTIVE ones).
- Before each slice report: tick checkboxes with evidence; run `bash Workflow-Scripts/scripts/validation/check-plan.sh --state` on the v2 plan.
- Kill criteria unchanged: if S2/S3 stalls past three working sessions without shippable verbs, fall back to Option A for that slice and record why.

## Filing note

Filed 2026-11-30 from Cursor plan `revamp_v2_completion_7ac1f25d.plan.md`. This is a session execution record, not a Tiered Workflow-Scripts plan template; lint is not required. The canonical completed revamp plan is [2026-11-29-workflow-scripts-revamp-v2-plan.md](./2026-11-29-workflow-scripts-revamp-v2-plan.md).
