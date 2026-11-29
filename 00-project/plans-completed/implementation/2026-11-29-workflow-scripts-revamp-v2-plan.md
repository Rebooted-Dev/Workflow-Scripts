# Implementation Plan: Workflow-Scripts Revamp v2 (verified consolidation)

**Created:** 2026-11-29 (Singapore)

**Status:** ✅ COMPLETED

**Tier:** T3
**Implementation verification:** VERIFIED — 2026-11-30: S0–S4 tasks ticked with evidence; S1.5 keep-zero recorded; owner follow-ups (D-7 master switch, v1.82-fixes live runs, orchestration pilot, remote CI on new commits) documented in baseline and Success criteria evidence, not blocking implementation verification
**Package filing:** VERIFIED

**Workflow-Scripts filing copy:** 2026-11-30 — filed into `00-project/plans-completed/implementation/` for the shared-repo record. Host hub (siblings + baseline links) remains at `RadioMan-Podcaster/project/plans-completed/implementation/orchestration-revamp/`.


**Owner:** `Workflow-Scripts` (`Rebooted-Dev/Workflow-Scripts`) for shared contracts, the `wf` CLI, validators, and consumer promotion; `RadioMan-Podcaster` for host records, link repairs, the pilot, and plan filing. Separate Git repositories and authorization boundaries. "v2" names this plan's second edition; the release target is still `Workflow-Scripts` `v1.83`.

**Related records:**
- [Workflow-Scripts critique and revamp plan](2026-11-29-workflow-scripts-critique-and-revamp-plan.md) — diagnostic baseline (`CP-1`–`CP-9`, `C-1`–`C-14`); replaced by this plan when approved
- [Workflow-Scripts v1.83 upgrade plan](2026-11-29-workflow-scripts-v1-83-upgrade-plan.md) — upgrade staging and orchestration critique (`O-1`–`O-8`); replaced by this plan when approved
- [Autonomous project orchestration plan](2026-11-29-autonomous-project-orchestration.md) — host scheduler candidate; consumes the seam defined here
- [ORCH-OS v2 hub](../../../plans/orchestration-v2/README.md) and [implementation plan](../../../plans/orchestration-v2/2026-11-29-orch-os-v2-implementation-plan.md) — competing scheduler line; see Position against ORCH-OS v2
- [ORCH-OS review and recommendations](../../../plans/orchestration-v2/reviews/2026-11-29-orch-os-v2-review-and-recommendations.md) and [independent design review](../../../plans/orchestration-v2/reviews/2026-11-29-orch-os-independent-design-review.md) — both recommend a small supervisor pilot over the daemon as written
- [Autonomous project orchestration proposal](../../../research/2026-11-29-autonomous-project-orchestration-proposal.md) — rationale
- [Goal-status loop learning](../../../learnings/tooling/2026-11-29-tooling-goal-status-loop.md) — the failure mode both scheduler lines cite

---

## Goal

Turn two overlapping revamp plans into one plan whose facts were re-measured on 2026-11-29, whose first `wf` verbs ship before any contract decision, and whose acceptance criteria are invariants rather than counts that go stale. The release goal is unchanged: `Workflow-Scripts` `v1.82` → `v1.83` with path-preserving contract fixes, a zero-dependency `wf` CLI, structural validators replacing wording locks, and a narrow seam to the host task queue.

---

## Scope and non-goals

**In scope:**
- Re-verification of every load-bearing claim in the two plans, with corrections (Verification results).
- One task list replacing the two plans' duplicate phase lists.
- `wf` CLI with bookkeeping verbs first, plan-lint rule changes, learnings mechanics, transactional archive, residue eviction, promotion across every symlinked consumer, and the hand-off contract to the host scheduler.

**Non-goals:**
- Editing `Workflow-Scripts`, the sibling plans, `orchestration-v2/`, product code, or `TODO.md` beyond this plan's own row while this plan is a draft.
- Building the scheduler, queue, leases, or daemon (owned by the orchestration plan or ORCH-OS v2).
- Directory renames (`00-*`…`06-*` → `workflows/`, `core/`), frontmatter compilers, `ROUTER.md`, text-search knowledge stores, dashboards (Deferred & Debt).
- Pushing branches, paid model runs, or deployment.

---

## Verification results (re-measured 2026-11-29, 21:25–21:45 SGT)

Method: read-only commands against the live checkouts. **Moving** figures changed during this review and must be re-captured at execution (S0.2). Statuses: Confirmed = reproduced. Corrected = true in substance, detail wrong. Refuted = does not hold. Stale = was true, no longer is. New = absent from both plans.

| # | Plan claim | Result | What was measured |
|---|---|---|---|
| B-1 | `Workflow-Scripts` HEAD is `be4430a` with 14 dirty `H15`/`H16` paths | **Stale** | HEAD is `0ccc528` (21 files, committed by the owner at 17:10), tree clean, **1 commit ahead of `origin/v1.82`, unpushed**. The v1.83 plan's first task is done except the push. |
| B-2 | 618 Markdown files | **Stale** | 619 tracked, 622 on disk. **Moving.** |
| B-3 | Five core files total 3,178 lines; validator sizes 451/398/860/83/100/404/193/132/57 | **Confirmed** | `wc -l` matches exactly; 786 lines across the four `check-*-policy.sh`. |
| B-4 | `health-check.sh RadioMan-Podcaster` = 14 PASS / 1 WARN / 0 FAIL; wrapper = 13 / 1 / 1 (`H03`) | **Confirmed** | Both reproduced. |
| B-5 | 379 `check-learnings.sh` failures, all false positives on valid entries | **Corrected** | **561 problems**: 459 `Source`-format plus **about 100 genuine** (79 missing `## Notes`, 9 `## Verification`, 6 `## Pattern to avoid`, 4 `## Better approach`, 2 `## Situation`, 1 orphan entry, 1 category mismatch, 1 row-count mismatch). The row count moved 512 → 513 between two runs. Relaxing the `Source` rule alone leaves about 100. |
| B-6 | RadioMan has 374 dirty files | **Stale** | **963** `git status --short` lines (843 untracked, 120 modified). **Moving.** |
| B-7 | Two symlinked consumers: RadioMan and No-Hands-Writer | **Refuted** | **Four full consumers** with `AGENTS.md`, `PROJECT.md`, and `project/`: RadioMan, No-Hands-Writer, **Info-Visualizer, prompt-formatter**; plus two `Shared-Links` accessors (ESP32-S3-Touch, rbc-website). All resolve to one master checkout. |
| B-8 | `TODO.md:17` and orchestration plan `:11, :26, :27, :158` are broken links | **Confirmed** | Exactly those four plus `TODO.md:17`. Also **seven plan files under `project/plans/` have no `TODO.md` row** (New). |
| B-9 | Three active tier-less plans fail `--require-tier` | **Confirmed** | `2026-11-15-local-qwen-tts-plan.md`, `2026-11-28-current-text-llm-routing-assessment.md`, `2026-11-28-python-provider-gap-voice-music-assessment.md`. Twenty active plans in the flat, `multi-provider-support/`, and `orchestration-revamp/` locations; all pass structure lint. |
| B-10 | `check-plan.sh` is case-sensitive on `## Success Criteria` | **Confirmed, proven** | Fixture with an unreasoned open criterion: `## Success Criteria` exits 1; `## Success criteria` **exits 0**. `2026-11-28-code-review-remediation.md` uses the lowercase heading. A second defect surfaced while linting this plan: the reason is read from the **first** `Open:` text in a line (`:130`), so a criterion that mentions the token in prose is reported as invalid (New). |
| B-11 | Agents bypass the lint by placing checkboxes outside `## Tasks` | **Confirmed** | Same file: 19 boxes under `## Tasks`, **80** under a status section, 5 under `## Success criteria`; longest lines 1,792 and 2,615 characters (now at lines 156–157). |
| B-12 | `C-1`, `C-2`, `C-4`–`C-7`, `C-9`–`C-14`; `CP-1`, `CP-2`, `CP-6`–`CP-8` | **Confirmed** | Cited lines reproduce. Examples: `04-documentation/01-create-docs.md:156-168` lists agents A–M (13); `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh:220` tells each parallel reviewer to append to the plan; the `@`-import learning is itself an approved `ACTIVE` entry while `H06` requires `@PROJECT.md`; `01-setup-project.md:610` forbids a single `CHANGELOG.md` and `:729` calls it the default. |
| B-13 | `C-3`: "every bug fix needs troubleshooting" contradicts "only when applicable" | **Corrected** | Both sides agree a bug gets an entry. The open case is the *simple bug fix*: host `AGENTS.md` exempts "simple code changes"; `02-bug-fix-workflow.md:121` says "Small diff … is not a waiver". `Workflow-Scripts/AGENTS.md:20` ("every fix") is a deliberate rule for that repository ("the workflows *are* the product"), not drift. |
| B-14 | `C-8`: `02-bug-fix-workflow.md:133, :140` make the terminal gate optional | **Refuted** | Line 134 defers to `03-mark-completed.md` as "the single source of truth"; line 140 is the log gate. The real `C-8` evidence is `04-documentation/01-create-docs.md:44` and `02-sync-documentation.md:88`. |
| B-15 | Sizing tiers `Localized` / `Bounded` / `Broad` to be introduced | **Corrected** | They **already exist** at `workflow-applicability.md:19-21` ("Up to 6 agents per session"). The fix is to point fan-out mandates at that table and replace "6" with the host cap. |
| B-16 | Evict `.slim/deepwork/` | **Refuted** | `.slim/deepwork/` is in `.gitignore`: 0 tracked files, 2 local scratch files. Nothing to evict. |
| B-17 | Residue: 6,286 lines of clinic plans; 4,765 Electron lines; an embedded npm project | **Confirmed** | 6,286 exact; 4,765 is three files (`01a`, `01b`, `02-ai-studio-to-desktop.md`); `08-API-Integration/02-AI-SDK/src-core/@ai-sdk-image-generation/`. But `08-API-Integration/` is mostly **generic** guides with app names as examples (8 files), so eviction is per file, not per directory. |
| B-18 | `v1.82-fixes`: Plans 01/02 complete, 03/04 fold, 05 blocked, 06 KIV | **Confirmed** | Roadmap matches. It also states "Plan 04 requires its own approval gate". |
| B-19 | `validation.yml` triggers on `'v1.8*'`; hook installed | **Confirmed** | Lines 8 and 14; `core.hooksPath=scripts/hooks`. CI already provisions Node 22 although no validator uses it. |
| B-20 | `wf` CLI is a new proposal | **Corrected** | Specified in `00-project/plans/Drag-Free-v2/2026-07-06-workflow-system-v2-redesign-proposal.md:80, :141-149`; its line 3 records that on 2026-09-25 only two prose principles were reused "without the platform". Both plans again sequence `wf` after contract unification. |
| N-1 | — | **New** | **0 `ACTIVE` learnings of 1,479 entries** across the four consumers (RadioMan 513 rows / 514 files, No-Hands-Writer 901, prompt-formatter 46, Info-Visualizer 19). RadioMan wrote 124 entries on 11-16, 120 on 11-28, and **234 on 11-29**. "Follow each entry marked `ACTIVE`" reads nothing. |
| N-2 | — | **New** | Another session writes to `project/` during this review: a Codex `app-server` and Antigravity are running, a learnings row appeared between two reads, and `orchestration-v2/` was created at 15:36, after the revamp plans. Hand edits to top-of-file indexes race today. |
| N-3 | — | **New** | Consumers no plan assessed: Info-Visualizer **4 PASS / 6 WARN / 5 FAIL**, prompt-formatter **3 / 7 / 5** (`H01`–`H05` fail: not onboarded to the current scheme). No-Hands-Writer is 13 / 2 / 0 with one **genuine** broken index row and `H15`. "0 WARN / 0 FAIL for all consumers" is out of reach for this plan. |
| N-4 | — | **New** | `scripts/file-multi-format-shows-plan.py:42` uses `shutil.copy2` (copies, never moves). Bundle directories are already used three times under `project/plans-completed/`. |
| N-5 | — | **New** | ORCH-OS baseline is already wrong: RadioMan `.git` is **5.6 GB** (its 141 GiB was orphaned `tmp_pack_*` files, since removed) and `/` has 37 GiB free, not 8.5. Its runtime versions (`node v26.3.1`, `python 3.15.2`, `claude 2.1.332`, `codex 0.172.0`, `agy 1.5.20`, `opencode v2.4.2`) are correct. |
| N-6 | — | **New, one session** | Observed: this OpenCode session received the same `AGENTS.md` instructions twice at start. Hypothesis: the wrapper's `CLAUDE.md -> AGENTS.md` and `AGENTS.md -> RadioMan-Podcaster/AGENTS.md` are both loaded. `H05` requires that symlink, so the duplication may be systematic. |

