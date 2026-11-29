# Workflow: Sustained Autonomous Execution

## Purpose
Orchestrate multi-turn execution from an agreed spec or plan around [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) and its terminal gate. Use a smaller workflow for localized tasks. Cannot bypass permissions, paid-call gates, UI restrictions, or real-world acceptance.

## 1. Establish Operating Boundary & Baseline
1. Read `AGENTS.md`, `PROJECT.md`, active learnings (`project/learnings/index.md`), repo/branch/dirty state, and verify commands; preserve concurrent work.
2. Confirm user, primary journey, non-goals, invariants, and owner-gated actions (deploys, paid APIs, external writes, UI rules, budget/checkpoints).
3. Inventory existing code/tests (`observed` vs hypothesis), spike high-risk unknowns when authorized, and create or lint the plan via `wf plan init` / `wf plan lint --require-tier` ([`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md)).

## 2. Authorize & Execute in Evidence-Driven Slices
- Use a persistent runtime goal only if explicitly requested by the user; otherwise execute authorized work in the current turn with a durable handoff (never promise auto-continuation or substitute a cron job).
- Loop until verified, genuinely blocked, or paused:
  1. Re-read current plan, git state, and evidence; pick the highest-value unblocked step on the main journey.
  2. Inspect existing code, make a cohesive edit, run focused checks (plus regression tests for bugs), and run broader verification at integration boundaries.
  3. Update plan ticks (`wf plan set-status` / `[✅]` / `Open:` reasons), `wf log` / `wf trouble` (investigation only), and `wf learn add` as work verifies; keep verbose logs in evidence files.
  4. Review diff/secrets, checkpoint only when authorized, and check alignment against the main user journey at milestones (progress report ≠ scope pause).

## 3. Confirm & Hand Off
Run [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) (including `wf plan lint --require-tier --state` and `03-mark-completed.md` / `wf archive` when Verified Complete, or Reconcile only when incomplete). Distinguish unit, simulated, live-provider, hardware, and human acceptance in the handoff.
