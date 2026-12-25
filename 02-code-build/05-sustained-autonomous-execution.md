# Workflow: Sustained Autonomous Execution

## Purpose
Orchestrate multi-turn execution from an agreed spec or plan around [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) and its terminal gate. Use a smaller workflow for localized tasks. Cannot bypass permissions, paid-call gates, UI restrictions, or real-world acceptance.

## 1. Establish Operating Boundary & Baseline
1. Apply [execution intake](./01-execution.md#preparation) before commands: establish repository trust, read `AGENTS.md`, `PROJECT.md` and sourced `ACTIVE` lessons in `<metadata-root>/learnings/index.md` if present. Check repo/branch/dirty state and verify commands; preserve concurrent work.
2. Confirm user, primary journey, non-goals, invariants, and owner-gated actions (deploys, paid APIs, external writes, UI rules, budget/checkpoints).
3. Inventory existing code/tests (`observed` vs hypothesis), spike high-risk unknowns when authorized, and create or lint the plan via `wf plan init` / `wf plan lint --require-tier` ([`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md)).

## 2. Authorize & Execute in Evidence-Driven Slices
- Use a persistent runtime goal only if explicitly requested by the user; otherwise execute authorized work in the current turn with a durable handoff (never promise auto-continuation or substitute a cron job).
- Stop at verification, blocker, pause or the authorized budget, whichever comes first. Without explicit limits, hand off after one turn or two consecutive failed attempts, whichever comes first; never reset counters by delegating.
  1. Re-read current plan, git state, and evidence; pick the highest-value unblocked step on the main journey.
  2. Follow the [execution loop](./01-execution.md#implementation-loop-per-phase): regression first for bugs, cohesive edit, re-run Change Surface searches and classify hits, focused checks and full Verification Bar at phase boundaries. Skipped or blocked checks never pass.
  3. Update verified non-filing ticks and `Open:` reasons; log owning-repo changes via `wf log`, bugs or non-trivial investigations via `wf trouble`. Validate applicable lessons via `check-learnings.sh` and run `wf plan lint --state <plan>` (or `check-plan.sh --state`) every phase.
  4. Review diff/secrets, checkpoint only when authorized, and check alignment against the main user journey at milestones (progress report ≠ scope pause).

## 3. Confirm & Hand Off
Use the confirmation and terminal handoff in [`03-execute-and-confirm.md`](./03-execute-and-confirm.md) without restarting execution. Require `wf plan lint --require-tier --state`; only `03-mark-completed.md` may file when Verified Complete; otherwise Reconcile only. Report actual path, both statuses, evidence, blockers and next step. Distinguish unit, simulated, live-provider, hardware, and human acceptance.