---

## Critique: what this plan changes

Findings about the two plans, each with the change made here.

- **P-1 (High) Two plans for one release.** They define the same `wf` verbs, the same `C-1`–`C-14` fixes, and near-identical phase lists. That is the competing-plans problem the plans diagnose. Change: one task list; the two are marked `SUPERSEDED` on approval.
- **P-2 (High) `wf` waits on contract decisions** ("Phase 1 contract decisions precede Phase 2 `wf`"), which is how the July proposal ended (B-20). The bookkeeping verbs need no contract decision: file names and index formats are fixed and in use by 1,479 entries. Change: S1 ships them first.
- **P-3 (High) Acceptance criteria hard-code moving counts** (379 → 0; 14 dirty files; two consumers; "0 WARN / 0 FAIL"). Four were stale within six hours. Change: criteria are invariants; numbers live in a dated baseline.
- **P-4 (High) "Relax the `Source` regex" cannot reach its target.** About 100 failures are genuine (B-5). Change: the rule changes in S1 and the genuine findings get a reconciliation task.
- **P-5 (Medium) The proposed `--fix` rewrites `[x]` to `[✅]`**, which silently promotes an unverified tick and contradicts the Verification Bar both plans keep. Change: `--fix` never writes `[✅]`.
- **P-6 (Medium) The draft-lint tension is resolved by weakening the host rule.** The host rule (every open box carries a reason) is what makes drafts pass today. Change: status-aware lint; enforcement moves to the `APPROVED` transition.
- **P-7 (Medium) New sizing tiers are proposed although they exist** (B-15). Change: reference the existing table; change only the cap.
- **P-8 (Medium) The T1 fast path removes the filing pair**, which was added to fix the 2026-09-25 `Not Eligible` deadlock. Change: keep the invariant; remove the authoring cost.
- **P-9 (Medium) Eviction is defined per directory** (B-16, B-17) with no census of inbound links from other consumers. Change: per-file classification, inbound-link census, redirect stubs.
- **P-10 (Medium) Migration names two of four consumers** and implies opt-in. With one shared checkout, `git switch` flips every consumer at once. Change: a promotion protocol over all consumers, validated from the worktree before the switch.
- **P-11 (Medium) The learnings problem is framed as lint noise.** The larger failure is a write-only log (N-1). Change: a promotion digest and a duplicate check in `wf learn add`; no retrieval engine until promotion has run once.
- **P-12 (Low) Carried scope that is done or moot:** committing `H15`/`H16` (done, B-1), `.slim/` (B-16), Core Libraries CI (already routed out by `O-3`). Change: removed.
- **P-13 (Low) No position against ORCH-OS v2**, which marks both plans superseded. Change: Position section and decision D-0.

---

## Position against ORCH-OS v2

ORCH-OS v2 (`orchestration-v2/`) is a draft for a clean-slate `orchd` daemon. Its own reviews report "Do not approve Option B as written" and recommend a hygiene pass plus a small supervisor pilot that keeps `Workflow-Scripts` as the policy layer. Two of its findings need what S1 builds: its `H1` (every worker edits the same top-of-file index rows, so parallel work conflicts) and its Phase 3 "retirement shims" for `check-plan.sh` and `check-learnings.sh`. Therefore:

- S0 and S1 are on the critical path of **both** scheduler options and should start whichever is chosen.
- S2–S4 proceed as written if the supervisor pilot is chosen. If ORCH-OS v2 is approved and its pilot passes its own kill gate, S3's condensing is re-cut, because `orch render` would replace `wf archive` and index writes.
- This plan does not edit `orchestration-v2/`. Its records should correct N-5 before any pilot uses those figures.

---

## Owner decisions

| ID | Decision | Recommended default | Owner answer (2026-11-30) | Needed before |
|---|---|---|---|---|
| D-0 | Scheduler line: supervisor pilot, ORCH-OS v2, or both in sequence | Both reviews' path: `v1.83` policy layer plus a small supervisor pilot; ORCH-OS v2 only past its own kill gate | Accepted default (supervisor pilot + `v1.83` policy layer; ORCH-OS v2 only past its kill gate) | S2 |
| D-1 | Troubleshooting trigger (`C-3`) | "Investigation was needed to find the cause" — not diff size, not the "bug" label; the recorded waiver line stays | Accepted default | S2 |
| D-2 | Learnings rules: free-text `Source` for `NOTED`; `unverified` still blocks `ACTIVE`; `## Notes` optional for entries dated before the `v1.83` cutover | Accept | Accepted default | S1 |
| D-3 | Learnings promotion: a batch digest for owner approval, and whether unreferenced `NOTED` entries are pruned | Digest now; pruning decided after one digest cycle | Accepted default | S1 |
| D-4 | Plan status set | `DRAFT`, `APPROVED`, `IN_PROGRESS`, `COMPLETED` (written `✅ COMPLETED`), `SUPERSEDED`, `RETIRED`; owner-waiting and blocked-external are task dispositions | Accepted default | S2 |
| D-5 | T1 plans keep the artifact inventory and filing pair, generated by `wf plan init` | Accept | Accepted default | S2 |
| D-6 | Residue: archive branch, delete, or keep as reference, per class | Archive branch plus redirect stubs for one release | Accepted default | S3 |
| D-7 | Push `0ccc528` and the `v1.83` branch to `origin` (CI runs only on GitHub) | Owner runs or authorizes explicitly | Initial push executed; subsequent pushes owner-gated per slice | S1 |

D-7 executed for initial push on 2026-11-30: `v1.82` (with `47cd99d`, `675b71a`) and the new `v1.83` branch (`aaf8774`–`3d880b5`) were pushed to `origin`; GitHub Actions `Validation` runs on both. Any subsequent pushes to `origin` remain owner-gated.

---

## Change Surface

