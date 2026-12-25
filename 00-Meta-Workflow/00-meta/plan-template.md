# Implementation Plan Contract

Shared contract for creating, reviewing, finalising, and executing tiered plans (`wf plan init --tier T1|T2|T3 <path>`). Workflows link here instead of copying sections.

## Tier Rule & Status Set

- **T1 (fix / localized):** requires `## Goal`, `## Change Surface`, `## Tasks`.
- **T2 (feature / boundary) & T3 (system / cross-cutting):** also require `## Decision`, `## Design & Interfaces`, `## Failure Modes & Recovery`, `## Test Strategy`, `## Rollout & Rollback` (T3 reviews Design before planning).
- **Legacy plans:** historical tier-less records remain readable without `--require-tier`. On entry to review, execution or terminal filing, convert additively: preserve every exit criterion, declare `**Tier:**` by actual scope and add missing sections, checkbox tasks with `Files:` and `Verify:`, lifecycle inventory and filing pair. Use T1 only for localized work, never to bypass T2/T3 requirements. Run `wf plan lint --require-tier <plan>` before proceeding.
- **`**Status:**` (via `wf plan set-status`):** `DRAFT`, `APPROVED`, `IN_PROGRESS` (`IN PROGRESS` accepted on existing plans), `COMPLETED` (written `✅ COMPLETED` only by `03-mark-completed.md` / `wf archive`), `SUPERSEDED`, `RETIRED`. Blocked/owner-waiting are `Open:` task dispositions, not plan statuses.

## Plan Skeleton

```markdown
# Implementation Plan: <name>
**Created:** YYYY-MM-DD HH:MM
**Status:** DRAFT
**Tier:** <T1 | T2 | T3>

## Goal
<observable outcome and success criteria>

## Change Surface
| Behavior | Sites (file:line) | Class | Found with |
|---|---|---|---|
| <behavior> | <path:line> | implements / restates / guards / historical | `<search>` |

## Decision <!-- T2/T3 required -->
- **Option A:** <approach>  - **Option B:** <alternative>
- **Chosen:** <option and rationale>. **Reversibility:** cheap / expensive / one-way.

## Design & Interfaces <!-- T2/T3 required -->
<boundaries, public interfaces, invariants>

## Failure Modes & Recovery <!-- T2/T3 required -->
| Failure | Detection | User sees | Recovery |
|---|---|---|---|

## Test Strategy <!-- T2/T3 required -->
<verify commands, automated tests, smoke checks>

## Rollout & Rollback <!-- T2/T3 required -->
<checkpoints and rollback path>

## Artifact lifecycle
| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `docs/guide.md` | this repository | live product doc | retain in place | link check |

## Tasks
1. [ ] <task> (P1, Effort: S)
   - Files: <paths>
   - Verify: `<command>` → <expected> (cost/prereqs: none)
2. [ ] Terminal gate: file the completed plan package (P2, Effort: S)
   - Open: pending — gate-owned terminal filing
   - Files: this plan; `## Artifact lifecycle` rows
   - Verify: `wf archive <plan>` verified (cost/prereqs: verified implementation, owner policy)

## Deferred & Debt
- <item> — where — trigger — severity

## Success Criteria
- [ ] <observable criterion>
- [ ] Completed plan package filed and verified — Open: pending — gate-owned filing criterion paired with the terminal filing task
```

## Artifact Lifecycle and Terminal Filing

- **Tasks & Decisions:** Top-level tasks use `1. [ ]` or `- [ ]` (0–3 spaces; 4+ spaces or different marker for nested children; no tabs), carry P0–P3 priority, indented `Files:` and `Verify:` (with cost/prereqs), and phase ordering by dependency then risk. Decisions list ≥2 `Option` lines plus `Chosen` and reversibility. Criteria under `## Success Criteria` need no `Files:`/`Verify:` but are status-tracked.
- **Artifact inventory & terminal filing (eligibility exception):** Every plan carries an `## Artifact lifecycle` table (`Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification`). Retain live product docs, logs, and other repositories' records in place. The final top-level task is one designated gate-owned filing task, paired with its filing Success Criterion; only `03-mark-completed.md` / `wf archive` ticks either box after filing verifies. Entry into Full completion requires all **committed in-scope** tasks/criteria verified except that filing pair, which is excluded from implementation-entry eligibility (external or non-goal debt stays open and routed without blocking; no `closed with deferred` mode). T1 proportionality: never raise a tier for filing or pull in T2/T3 sections.

## Marking Contract

- **Checkboxes & two states:** Every task, sub-task, and criterion is a checkbox (`[✅]` verified complete; `[ ]` open; `[x]`/`[X]`/`[✓]` fail in tiered plans unless demoted by `--fix`). Prose/todo plans convert additively to `## Tasks` + `**Tier:**` before execution/archiving. Tick `[✅]` immediately upon verification (orchestrator writes the plan file when delegated); parent is `[✅]` only when all sub-tasks are. Once past `DRAFT`, every `[ ]` needs an `Open:` reason (`pending`, `blocked`, `deferred`, `retired` — last `Open:` on the line, or directly under the box/section heading). Retired/deferred work stays `[ ]`.
- **Commands (`wf plan` / `check-plan.sh`):** Run `wf plan lint --require-tier <plan>` at creation, review, finalisation, and execution intake; run `wf plan lint --state <plan>` (or `check-plan.sh --state`) at every phase report, confirmation, and gate. Confirmation re-runs Change Surface searches.