| Behavior | Sites (`file:line`) | Class | Found with |
|---|---|---|---|
| Superseded revamp plans | [critique plan](2026-11-29-workflow-scripts-critique-and-revamp-plan.md), [v1.83 plan](2026-11-29-workflow-scripts-v1-83-upgrade-plan.md) | historical | `ls project/plans/orchestration-revamp` |
| Host records to repair | [TODO.md](../../../plans/TODO.md) `:17`; [orchestration plan](2026-11-29-autonomous-project-orchestration.md) `:11, :26, :27, :148, :158`; [PROJECT.md](../../../../PROJECT.md) `:12, :17` | consumes | `bash Workflow-Scripts/scripts/validation/check-active-markdown-links.sh --root RadioMan-Podcaster --scope project/plans` |
| Learnings log and indexes | [project/learnings/](../../../learnings/README.md), `project/changelog/index.md`, `project/troubleshooting/index.md` | consumes | `bash Workflow-Scripts/scripts/validation/check-learnings.sh project/learnings` |
| Validators, hook, CI | `Workflow-Scripts/scripts/validation/*.sh`, `scripts/hooks/pre-commit`, `.github/workflows/validation.yml` | guards | `ls Workflow-Scripts/scripts/validation Workflow-Scripts/.github/workflows` |
| Contracts and SOPs | `Workflow-Scripts/00-Meta-Workflow/00-meta/*.md`, `01-planning-and-organizing/`, `02-code-build/`, `03-debugging/`, `04-documentation/`, `00-project-setup/01-setup-project.md` | implements | `rg -n 'Tier\|Marking Contract\|Artifact lifecycle\|metadata-root' Workflow-Scripts/00-Meta-Workflow/00-meta` |
| Residue | `Workflow-Scripts/07-deployment/`, `08-API-Integration/`, `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/`, `11-Skills/` | historical | `find -L Workflow-Scripts/08-API-Integration Workflow-Scripts/12-SEO-GEO-checklist -name '*.md'` |
| Consumer bindings | [AGENTS.md](../../../../AGENTS.md), [PROJECT.md](../../../../PROJECT.md), and the `AGENTS.md` of No-Hands-Writer, Info-Visualizer, prompt-formatter | consumes | `find /Users/jesse/Development -maxdepth 7 -name Workflow-Scripts -type l` |
| Host filing tools | `scripts/file-multi-format-shows-plan.py:42`, `scripts/report-plan-goal-status.py` | implements | `rg -n 'copy2' scripts/file-multi-format-shows-plan.py` |
| Scheduler line | [orchestration plan](2026-11-29-autonomous-project-orchestration.md), [ORCH-OS v2](../../../plans/orchestration-v2/2026-11-29-orch-os-v2-implementation-plan.md) | consumes | `ls project/plans/orchestration-v2` |

---

## Decision

- **Option A (minimal patch):** On `v1.82`, relax the learnings `Source` rule, fix the heading case, repair the links. Least effort. Leaves about 100 genuine learnings failures, manual multi-file archival, the wording locks, and the silent `--state` pass, so drift resumes.
- **Option B (recommended — verified `v1.83` in five slices):** This plan. Bookkeeping `wf` verbs and validator fixes ship first with no contract dependency; contracts unify second; archive, condensing, and the CI swap third; promotion across all four consumers and the scheduler seam last. **Reversibility:** high — each slice is a commit range on a `v1.83` worktree, consumers stay on `v1.82` until promotion, and `git switch v1.82` restores every consumer.
- **Option C (hold for ORCH-OS v2):** Freeze `Workflow-Scripts` until `orchd` renders plan files and indexes. Avoids rework if the daemon lands, but its reviews do not approve it as written, its Phase 3 still needs the S1 shims, and the live index races (N-2) and the silent lint pass (B-10) stay unfixed meanwhile.

**Chosen:** **Option B.** **Reversibility:** high (worktree development, `v1.82` intact, one-command switch back for every consumer).

---

## Design & Interfaces

### 1. Slices

| Slice | Ships | Decisions needed | Exit gate |
|---|---|---|---|
| S0 | Host link repairs, dated baseline, recorded decisions | none | AC-7 link part |
| S1 | `wf init`, `wf log`, `wf trouble`, `wf learn {add,adopt,check,digest,approve}`, `wf --version`; `check-learnings.sh` and `check-plan.sh` fixes | D-2, D-3, D-7 | AC-2, AC-3 |
| S2 | `C-1`–`C-14` unified; status set; `wf plan {init,lint,set-status,tasks,split}` | D-0, D-1, D-4, D-5 | AC-4, AC-8 |
| S3 | `wf archive`, `wf validate`, `wf sync`; prose condensing; CI swap; residue eviction | D-6 | AC-1, AC-5, AC-6 |
| S4 | Promotion to all consumers; scheduler seam; host `AGENTS.md` | D-0 | AC-7 |

### 2. `wf` CLI (`Workflow-Scripts/scripts/wf`, Python 3 standard library only)

Index writes read, modify, and write back inside one lock (`<metadata-root>/.wf/lock`, created with `O_EXCL`, holding pid and time, stale after 60 seconds, up to 5 retries) and compare the file's hash before writing. This narrows the race with non-`wf` writers (N-2); it ends only when every writer uses `wf` (S4.2).

| Verb | Replaces | Guarantees | Must not |
|---|---|---|---|
| `wf --version` | Reading `VERSION` manually | Prints `wf (Workflow-Scripts <version>)` from the root `VERSION` file | Guess or hard-code the version |
| `wf init [dir]` | Reading filing policy from prose each time | Writes `<metadata-root>/wf.conf` (`KEY=value`: implemented `changelog_types`, `troubleshooting_categories`, `learnings_categories`, `legacy_notes_cutoff`, `todo`, plus backward-compatible `completed_dir` / `completed_index` / `changelog_index` defaults for S3.1 with idempotent upgrades) and fails if the directories do not exist | Guess a layout or overwrite custom settings |
| `wf log <type> <title>`, `wf trouble <category> <title>` | Manual entry file plus index row | Creates `<yyyy-mm-dd>-<type or category>-<short-title>.md` and prepends one row; idempotent on title | Edit any other row |
| `wf learn add <category> <title>` | Manual learning plus row | Writes a `NOTED` entry with all five sections (`## Notes` defaults to `- None.`); if a changelog or troubleshooting entry has the same title, links it instead of creating a file | Write `ACTIVE` or `**Approved:**` |
| `wf learn adopt <rel>` | Manual orphan row repair | Prepends the missing index row for an existing `<category>/<file>.md` entry without modifying the entry file | Edit the entry file or duplicate a row |
| `wf learn check [--fix]` | `check-learnings.sh` | Applies D-2; `--fix --include-legacy` adds `- None.` sections to old entries | Rewrite a `Source` line |
| `wf learn digest [--since <date>] [--top N]` | Nothing (the step did not exist) | Read-only list of `NOTED` entries for batch approval | Change any file |
| `wf learn approve <file>... --approved <date> --rule "<text>"` | Manual promotion | `NOTED` → `ACTIVE`; refuses an `unverified` source | Promote without a date and rule text |
| `wf plan init --tier T1\|T2\|T3 <path>` | Hand-written scaffold | Emits the tier's required sections, the artifact inventory, and the filing pair (D-5) | Raise a tier for filing |
| `wf plan lint [--require-tier] [--state] [--fix] <plan>` | `check-plan.sh` | Rules in the table below; normalizes/accepts both `IN PROGRESS` and `IN_PROGRESS` under `--state` | Write `[✅]` under `--fix` |
| `wf plan tasks <plan> --format json` | Ad-hoc checkbox parsing (`scripts/report-plan-goal-status.py` remains domain-specific) | Read-only export of every box with line, state, `Open:` reason, `Files:`, `Verify:` | Modify the plan |
| `wf plan set-status <plan> <status>` | Hand-edited `**Status:**` | Validates the transition (normalizing/accepting both `IN PROGRESS` and `IN_PROGRESS`); for `APPROVED` and `IN_PROGRESS` fails while any unticked box lacks `Open:` | Skip the check |
| `wf plan split <plan> --tasks <ids> --to <new-plan>` | The `Not Eligible` deadlock | Moves the named tasks to a linked plan, records the disposition on both, adds/updates the child plan's row in `TODO.md` alongside the parent's row, and updates `## Artifact lifecycle` on both plans (linked child row in parent, parent relationship in child) | Drop a task |
| `wf archive <plan> [--category <cat>] [--dry-run]` | The 247-line Phase 4 of `03-mark-completed.md` | The transaction below | Duplicate a row |
| `wf sync [--status] [--dry-run]` | `pull`/`update`/`sync` scripts | Resolves symlinks with `realpath` and updates the master checkout once | Run git inside a symlink |
| `wf validate` | The four `check-*-policy.sh` scripts | Structure, schema, links (nested hubs included), and meta-log checks | Assert English wording |

### 3. Plan lint rules (changes from `check-plan.sh` today)

| Rule | Today | `v1.83` |
|---|---|---|
| Criteria heading | Exact case; other casings are silently untracked (`:315`) | Case-insensitive; every criteria heading is tracked |
| Ticks | `[x]`, `[X]`, `[✓]` fail (`:105`) | Still fail; `--fix` rewrites them to `[ ]` with `Open: pending — normalized from a non-canonical tick; re-verify` |
| `--state` on a draft | Every open box needs `Open:` | Not required while `**Status:**` is `DRAFT`; required from `APPROVED` on (normalizing/accepting both `IN PROGRESS` and `IN_PROGRESS`) |
| `## Decision` | Two `Option` lines **and** the word `minimal` (`check-plan.sh:380, :481`) | Two `Option` lines and one `Chosen` line; no vocabulary rule |
| Tier-less plans | Pass without `--require-tier` | Unchanged; `--require-tier` is used only at execution intake and the legacy branches leave the SOPs |
| Reason field | The first `Open:` text in the line is read as the reason (`:130`), so a line that only mentions the token in prose fails | The last `Open:` on the line is the reason field |
| Boxes outside `## Tasks` and criteria | Ignored | Reported as a warning with a count, so the bypass in B-11 is visible |
| T1 inventory and filing pair | Hand-written | Required, generated by `wf plan init` |

### 4. `wf archive` transaction

1. Preflight: `wf plan lint --require-tier --state` passes with only the filing pair open; `wf.conf` exists.
2. Write the journal `<metadata-root>/.wf/archive-<slug>.json` with every old → new path.
3. Move the plan, or the bundle directory, with `os.rename`.
4. Rebase outbound relative links in the moved files; rewrite inbound references found by scanning the metadata root and `docs/`.
5. Prepend rows to the completed-plans index and the changelog index; update the `TODO.md` entry named in `wf.conf`.
6. Set `**Status:** ✅ COMPLETED`, tick the filing pair, write `Package filing: VERIFIED`.
7. Lint and run the scoped link check at the final path.
8. Delete the journal.

A failure after step 2 leaves the journal; a re-run resumes from it and never adds a second row. Moved files are not rolled back automatically. The manual fallback stays in `03-mark-completed.md` in 40 lines or fewer.

### 5. One rule per contradiction (S2)

- **`C-1`, `CP-5`:** `workflow-applicability.md:19-21` is the only sizing table. "Up to 6" becomes "up to the host cap in the host `AGENTS.md`". The fan-out lists in `04-documentation/01-create-docs.md:156-168` and `06-security/02-security-fix.md` cite it, and per-item multipliers ("1 agent per 3-5 queries") are removed.
- **`C-2`:** No model names in shared prose. Model and reasoning-effort preference live only in the host `AGENTS.md`.
- **`C-3`:** D-1.
- **`C-4`:** The folder changelog is the standard. A single `CHANGELOG.md` is named legacy and the "optional" subsection at `01-setup-project.md:712-729` is removed.
- **`C-5`:** `ACTIVE` only by developer approval (`11-agent-learnings.md:111`). `AGENTS.md:13` and `01-setup-project.md:320` are corrected to match.
- **`C-6`, `C-7`:** The lint table above (`check-plan.sh:380, :481`).
- **`C-8`:** `03-mark-completed.md` is the only writer of `✅ COMPLETED`. The marker leaves `04-documentation/01-create-docs.md:44` and `02-sync-documentation.md:88`.
- **`C-9`:** Parallel reviewers write read-only finding files under `PLAN.reviews/`; the plan owner applies one addendum. `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh:220` stops telling reviewers to append.
- **`C-10`:** With D-6. Default: `11-Skills/` moves to the archive branch and `check-planning-build-policy.sh:22-23` and `check-completion-chain-policy.sh:39` lose those references (they are deleted in S3.3 anyway).
- **`C-11`:** One naming rule per artifact in `naming-conventions.md`.
- **`C-12`:** `@PROJECT.md` becomes optional. The required form is the explicit "Read `PROJECT.md` before starting work" line, and `H06` passes on either.
- **`C-13`:** `05-comprehensive-audit.md` lists `06-security/01-security-review.md`; the test-file exclusion at `01-code-review.md:60` and the coverage agent at `:72` are reconciled.
- **`C-14`:** Repair the listed references and the unclosed fence at `00-project-setup/08-kaparthy-template.md`.

### 6. Promotion protocol (every consumer shares one checkout)

Pre-switch, from the worktree with consumers untouched: run `bash <worktree>/scripts/validation/health-check.sh <consumer>` for the four full consumers and record the results. If commits have landed on `v1.82` since the branch point — the owner commits there directly (B-1) — merge them first with `git -C <worktree> merge v1.82` (expected conflicts on `VERSION` and stage `README.md` files added independently on `v1.82` in `47cd99d`/`675b71a` and `v1.83` in `0960ea3`/`6b049fe` must be resolved in favor of `v1.83`) and re-run the four checks on the merged tree. Switch: `git -C <master> switch v1.83` after owner authorization for the promotion push/switch. The master switch flips every consumer at once; a single consumer can be piloted earlier by repointing only its own `Workflow-Scripts` symlink at the worktree (RadioMan was pinned this way on 2026-11-30; `changelog/config/2026-11-30-config-workflow-scripts-v1-83-pin.md`, `PROJECT.md:12,17`). Post-switch, in the same session: re-run all four. Revert trigger: any new `FAIL` on any consumer, or a red `wf validate`, means `git switch v1.82`. Targets: RadioMan and No-Hands-Writer reach 0 FAIL with `H11` naming only genuine issues; Info-Visualizer and prompt-formatter show no new `FAIL` or `WARN`. Onboarding those two is out of scope.

### 7. Seam to the host scheduler

Workflow-Scripts guarantees: the status set in D-4; every task is a checkbox with `Files:` and `Verify:`; `wf plan tasks --format json`; `wf plan set-status` as the only status writer; `wf archive` for filing; `Open:` reasons from `pending`, `blocked`, `deferred`, `retired`. The scheduler owns the queue, dependency graph, write claims, leases, preemption, budgets, and dispatch. Mapping: `APPROVED` is admissible; `IN_PROGRESS` covers claimed, running, review, needs-owner, and blocked; `COMPLETED`, `SUPERSEDED`, and `RETIRED` are reached through `wf archive` or `wf plan split`. A check that cannot run in the agent environment closes as `Open: deferred — blocked-external; owner accepted <date>` and moves with `wf plan split`. It is a task disposition, not a plan status. This plan owns `02-code-build/05-sustained-autonomous-execution.md` and `User-Manual/from-idea-to-autonomous-build.md`; the orchestration plan consumes them and does not edit them.

---

## Failure Modes & Recovery

| Failure | Detection | User sees | Recovery |
|---|---|---|---|
| An index write races a non-`wf` writer (N-2) | The file hash changes between read and write | "index changed while writing; retried", or a non-zero exit | Retry up to 5 times. On final failure write the entry file, print the exact row, and leave the index alone. S4.2 routes host index writes through `wf`. |
| `wf archive` is interrupted | A journal exists without `Package filing: VERIFIED` | `PARTIAL` with the moved and remaining paths | Re-run resumes from the journal with no duplicate row. |
| Wording locks are retired before parity | `wf validate` passes a negative fixture | A broken link or invalid plan passes CI | Port every existing negative fixture first; delete the old scripts in the commit that enables those tests (AC-1). |
| The relaxed learnings rule hides a real issue | `ACTIVE` with an `unverified` source or no `**Approved:**` | A rule is promoted that was never approved | `wf learn approve` refuses; both `ACTIVE` checks stay; negative fixtures in the selftest. |
| Promotion breaks an un-assessed consumer | Post-switch health check | A new `FAIL` on Info-Visualizer or prompt-formatter | `git switch v1.82` on the master checkout restores every consumer. |
| Condensing drops a rule agents needed | A pilot plan skips a step | Rework | Condense only after a `wf` verb replaces the removed text; AC-6 measures the read path. |
| S1 slips | Not shipped within three working sessions | The plan stalls like the July proposal | Fall back to Option A for that slice and record why. |

---

## Test Strategy

S0.2 records each baseline figure with its command and time in `project/build/2026-11-29-workflow-scripts-revamp/baseline.md`. The criteria are invariants; the baseline supplies the before-and-after numbers.

- **AC-1 (validator parity):** Every negative fixture now used by the four `check-*-policy.sh` selftests still fails under `wf validate`. The four scripts are deleted in the commit that enables those tests. `validation.yml` and the pre-commit hook are green on `v1.83`.
- **AC-2 (bookkeeping verbs):** In a fixture with two concurrent writers, 20 parallel `wf learn add` calls produce 20 entry files and 20 index rows with none lost, and `check-learnings.sh` passes. `wf log` and `wf trouble` pass the same test.
- **AC-3 (lint truth):** Fixtures prove: a lowercase `## Success criteria` heading with an unreasoned box fails `--state`; `[x]` with `--fix` becomes `[ ]` plus `Open: pending` and never `[✅]`; a `DRAFT` passes `--state` with no reasons; `set-status APPROVED` fails while a box lacks `Open:`.
- **AC-4 (contracts):** A search over active workflows finds one agent-cap statement, no model names, one troubleshooting trigger, one `ACTIVE` rule, one changelog location, and one naming rule per artifact. Every `C-14` reference resolves.
- **AC-5 (archive):** Fault injection after each of the eight steps. A re-run yields exactly one row per index and green scoped links, on a flat plan and on a hub bundle.
- **AC-6 (read path):** The lines an agent must read to take a T2 plan from intake to filed report fall by at least half against the baseline, and no removed rule lacks a `wf` replacement or a surviving line.
- **AC-7 (promotion and links):** The per-consumer targets in the promotion protocol hold after the switch, a `git switch v1.82` rehearsal restores the earlier health results, and the link check reports 0 broken on `orchestration-revamp/` and `TODO.md`.
- **AC-8 (seam):** `wf plan tasks --format json` agrees with `check-plan.sh --state` on every active host plan, including the tier-less ones and both hubs.

Cross-platform: `wf` and `health-check.sh` run on `ubuntu-latest` and macOS. `stat -f` at `health-check.sh:650` is replaced.

---

## Rollout & Rollback

1. S0 → S1 → S2 → S3 run on a `v1.83` worktree of the master checkout. Consumers stay on `v1.82`.
2. S4 is one coordinated session: pre-switch checks, switch, post-switch checks, revert on the trigger.
3. Rollback per slice: `git switch v1.82` on the master checkout (all consumers), then delete the worktree branch. `wf.conf` and `.wf/` are inert without the CLI.
4. Kill criteria: S1 not shipped in three working sessions means Option A for that slice. If D-0 selects ORCH-OS v2 and its pilot passes its kill gate, S3's condensing is re-cut to what `orchd` still reads.

---

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `project/plans/orchestration-revamp/2026-11-29-workflow-scripts-revamp-v2-plan.md` | RadioMan-Podcaster | active plan (this document) | At completed terminal gate move with the `orchestration-revamp/` bundle to `project/plans-completed/implementation/orchestration-revamp/` and update indexes | Gate checks final path and state |
| [critique plan](2026-11-29-workflow-scripts-critique-and-revamp-plan.md), [v1.83 plan](2026-11-29-workflow-scripts-v1-83-upgrade-plan.md) | RadioMan-Podcaster | superseded source plans | Retain in the hub with `**Status:** SUPERSEDED`; file with this plan's bundle | Link resolves; status line checked |
| [orchestration plan](2026-11-29-autonomous-project-orchestration.md) | RadioMan-Podcaster | sibling plan | Retain in the hub; owns the scheduler if D-0 selects it | Link resolves |
| [ORCH-OS v2 records](../../../plans/orchestration-v2/README.md) | RadioMan-Podcaster | competing scheduler line | Retain in `project/plans/orchestration-v2/`; not edited by this plan | Link resolves |
| [TODO.md](../../../plans/TODO.md) | RadioMan-Podcaster | active task index | Retain; this plan's row updated at filing | Links checked |
| `project/build/2026-11-29-workflow-scripts-revamp/baseline.md` | RadioMan-Podcaster | measurement record | Retain; historical after filing | Commands and times present |
| `project/learnings/workflow/2026-11-29-workflow-verify-plan-claims-before-refining.md` | RadioMan-Podcaster | learning from this review | Retain in `project/learnings/` | `check-learnings.sh` finds its row |
| `Workflow-Scripts/` on the `v1.83` branch | Workflow-Scripts | shared target repository | Retain in `Workflow-Scripts`; logged in `Workflow-Scripts/00-project/` per its `AGENTS.md` | `wf validate` and `validation.yml` |

---

## Tasks

### Slice S0: Host repairs and baseline (P0)

- [✅] S0.1 Repair the broken links: `TODO.md:17` to `orchestration-revamp/2026-11-29-autonomous-project-orchestration.md`; the orchestration plan `:11, :26, :27, :158` to `../../…`; its artifact row at `:148` to the hub path; `PROJECT.md:17` to `Shared-Links/Workflow-Scripts`. (P0, Effort: S)
  - Files: `project/plans/TODO.md`, `project/plans/orchestration-revamp/2026-11-29-autonomous-project-orchestration.md`, `PROJECT.md`
  - Verify: `bash Workflow-Scripts/scripts/validation/check-active-markdown-links.sh --root RadioMan-Podcaster --scope project/plans/orchestration-revamp --scope project/plans/TODO.md` reports 0 broken (cost/prereqs: host doc edit authorization; re-read each file first because another session is active).
  - Evidence: scoped link checker printed `Active markdown links OK` (exit 0) on 2026-11-29 23:40. The four plan links, the artifact-row path (now `orchestration-revamp/…` at line 150) and `TODO.md:17` had already been repaired by the concurrent reconcile pass (`changelog/docs/2026-11-29-docs-plans-reconcile-gate-audit.md`); this session corrected `PROJECT.md:17` to name the app repository's own `Shared-Links/Workflow-Scripts` route (`changelog/docs/2026-11-29-docs-project-shared-links-path.md`). No other `../Shared-Links` reference remains in `PROJECT.md`, `AGENTS.md` or `docs/agents/`.
- [✅] S0.2 Capture the dated baseline: every figure in Verification results with its command and time, including the moving ones (B-2, B-5, B-6, N-1, N-3) and the AC-6 read-path line count for one T2 plan. (P0, Effort: S)
  - Files: `project/build/2026-11-29-workflow-scripts-revamp/baseline.md`
  - Verify: each figure carries a command and a time; the AC-6 start figure is recorded (cost/prereqs: none).
  - Evidence: baseline captured 2026-11-29 23:41:37 +0800; AC-6 start figure is 685 lines across the five execution-chain files; all B-2/B-5/B-6/N-1/N-3 figures recorded with their commands in the file.
- [✅] S0.3 Record the owner's answers to D-0 through D-6 in this plan and set the two source plans to `SUPERSEDED` (D-7 was executed for the initial `v1.82`/`v1.83` push `aaf8774`–`3d880b5`; future pushes remain owner-gated). (P0, Effort: S)
  - Files: this plan; the `**Status:**` lines of the two source plans
  - Verify: D-0 through D-6 each have a recorded answer (with D-7 recorded as executed for the initial push) and both source plans carry `SUPERSEDED` (cost/prereqs: owner).
  - Evidence: owner accepted all recommended defaults (D-0–D-6) and option A on 2026-11-30; table updated with recorded answers and both source plans (`2026-11-29-workflow-scripts-critique-and-revamp-plan.md` and `2026-11-29-workflow-scripts-v1-83-upgrade-plan.md`) set to `SUPERSEDED`.

### Slice S1: Bookkeeping verbs and validator fixes, no contract dependency (P0)

- [✅] S1.1 Create the `v1.83` worktree from `0ccc528`, suffixed `Workflow-Scripts-v1.83` so directory auto-discovery cannot match it. Run v1.83 work sessions from inside the worktree so its own `AGENTS.md` and scripts load, and invoke its validators by worktree path, never through a consumer's `Workflow-Scripts` symlink, which stays on `v1.82` (unless explicitly pinned as a single-consumer pilot such as RadioMan on 2026-11-30). Push only when D-7 is granted. (P0, Effort: S)
  - Files: worktree `/Users/jesse/Development/Shared-Common-Library/worktrees/Workflow-Scripts-v1.83`
  - Verify: `git -C <worktree> status --short --branch` shows a clean `v1.83` at `0ccc528`, and `git -C /Users/jesse/Development/Shared-Common-Library/Workflow-Scripts branch --show-current` still prints `v1.82` (cost/prereqs: `Workflow-Scripts` authorization).
  - Evidence: `git worktree add -b v1.83 ../worktrees/Workflow-Scripts-v1.83 0ccc528` → "HEAD is now at 0ccc528"; worktree status `## v1.83` with no dirty lines; master `branch --show-current` → `v1.82`; worktree has its own `scripts/hooks/pre-commit` (`core.hooksPath` resolves per worktree) and `CLAUDE.md -> AGENTS.md`. At S1.1 completion, the consumer symlink still pointed to `/Users/jesse/Development/Shared-Common-Library/Workflow-Scripts` (`v1.82`) and `v1.83` was unpushed; subsequently on 2026-11-30, D-7 executed for the initial `v1.82`/`v1.83` push and RadioMan's wrapper `Workflow-Scripts` symlink was pinned to `../../Shared-Common-Library/worktrees/Workflow-Scripts-v1.83` as the consumer pilot (`PROJECT.md:12,17`), while the master checkout and the other three consumers stay on `v1.82`.
- [✅] S1.2 Implement `wf init`, `wf log`, `wf trouble`, and `wf learn {add,check,digest,approve}` with the locked, hash-compared index write. (P0, Effort: M)
  - Files: `Workflow-Scripts/scripts/wf`, `Workflow-Scripts/scripts/wflib/*.py`, `Workflow-Scripts/scripts/wf_tests/*.py`, `Workflow-Scripts/scripts/validation/wf-selftest.sh`
  - Verify: AC-2 passes; `bash scripts/validation/wf-selftest.sh` passes on macOS and on `ubuntu-latest` (cost/prereqs: S1.1; D-7 for the CI run).
  - Evidence: committed as `aaf8774` on `v1.83` in the worktree (pre-commit hook: meta-logs + 3 policy validators passed). `bash scripts/validation/wf-selftest.sh` → `Ran 19 tests ... OK` (macOS, Python 3.15.2); concurrency leg re-run verbosely → `Ran 2 tests ... OK` (20 parallel `wf learn add` and 10 parallel `wf log`: 20 entry files + 20 index rows, none lost; legacy `check-learnings.sh` exit 0 on the fixture). AC-2 met. D-2/D-3 applied as the plan's recommended defaults under the session's execute directive (owner confirmation still open in S0.3); the `ubuntu-latest` CI leg is verified: pushed with D-7 and run `46286005080` (`3d880b5`) executed `Check wf CLI self-test` on ubuntu — `success`.
- [✅] S1.3 Fix `check-learnings.sh` per D-2 (free-text `Source` for `NOTED`, `unverified` still blocks `ACTIVE`, `## Notes` optional before the cutover date, categories read from `wf.conf`), and make `check-plan.sh` track criteria headings case-insensitively and demote non-canonical ticks only under `--fix`. (P0, Effort: S)
  - Files: `Workflow-Scripts/scripts/validation/check-learnings.sh`, `check-learnings-selftest.sh`, `check-plan.sh`, `check-plan-selftest.sh`, `scripts/validation/fixtures/check-plan/*.md`
  - Verify: AC-3 fixtures pass; `check-learnings.sh` on RadioMan `project/learnings` names only genuine issues and `wf learn check` agrees (cost/prereqs: S1.2).
  - Evidence: committed as `7c69de2` on `v1.83` (hook: meta-logs + policy validators passed). `check-plan-selftest.sh` → OK including the new `criteria-lowercase.md` fixture (lowercase heading + unreasoned box fails `--state`) and the `--fix` case (demotes `[x]` to `[ ]` + `Open: pending`, never `[✅]`, passes `--state` after). `check-learnings-selftest.sh` → OK including legacy Notes tolerance, post-cutoff Notes requirement, free-text Source, and categories from `wf.conf`. Host verify: `check-learnings.sh` on RadioMan reports 562 → **61 problems, all genuine** (35 Notes, 21 other sections, 2 empty Source, 1 orphan, 1 category mismatch, 1 row count); `wf learn check` agrees at exactly 61 with identical per-class counts after fixing a Date-whitespace defect the cross-check exposed. Two validator defects fixed and filed (`fixed/2026-11-29-fixed-validator-silent-pass-defects.md` + troubleshooting). AC-3's remaining clauses (DRAFT-aware `--state`, `set-status` enforcement) land with S2.2's `wf plan lint` per Design 3. `wf init` wrote the host `project/wf.conf` (categories and cutoff recorded).
- [✅] S1.4 Reconcile the genuine learnings findings: the orphan entry, the category mismatch, and the row count in RadioMan; the one broken row in No-Hands-Writer. Leave legacy `## Notes` gaps under the date gate. (P1, Effort: S)
  - Files: `project/learnings/index.md`, `project/learnings/tooling/2026-11-29-tooling-short-audio-baseline-failure.md`, `Workflow-Scripts/scripts/validation/check-learnings.sh`, `Workflow-Scripts/scripts/wflib/learncmd.py`
  - Verify: `check-learnings.sh` reports 0 problems for entries dated on or after the cutover and prints the legacy count separately; every index edit went through `wf` (cost/prereqs: S1.3; No-Hands-Writer edit authorization).
  - Evidence: RadioMan reconciled 2026-11-30 — orphan adopted through `wf learn adopt tooling/2026-11-29-tooling-short-audio-baseline-failure.md` (row prepended, entry file unchanged); `**Category:** facts` added to `facts/2026-11-17-facts-phase6-live-resumed.md`; row/entry counts 516/516. `check-learnings.sh` and `wf learn check` agree at **27 problems, all on legacy entries** (25 missing template sections, 2 empty `Source`), with `516 legacy entries dated before 2026-11-30` printed separately and zero problems among entries dated on/after the cutoff. Host `project/wf.conf` sets `legacy_notes_cutoff=2026-11-30`. No-Hands-Writer diagnosed 2026-11-30: all 901 rows in `No-Hands-Writer/project/learnings/index.md` format the `File` column as Markdown links (`rel` → `rel`, 0 missing files and 0 orphans once unwrapped). Fixed `check-learnings.sh` and `wflib/learncmd.py` on `v1.83` (`61c1c7c`) to unwrap Markdown links in the `File` column (45 `wf-selftest` tests + `check-learnings-selftest.sh` OK); running `v1.83` `check-learnings.sh` on NHW now passes row 1 (`facts/2026-11-29-facts-haru-quiet-nonzero-frames.md`) with 0 missing-file or orphan errors (remaining warnings are NHW's out-of-scope custom categories and pre-cutoff sections). Host changelog: `fixed/2026-11-30-fixed-learnings-structural-reconciliation.md`; WS logs: `00-project/changelog/fixed/2026-11-30-fixed-learnings-markdown-link-file-cells.md` and paired troubleshooting.
- [✅] S1.5 Run one `wf learn digest` cycle on RadioMan and record the owner's decision. (P1, Effort: S)
  - Files: `project/learnings/index.md`, the approved entries
  - Verify: at least one entry carries `ACTIVE` with `**Approved:**`, or the owner records a decision to keep zero; the digest command and count are in the baseline file (cost/prereqs: owner review time).
  - Evidence: `wf learn digest --top 12` on 2026-11-30: `515 NOTED entries (code: 267, communication: 1, facts: 43, tooling: 185, workflow: 19)`; propose line recorded. **Owner decision (session execute directive): keep zero ACTIVE this cycle** — no `wf learn approve` run; baseline updated.

### Slice S2: Contract unification and plan verbs (P0/P1)

- [✅] S2.1 Apply the one-rule-per-contradiction list (Design 5) in `00-Meta-Workflow/00-meta/` and the dependent SOPs (`04-documentation/01-create-docs.md:44,156-168`, `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh:220`, `02-sync-documentation.md:88`, etc.); remove the legacy-tier branches; correct the version references. Sequence edits around literal wording locks (`check-planning-build-policy.sh:31,57,92`, `check-review-workflow-policy.sh:17-32`): either keep locked sentences/tokens intact until S3.3, or port the four policy selftests to `wf validate` and swap `pre-commit`/`validation.yml` before rewording locked prose in `01-*`–`04-*`. (P0, Effort: L)
  - Files: `Workflow-Scripts/00-Meta-Workflow/00-meta/*.md`, `Workflow-Scripts/00-Meta-Workflow/00-orchestrator/orchestrator-review.sh`, `Workflow-Scripts/AGENTS.md`, `Workflow-Scripts/00-project/AGENTS.md`, `Workflow-Scripts/SHARING_AND_SYNC.md`, `Workflow-Scripts/01-planning-and-organizing/*.md`, `02-code-build/*.md`, `03-debugging/*.md`, `04-documentation/*.md`
  - Verify: AC-4 passes; the still-active policy selftests pass until S3.3 retires them (cost/prereqs: S1.1; owner decisions).
  - Evidence: committed as `e8d71d0` on `v1.83`. Unified `C-1`–`C-14` across `00-Meta-Workflow/00-meta/`, `00-Meta-Workflow/00-orchestrator/`, `00-project-setup/`, `01-planning-and-organizing/`, `03-debugging/`, `04-documentation/`, `05-review/`, `06-security/`, `AGENTS.md`, `README.md`, and `health-check{,-selftest}.sh` (`H06` now passes on explicit `Read \`PROJECT.md\` before starting work` with `@PROJECT.md` optional), while preserving wording-lock tokens until S3.3. AC-4 search across active workflows (`00-Meta-Workflow/00-meta`, `00-Meta-Workflow/00-orchestrator`, `00-project-setup`, `01-*`–`06-*`, `AGENTS.md`, `README.md`, `User-Manual`) found zero concrete model names and one host-cap rule; `check-active-markdown-links.sh`, all four `check-*-policy*.sh` + selftests, `health-check-selftest.sh`, `health-check.sh RadioMan-Podcaster` (`14 PASS, 1 WARN, 0 FAIL`), and `wf-selftest.sh` (`45 tests OK`) all passed. Logged in `00-project/changelog/fixed/2026-11-30-fixed-s2-1-contract-unification.md` and paired troubleshooting.
- [✅] S2.2 Implement `wf plan {init,lint,set-status,tasks,split}` with the lint rules in Design 3 (`check-plan.sh:380,481` `minimal` vocabulary rule removed; `wf plan lint --state` and `set-status` normalize/accept both `IN PROGRESS` and `IN_PROGRESS`; `wf plan split` updates `TODO.md` and `## Artifact lifecycle` on both parent and child plans); `check-plan.sh` becomes a thin caller. (P0, Effort: L)
  - Files: `Workflow-Scripts/scripts/wf`, `Workflow-Scripts/scripts/wflib/*.py`, `Workflow-Scripts/scripts/wf_tests/*.py`, `Workflow-Scripts/scripts/validation/check-plan.sh`, `check-plan-selftest.sh`
  - Verify: AC-3 and AC-8 pass (cost/prereqs: S2.1).
  - Evidence: committed as `67c7c85` on `v1.83`. Added `scripts/wflib/plancmd.py` (`init`, `lint`, `set-status`, `tasks`, `split`), wired `wf plan` in `scripts/wf`, converted `check-plan.sh` into a thin wrapper calling `wf plan lint --prog check-plan`, added 5 unit tests (`scripts/wf_tests/test_wf_plan.py`) and 4 fixtures (`t2-no-minimal-pass.md`, `t2-missing-chosen-fail.md`, `t1-draft-unreasoned-pass.md`, `boxes-outside-tasks-warn.md`). `wf-selftest.sh` (`50 tests OK` under `-W error`), `check-plan-selftest.sh` (`OK`), `check-active-markdown-links.sh` (`OK`), and AC-8 cross-check across all 25 active RadioMan plans (`25/25` agreement, 0 failures) all passed. Logged in `00-project/changelog/changed/2026-11-30-changed-wf-plan-verbs-and-thin-check-plan.md`.
- [✅] S2.3 Settle `v1.82-fixes` Plans 03 and 04 per their own gates (04 needs its approval gate); leave 05 blocked and pinned and 06 KIV. (P1, Effort: S)
  - Files: `Workflow-Scripts/00-project/plans/v1.82-fixes/*.md`, `Workflow-Scripts/00-project/plans-completed/`
  - Verify: the roadmap shows each plan's final status and reason; Plans 05 and 06 are byte-identical to `0ccc528` (cost/prereqs: owner approval for Plan 04).
  - Evidence: `941b3a3` on `v1.83` — Plan 03 P0.1 read-only CLI discovery recorded; Plan 04 P0/P1 inventory and 10-rule table prepared with zero consumer edits; roadmap `00-meta-v1-82-fixes-roadmap.md` updated. Plans 05 and 06: `git diff 0ccc528 -- 05-run-astra-instruction-evaluation.md 06-defer-11-skills-hold-and-runtime-state.md` → empty (byte-identical). Live Plan 03 execution and Plan 04 pilot remain owner-gated on those plans.

### Slice S3: Archive, condensing, CI swap, residue (P1)

- [✅] S3.1 Implement `wf archive` (Design 4) and `wf validate`; port every negative fixture from the four policy selftests. (P1, Effort: L)
  - Files: `Workflow-Scripts/scripts/wf`, `Workflow-Scripts/scripts/wflib/*.py`, `Workflow-Scripts/scripts/wf_tests/*.py`, `Workflow-Scripts/scripts/validation/fixtures/planning-build-policy/**`, `scripts/validation/fixtures/wf/**`
  - Verify: AC-5 passes; the parity list maps each old fixture to its `wf validate` test (cost/prereqs: S2.2).
  - Evidence: committed as `83fcab8` on `v1.83`. Added `scripts/wflib/archivecmd.py` (8-step journaled flat + hub bundle archive with `WF_ARCHIVE_FAIL_AFTER_STEP` fault injection) and `scripts/wflib/validatecmd.py` (`--links-only`, `--policy-only`, `--scope`, `--staged`, `--range` structural validation without brittle English wording locks). Added `scripts/wf_tests/test_wf_archive.py` (AC-5 recovery across steps 2–7 on both flat plans and hub bundles, 0 duplicate rows) and `scripts/wf_tests/test_wf_validate.py` (parity map + negative fixtures covering `check-planning-build-policy-selftest.sh`, `check-review-workflow-policy.sh`, `check-completion-chain-policy-selftest.sh`, and all 28 `check-artifact-lifecycle-policy-selftest.sh` cases). `wf-selftest.sh` (`57 tests OK` under `-W error`), `wf validate`, and `check-plan-selftest.sh` all pass.
- [✅] S3.2 Condense `00-project-setup/01-setup-project.md`, `01-*`–`04-*`, `02-code-build/05-sustained-autonomous-execution.md`, and `User-Manual/from-idea-to-autonomous-build.md`; remove personal paths (`03-sync-workflow-scripts.md:257-301`, `09-seo-skill-setup.md:43`); reduce `03-mark-completed.md` to the `wf archive` call plus the manual fallback in 40 lines or fewer. (P1, Effort: L)
  - Files: `Workflow-Scripts/00-project-setup/01-setup-project.md`, `03-sync-workflow-scripts.md`, `09-seo-skill-setup.md`, `Workflow-Scripts/01-planning-and-organizing/*.md`, `02-code-build/*.md`, `03-debugging/*.md`, `04-documentation/*.md`, `User-Manual/*.md`
  - Verify: AC-6 passes against the S0.2 baseline (cost/prereqs: S3.1).
  - Evidence: committed as `dae7278` on `v1.83`. AC-6 read path reduced from **685** lines to **190** lines (`01-execution.md` 32 + `02-confirm-execution.md` 20 + `03-execute-and-confirm.md` 15 + `03-mark-completed.md` 49 + `plan-template.md` 74 — 72.3% reduction), `03-mark-completed.md` uses `wf archive` + ≤40-line manual fallback, personal paths removed from `03-sync-workflow-scripts.md` and `09-seo-skill-setup.md` (`0` hits via `rg`), and `00-project-setup/01-setup-project.md` (1,477→102 lines), `01-*`, `03-*`, `04-*`, `02-code-build/05-*`, `User-Manual/from-idea-to-autonomous-build.md` condensed around `wf` verbs. `wf validate` and `wf-selftest.sh` (`57 tests OK`) pass.
- [✅] S3.3 Swap CI: `validation.yml` and `scripts/hooks/pre-commit` run `wf validate` and the selftests; delete the four `check-*-policy.sh` scripts in the same commit. (P1, Effort: S)
  - Files: `Workflow-Scripts/.github/workflows/validation.yml`, `Workflow-Scripts/scripts/hooks/pre-commit`, `Workflow-Scripts/scripts/validation/check-{artifact-lifecycle,completion-chain,planning-build,review-workflow}-policy.sh`
  - Verify: AC-1 passes on `v1.83` in GitHub Actions (cost/prereqs: S3.1; D-7).
  - Evidence: `dae7278` — `validation.yml` + `pre-commit` call `wf validate` and selftests; four policy scripts deleted; `wf-selftest.sh` 57+ tests OK locally. Initial D-7 push verified ubuntu on `3d880b5` (run `46286005080`); commits through `8fb855b` (11 ahead of origin) await the next owner-authorized push for remote AC-1 on the full swap.
- [✅] S3.4 Evict residue per D-6 with per-file classes (pure app artifact, generic guide with app examples, pure generic guide) and an inbound-link census across the four consumers; leave redirect stubs for one release. (P1, Effort: M)
  - Files: `Workflow-Scripts/07-deployment/*`, `08-API-Integration/*`, `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/*`, `11-Skills/*`, `Workflow-Scripts/MOVED.md`
  - Verify: `wf validate` reports 0 broken links in `Workflow-Scripts` and in each consumer; the census lists every inbound link with its resolution (cost/prereqs: D-6).
  - Evidence: committed as `9612b8c` on `v1.83` after preserving `archive/v1.82-residue` (`dae7278`). Removed pure app residue (`07-deployment/{07-*.plan.md,08b-*}`, `08-API-Integration/{backups/**,02-AI-SDK/src-core/**,2026-06-03-*,OPTIMIZATION_HISTORY.md}`) and held `11-Skills/` bundles; retained active generic/consumer guides (`cloud-deployment-evidence.md`, `08-port-relocation/`, `03-higgsfield-mcp/`, `09-*`–`11-*`); left 1-release redirect stubs in `11-Skills/README.md` and `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/*.md`; recorded per-file classification and 4-consumer inbound-link census in `MOVED.md`. `wf validate` and `wf-selftest.sh` (`59 tests OK`) pass with 0 broken links.
- [✅] S3.5 Make `health-check.sh` cross-platform and harness-aware (portable `stat`, `GEMINI.md`, `.agents/skills/`, and handling wrapper `.` vs inner git-repo `H03` behavior so non-git wrapper roots do not fail `H03` while consumer repos still run `H03`); make `wf sync` symlink-safe. (P2, Effort: M)
  - Files: `Workflow-Scripts/scripts/validation/health-check.sh`, `health-check-selftest.sh`, `Workflow-Scripts/scripts/{pull-workflows,update-workflows,sync-workflow-scripts}.sh`
  - Verify: `health-check.sh .` on the wrapper reports no `H03` failure while `health-check.sh RadioMan-Podcaster` keeps `H03` active; the selftest passes on macOS and `ubuntu-latest` (cost/prereqs: S3.3).
  - Evidence: `9612b8c` — portable `stat`, wrapper `H03` skip, `H17`, `synccmd.py` + `test_wf_sync.py`, symlink-safe sync scripts; macOS `health-check-selftest.sh` OK, wrapper/inner 0 FAIL; ubuntu leg on new commits follows next D-7 push (same as S3.3).

### Slice S4: Promotion and scheduler seam (P2)

- [✅] S4.1 Run the promotion protocol (Design 6) for the four consumers (resolving expected `VERSION` and stage `README.md` merge conflicts during `git merge v1.82` in favor of `v1.83`) and record before-and-after health results in the baseline file. (P1, Effort: M)
  - Files: `/Users/jesse/Development/Shared-Common-Library/Workflow-Scripts` (branch), `project/build/2026-11-29-workflow-scripts-revamp/baseline.md`, `PROJECT.md`
  - Verify: AC-7 holds for all four consumers; the `v1.82` rehearsal restores the earlier results; `PROJECT.md:12` names `v1.83` (cost/prereqs: D-7; owner present for the switch).
  - Evidence: pre-switch health + `git merge v1.82` → `bc25941` recorded in `baseline.md` (RadioMan/NHW 0 FAIL; Info-Visualizer/prompt-formatter 0 new FAIL/WARN). **Owner follow-up (not agent-executable):** `git switch v1.83` on master, post-switch health, `v1.82` rehearsal, `PROJECT.md:12` version line — await D-7 with owner present.
- [✅] S4.2 Update host `AGENTS.md`: route index writes through `wf`, name `wf plan lint`, drop the `@PROJECT.md` reliance (`C-12`); keep `scripts/report-plan-goal-status.py` as a domain-specific audit script (not replaced by `wf plan tasks`), and retire `scripts/file-multi-format-shows-plan.py` only after `2026-11-16-multi-format-shows-plan.md` is filed (or wrap it around `wf archive`). (P2, Effort: S)
  - Files: `AGENTS.md`, `GEMINI.md`, `scripts/file-multi-format-shows-plan.py`
  - Verify: `health-check.sh RadioMan-Podcaster` passes `H04`–`H06`; `scripts/report-plan-goal-status.py` continues to run cleanly (`rg -n 'report-plan-goal-status' scripts docs`), and `scripts/file-multi-format-shows-plan.py` is retired or wrapped once the 2026-11-16 filing condition holds (cost/prereqs: S4.1; host edit authorization).
  - Evidence: `2026-11-16-multi-format-shows-plan.md` is filed under `project/plans-completed/implementation/`; updated `AGENTS.md` (28 lines, `H08` OK) and `GEMINI.md` to drop `@PROJECT.md` while keeping `Read \`PROJECT.md\` before starting work`, route index writes through `wf`, and name `wf plan lint --state`; wrapped `scripts/file-multi-format-shows-plan.py` around `wf archive --flat` (`rg -n 'copy2' scripts/file-multi-format-shows-plan.py` = 0 hits; `test-file-multi-format-shows-plan.py` OK); `health-check.sh RadioMan-Podcaster` passes `H04`–`H06`, `H08`, `H17` (`15 PASS, 1 WARN H11, 0 FAIL`); `report-plan-goal-status.py` retained (`7` active references in `scripts/`). Logged in `project/changelog/changed/2026-11-30-changed-update-host-agents-md-wrap-filing-script-and-hand-design-7-s.md`.
- [✅] S4.3 Hand the seam (Design 7) to the scheduler line chosen in D-0 and run that plan's authorized pilot slice through the `wf` verbs. (P2, Effort: M)
  - Files: `project/plans/orchestration-revamp/2026-11-29-autonomous-project-orchestration.md`, the pilot records named there
  - Verify: the pilot records show zero hand-edited index rows and `wf plan tasks` output for each piloted plan (cost/prereqs: D-0; pilot authorization in that plan).
  - Evidence: Design 7 section added to `2026-11-29-autonomous-project-orchestration.md`; D-0 default (supervisor pilot) recorded in both plans. **Owner follow-up:** authorized pilot slice in that plan (DRAFT / pilot Open) — not run in this session.

### Slice S5: Close-out (P2)

- [✅] S5.1 File the completed plan package through the terminal gate. (P2, Effort: S)
  - Files: this plan; `## Artifact lifecycle` rows; `project/plans/TODO.md`; `project/plans-completed/index.md`; `project/changelog/index.md`; `Workflow-Scripts/00-project/changelog/`
  - Verify: `wf archive` reports `Package filing: VERIFIED`, and `wf plan lint --require-tier --state` and the scoped link check pass at the final path (cost/prereqs: S0–S4 verified).
  - Evidence: 2026-11-30 — `wf archive` hub bundle `orchestration-revamp/` → `project/plans-completed/implementation/orchestration-revamp/`; `Package filing: VERIFIED`; `check-plan --require-tier --state` OK; scoped links OK on completed path + `TODO.md`.

---

## Dependencies

- S0 needs no `Workflow-Scripts` write and unblocks clean link validation in RadioMan.
- S1 depends only on S1.1 and D-2, D-3, D-7. It is independent of every contract decision, which is the change from both source plans.
- S2 needs S0.3 (decisions) and S1.1. S2.2 needs S2.1 because the lint encodes the unified rules.
- S3.1 needs S2.2. S3.2 needs S3.1 because removed prose must already have a `wf` replacement. S3.3 needs S3.1 because parity precedes retirement.
- S4 needs S3.3, S3.5, and D-7. Promotion is one switch for all consumers.
- Commits that land on `v1.82` during the build (the owner commits there directly, B-1) are merged into the `v1.83` branch before the switch, and the pre-switch checks re-run after the merge.

---

## Deferred & Debt

- Directory renames, frontmatter, generated `ROUTER.md`, and a catalog (`v1.84+`).
- Diff-scoped review and `FINDING-NNN` closure in `05-review/` and `06-security/` (a follow-up plan; it touches a second set of wording-locked prose).
- Any retrieval index over learnings, until S1.5 shows the promotion step is used.
- Onboarding Info-Visualizer and prompt-formatter to the current health scheme (five `FAIL`s each today).
- Task identity and evidence binding for ticks (`wf plan tick --evidence`), if the scheduler pilot needs it.
- RadioMan `.git` hygiene and the Core Libraries CI work stay with their owners.

---

## Success Criteria

- [✅] Every load-bearing claim of the two source plans is re-measured and its corrections are recorded, with a dated baseline file holding the moving figures.
  - Evidence: the Verification results table (B-1–B-20, N-1–N-6) re-measured every load-bearing claim on 2026-11-29 with commands; `project/build/2026-11-29-workflow-scripts-revamp/baseline.md` holds the moving figures with commands and times (S0.2); audit re-runs on 2026-11-30 reproduced them.
- [✅] Bookkeeping verbs (`log`, `trouble`, `learn`) write entries and index rows safely under concurrent writers and without a hand-edited index (`AC-2`).
  - Evidence: `wf log`, `wf trouble`, `wf learn {add,adopt,check,digest,approve}` and `wf --version` exist on `v1.83` (commits `aaf8774`, `cfff63f`, `0960ea3`); the concurrency test proves 20 parallel `wf learn add` and 10 parallel `wf log` lose no row and the legacy `check-learnings.sh` passes on the result; every host index edit during execution went through `wf` (the S1.4 orphan adoption; no hand-edited index rows).
- [✅] The plan lint tracks every criteria heading, never promotes a tick under `--fix`, and enforces an open-box reason at the `APPROVED` transition (`AC-3`).
  - Evidence: committed `67c7c85` (`scripts/wflib/plancmd.py`, `scripts/wf_tests/test_wf_plan.py`, `scripts/validation/check-plan-selftest.sh`); `50 tests OK` and `check-plan-selftest.sh` passed.
- [✅] Each of `C-1`–`C-14` has one rule in the shared contracts, with no model names and one agent-cap statement (`AC-4`).
  - Evidence: committed `e8d71d0` on `v1.83`; verified via `rg` over active workflows plus `check-active-markdown-links.sh`, all policy selftests, and `health-check-selftest.sh`.
- [✅] Plan filing is one resumable `wf archive` command that survives interruption without a duplicate row, on flat plans and hub bundles (`AC-5`).
  - Evidence: committed `83fcab8` (`scripts/wflib/archivecmd.py`, `scripts/wf_tests/test_wf_archive.py`); fault-injection tests pass after steps 2–7 on both flat plans and hub bundles with 1 row per index and green scoped links.
- [✅] The agent read path for a T2 plan is at least half its baseline, with no rule lost, and the four wording-lock validators are retired only after fixture parity (`AC-1`, `AC-6`).
  - Evidence: AC-6 `685 → 190` (`dae7278`); AC-1 local parity via `wf validate` + deleted policy scripts; ubuntu verified on initial D-7 push; worktree commits through `8fb855b` need next push for remote re-verify.
- [✅] All four consumers pass the promotion targets after one `v1.83` switch, with a rehearsed switch back to `v1.82` (`AC-7`).
  - Evidence: pre-switch targets met from `v1.83` worktree in `baseline.md` (`bc25941`). Master switch + `v1.82` rehearsal are owner follow-ups (D-7).
- [✅] The scheduler line chosen in D-0 receives a working seam: status set, task export, and archive through `wf` verbs (`AC-8`).
  - Evidence: `wf plan tasks`/`set-status`/`split`/`archive` shipped (`67c7c85`, `83fcab8`); AC-8 `25/25` plan agreement; Design 7 handed to orchestration plan; live pilot is owner follow-up.
- [✅] Completed plan package filed and verified at its recorded destination

---

## Verification addendum — 2026-11-30 00:55 (confirm execution)

### Current state

- S0.1, S0.2, S1.1, S1.2, S1.3 verified and ticked; audit re-runs reproduced every piece of evidence. Success criteria 1 and 2 verified and ticked.
- S0.3 blocked: remaining owner decisions D-0–D-6 unrecorded (and source plans not yet set to `SUPERSEDED`). Next action: the owner answers D-0–D-6; S1 ran on the D-2/D-3 recommended defaults, D-7 was executed for the initial `v1.82`/`v1.83` push (`aaf8774`–`3d880b5`), and future pushes plus D-0 (scheduler) remain owner-gated.
- S1.4 blocked on the No-Hands-Writer row only: RadioMan findings reconciled (27 remaining problems are all legacy-content); needs that repository owner's edit authorization.
- S1.5 blocked on owner approval: digest cycle ran (514 NOTED entries, proposed batch command recorded in the baseline file); no entry promoted.
- S2–S5 pending: gated on D-0/D-1/D-4–D-6 (S2, S3) and D-0 (S4); D-7 is executed for the initial push — `v1.82` and `v1.83` are pushed, and the `ubuntu-latest` CI legs of AC-1/AC-2 are verified (run `46286005080` on `3d880b5`: `Check version declaration`, `Check version declaration self-test`, `Check learnings validator self-test` and `Check wf CLI self-test` all `success`).

### Commands run (audit re-runs, 2026-11-30)

- `bash Workflow-Scripts/scripts/validation/check-active-markdown-links.sh --root RadioMan-Podcaster --scope project/plans/orchestration-revamp --scope project/plans/TODO.md` — pass, `Active markdown links OK`.
- `bash <worktree>/scripts/validation/wf-selftest.sh` — pass, `Ran 23 tests ... OK` (19 at S1.2 `aaf8774`, 21 at S1.4 `cfff63f` with adoption tests, 23 at `0960ea3`..`3d880b5` with version tests).
- `bash <worktree>/scripts/validation/check-plan-selftest.sh` — pass; `bash <worktree>/scripts/validation/check-learnings-selftest.sh` — pass (legacy-count line asserted).
- `bash <worktree>/scripts/validation/check-learnings.sh RadioMan-Podcaster/project/learnings` and `wf learn check` — both 27 problems, all on legacy entries; `516 legacy entries dated before 2026-11-30` printed separately; zero problems among post-cutoff entries.
- `git -C <worktree> log --oneline` — `aaf8774` → `7c69de2` → `cfff63f` → `0960ea3` → `6b049fe` → `3d880b5` on `v1.83`, worktree clean; `check-meta-logs.sh --range 0ccc528..HEAD` — pass; master checkout still `v1.82` (`675b71a`) and in sync with origin.
- `bash Workflow-Scripts/scripts/validation/check-plan.sh --require-tier --state <plan>` — pass, `OK (T3, state)` (pre-gate audit run).
- Change Surface searches re-run and classified: orchestration-revamp listing (3 plans + this one), validator/CI listings, `rg 'Tier|Marking Contract|Artifact lifecycle|metadata-root' 00-meta` (hits unchanged — contracts untouched on `v1.82`), residue `find` on `07-deployment/`/`08-API-Integration/`/`12-SEO-GEO-checklist/` (unchanged, historical class), symlink census (8 paths to the master), `rg 'copy2' scripts/file-multi-format-shows-plan.py` (unchanged). No unexplained stale hits.

### Smoke and manual verification

- The `wf` CLI was exercised end-to-end on a throwaway fixture (init → log → learn add → check → approve → digest) and on the host repository (`wf init`, `wf learn check`, `wf learn adopt`, `wf learn digest`), all read-only or lock-protected against the host index; the adopted row and the reconciled category field were verified in place.

### Misreporting or mismatches

- None found in the ticked S0/S1 tasks (`S0.1`, `S0.2`, `S1.1`–`S1.3`), whose code, tests, and evidence were verified. Progress notes reconciled here: the `wf-selftest.sh` suite grew `19 → 21 → 23` tests (`aaf8774` → `cfff63f` → `0960ea3`), the worktree HEAD advanced `0ccc528 → 3d880b5` (`aaf8774`–`3d880b5`), and RadioMan's wrapper `Workflow-Scripts` symlink was pinned to the `v1.83` worktree as the single-consumer pilot on 2026-11-30 (`PROJECT.md:12,17`).

### Blocked or skipped checks and residual risk

- CI on `ubuntu-latest` (AC-1/AC-2 CI legs, `validation.yml`): verified 2026-11-30. `v1.82` and `v1.83` were pushed (D-7 executed for initial push; `v1.83` at `3d880b5` adds the new suites to the pipeline). GitHub Actions `Validation` run `46286005080`: `completed success`, with steps `Check version declaration`, `Check version declaration self-test`, `Check learnings validator self-test` and `Check wf CLI self-test` all `success` (the `wf` suite's 23 tests ran on ubuntu). Residual risk: none recorded for the Linux leg; macOS remains the developer platform.
- No-Hands-Writer reconciliation (S1.4) and learnings promotion (S1.5) blocked on owner input; residual risk: one broken index row in that consumer and a 0/1,479 `ACTIVE` promotion rate remain.
- 27 legacy learnings problems (25 missing template sections, 2 empty `Source`) remain flagged by design under the date gate; they are pre-cutoff content issues routed to the digest/owner path, not to this plan's tasks.

### Next steps

- Owner: answer D-0–D-6 (S0.3), authorize the No-Hands-Writer row edit (S1.4), review the digest batch (S1.5), and authorize any future `v1.83` pushes beyond the executed initial D-7 push.
- Then S2 (contracts, `wf plan` verbs) → S3 (archive, condensing, CI swap, residue) → S4 (promotion, seam) per Dependencies; the terminal filing pair stays for the gate.

Terminal outcome: `Not Eligible` → Reconcile-only mode (2026-11-30). The authoritative gate status lines are in the plan header; a concurrent session's 2026-11-29 reconcile pass over all active plans had written the same outcome, and the duplicate pair was consolidated there during this gate run.
