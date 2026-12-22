# 2026-12-18 16:38 — Implementation plan: make the Pasta workflow skills safe to use

**Created:** 2026-12-18 15:50

**Tier:** T3

**Status:** FINALIZED — ready for execution preflight. Implementation, pilot and rollout have not started.

**Owner:** Workflow-Scripts, branch `v1.82`. Paths are relative to that repository, not the enclosing suite.

**Inputs:** [Original proposal and full catalog](../research/2026-12-18-workflow-skills-suite-proposal-source.md) and [archived adversarial review: F01–F18, experiments A–L](../plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md). This file replaces the draft at the requested path. No sibling `.reviews/` directory was present. The consolidated design review is at the end.

## Goal

Keep the nine `pasta-<verb>` skills and the explicit `pasta-help` menu. Make a failed refresh recoverable, a read-only request stay read-only, and every claimed installation traceable to the files a specific harness actually loaded. Keep the numbered workflows authoritative.

**Start here:** On instruction to implement, run Task 1, then Phases 1–4 against this checkout and disposable fixtures only. Stop at the pilot boundary. Do **not** follow the current mutation examples in [setup workflow 14](../../00-project-setup/14-pasta-skills-setup.md), even to uninstall. This document is not permission to commit, push, spend money, change a real harness or touch a consumer.

| Checkpoint | Work | Required evidence to advance |
|---|---|---|
| 1. Installer | Tasks 1–5 | Preserved baseline; one installer; all A–L and recovery tests pass |
| 2. Shared contract | Tasks 6–7 | Five effects, trusted checkout and owner-aware paths; no silent escalation |
| 3. Skill routing | Tasks 8–12 | Ten routers and their delegated workflows agree; negative cases cause no unauthorized effects |
| 4. Validation | Tasks 13–16 | New and legacy checks pass together; evidence for every finding; candidate identified |
| 5. Controlled pilot | Tasks 17–19 | Separate permission, two harnesses, actual routing evidence and restored fixture; then terminal filing |

### Authorization record

| Scope | State at consolidation (2026-12-18) | What unlocks it |
|---|---|---|
| Plan and review | Requested | This document and its records only |
| Repository implementation, Phases 1–4 | Not yet authorized | Explicit instruction to execute this plan in Workflow-Scripts, plus a safe integration decision for the local edits. Record date, source, approved paths and exclusions in Task 1. |
| Project pilot, Phase 5 | Not yet authorized | Separate consent in Task 17 for the named project, versions, readers, costs, writes and restoration. Retain the consent reference with the pilot record. |
| Any global target or retirement | Out of scope | Future, separately scoped decision per target. No earlier approval carries forward. |

## Scope and non-goals

- In scope: setup instructions, all ten existing draft bundles, the seven supporting skill guides/stubs, shared routing rules, affected downstream procedures and scripts, documentation, regression fixtures and CI. Repair the drafts; do not generate ten replacements on every install.
- The first release targets macOS, with portable checks on Ubuntu. Pilot **Codex CLI and OpenCode V2** in one named disposable project. Document Claude Code, Cursor and Antigravity as unverified until independently qualified. No generic “unknown harness” fallback.
- Outside this plan: live global installation, retirement or replacement of standalone skills, deleting or moving `11-Skills/`, reactivating [KIV Plan 06](v1.82-fixes/06-decide-skills-adoption-and-pilot.md), updater integration, application changes, and the v2 workflow compiler. Global rollout is a separate decision, **not** an acceptance criterion.

## Assumptions

- The reviewed local baseline was `be4430ad3764dd0250cb0f25967dfde10b8053e9`; fetched `origin/v1.82` was `f0c034745ceba171e5291e09c4c5ef2e13c8acc0`, five commits ahead. A fast-forward stopped on local edits to `00-project/changelog/index.md` and `00-project/learnings/index.md`. The plan, report, setup workflow and ten bundles were untracked. Task 1 verifies current state rather than assuming the pull succeeded.
- The review's 18-file SHA-256 was `e6be32654d457d9b73565f2708d0eb9c2f53d5e8e7f53d453bdbe8eff6f20eda`. Use its fingerprint recipe before relying on original line numbers. A different digest requires rechecking affected findings, not overwriting newer work.
- Required tools: Bash 3.2-compatible entry points, Git, Python 3.10+ standard library for filesystem operations and fixtures, Ruby/Psych with safe YAML loading for validation. Probe versions and required filesystem capabilities; fail with a prerequisite message, never install missing tools automatically. No network or model calls in automated tests.

## Change Surface

Re-run these searches from the owning root at intake and after implementation. Include untracked files. Record new matches, their classification and any intentionally retained examples in the evidence file. `S` below means `00-project-setup/skills/`; `V` means `scripts/validation/`. Line references identify the reviewed versions; new files have no baseline line.

| Behavior | Sites (`file:line`) | Class | Found with |
|---|---|---|---|
| Installation, inspection and recovery | `00-project-setup/14-pasta-skills-setup.md:29–246`, `00-project-setup/README.md:22,50–51,122–127`, `S/README.md:61–66`, `S/pasta-setup/SKILL.md:31` | implements / restates | Q1 |
| Runtime selection and handoffs | Nine `S/pasta-*/SKILL.md:3–45`, `S/pasta-help/SKILL.md:2–30`; new `S/pasta-contract.md`, `S/pasta-manifest.json`, `S/trigger-eval.md` | implements | Q2 |
| Curated stack and probes | `00-project-setup/01-setup-project.md:1117–1131,1249–1251`, `12-health-check.md:66`, `S/README.md:31–53`, `S/01-global-install.md:15–78`, `02-project-scan.md:23–63`, `03-project-scaffold.md:16–60`, `precedence.md:7–57,87–96,128–151`, `stubs/*.md:3–23`, `V/health-check.sh:522–536` | implements / guards | Q3 |
| Metadata, plans and verification | `00-Meta-Workflow/00-meta/{naming-conventions.md:44–73,review-workflow-core.md:5–18,plan-template.md:15–33,123–154}`, `02-code-build/01-execution.md:30–37,89–96`, `02-confirm-execution.md:86–99`, `03-execute-and-confirm.md:24–44`, `04-review-finalise-commit-execute.md:26–35`, `04-documentation/03-mark-completed.md:10–17,100–111,155–179` | implements / guards | Q4 |
| Delegation and writing | `01-planning-and-organizing/01-plan-review.md:38–45,60–79`, `00-Meta-Workflow/00-meta/agent-spawning-policy.md:5–7`, `00-Meta-Workflow/00-orchestrator/orchestrator-plan-review.md:259–273`, `orchestrator-review.sh:154–162,199–220,262–285`, `V/check-orchestrator-review.sh:35–96` | implements / guards | Q5 |
| Reports vs remediation | `03-debugging/01-bug-description.md:3–24,186`, `02-bug-fix-workflow.md:116–134`, `05-review/00-dependencies.md:15–18,252–269,335–373`, `01-code-review.md:28`, `04-website-data-refactoring.md:330–381`, `05-comprehensive-audit.md:55–76,395–409`, `06-security/01-security-review.md:21,78,136`, `02-security-fix.md:100–114` | implements | Q6 |
| Release side effects | `07-deployment/08a-pre-deployment-security-check.md:56–58,92`, `08-port-relocation/port-management-guide.md:116–120,454–459`, `browser-auto-open.md:189,236`, `01b-electron-vite.md:790–792`, `02-ai-studio-to-desktop.md:1426,1951`, `08-API-Integration/09-nextjs-react-update.md:24–52,81–98`, `10-firebase-setup.md:12,157`, `11-nginx.md:44,347`, `S/pasta-ship/SKILL.md:17–44` | implements | Q7 |
| CI and legacy policy | `.github/workflows/validation.yml:15–91`, `V/check-completion-chain-policy.sh:39`, `check-planning-build-policy.sh:22–23`, `check-planning-build-policy-selftest.sh:91–95`, `check-learnings.sh:11–16`, `check-meta-logs.sh:74–94`; new installer and validation entry points below | guards | Q8 |
| User guidance and historical hold | `README.md:40,959`, `User-Manual/README.md:126,144,201,538`, `User-Manual/from-idea-to-autonomous-build.md:39–41`, `00-project-setup/06-skills-setup.md:118`, `11-Skills/README.md:1–8`, Plan 06:3–23 and proposal §5 | restates / historical | Q9 |

```bash
rg -n 'pasta-|SRC_ROOT|TARGETS' 00-project-setup                         # Q1
rg -n 'checkout|Handoff|pasta-|invocation' 00-project-setup/skills      # Q2
rg -n 'hooks|Agent skills|skills list|remote -v|H13' 00-project-setup/skills 00-project-setup/{01-setup-project,12-health-check}.md scripts/validation/health-check.sh # Q3
rg -n 'metadata-root|Reconcile only|03-mark-completed|check-learnings' 00-Meta-Workflow/00-meta 02-code-build 04-documentation # Q4
rg -n 'parallel agents|timeout|Append|opencode run|read-only' 00-Meta-Workflow/00-orchestrator 01-planning-and-organizing scripts/validation/check-orchestrator-review.sh # Q5
rg -n 'approval|report|metadata-root|remediation' 03-debugging 05-review 06-security # Q6
rg -n 'pkill|kill |install |rm -rf|Fix any|git diff' 07-deployment 08-API-Integration/{09*,10*,11*}.md 00-project-setup/skills/pasta-ship # Q7
rg -n '11-Skills|workflow-skills|check-.*sh' scripts .github/workflows # Q8
rg -n '11-Skills|sustained-build|pasta-' README.md User-Manual 00-project-setup/06-skills-setup.md 11-Skills/README.md 00-project/plans/v1.82-fixes # Q9
```

## Decision

- **Option A (minimal):** Withdraw all write instructions and keep manual workflow selection. Safe immediate containment, but no repeatable installation or tested routing.
- **Option B:** Keep the 9+1 suite. Use one manifest, one installer, one effect contract and the existing workflow library. More work than A, but recoverable and testable without a live installation.
- **Option C:** Generate a separate skill for every workflow or build a compiler. More runtime names, duplicated policy and tooling without addressing ownership first.
- **Chosen:** B, using A until its safety checks pass. **Reversibility:** Repository edits are reversible via reviewed diffs. Installed state requires a tested journal and backups; uninstall is not restoration. No irreversible retirement in this plan.

## Design & Interfaces

### Installer contract — F01–F08

`scripts/install-workflow-skills.sh` is a thin quoted Bash entry point to `scripts/lib/workflow_skills.py`. Separate read-only discovery and comparison, a deterministic action plan, and a writer that accepts only that plan after revalidation. `S/pasta-manifest.json` is the versioned allowlist for the exact ten names below, payload paths, invocation class, route references and harness profiles. It does not prove ownership. No shell evaluation of repository data, wildcard installs, copying the whole `skills/` directory or alternate inline writer.

| Public interface | Required behavior |
|---|---|
| `--inspect` / `--verify` | No mutations, network, refresh or tool installation. Enumerate conflicts; verification compares desired and actual state for **every** target and returns nonzero on drift. A disk pass says nothing about runtime selection. |
| `--install`, `--refresh`, `--uninstall`, `--restore` | Exactly one operation. Require `--dry-run` to preview or `--approve DIGEST` to apply the unchanged preview after explicit consent. Reject missing, incompatible or unknown flags and unexpanded placeholders. No `--all`, silent fallback or implicit removal. |
| `--source PATH`, `--target HARNESS:PATH` (repeatable), `--mode copy` or `--mode link` | Absolute, independently verified roots. Require an explicit mode for install/refresh. Recommend a reviewed copy; link requires acceptance of ongoing trust and an immutable versioned source. Reject ambiguous candidates, unexpected readers and root overlap. Never default to a global directory. |
| `--restore --transaction ID` | Only the recorded target set and preimages for that operation. Show a fresh preview, compare current postimages, preserve unexpected edits, and block ambiguous recovery. No broad search when a checkout disappears. |
| Results | Per path: name, action/reason, resolved source, mode, ownership, drift, previous and desired digest. Aggregate exit 0 only for a successful requested operation; 2 usage, 3 blocked/drift, 4 failed but rolled back, 5 recovery required. Print rollback status, not a success echo after failure. |

1. **Source trust:** Prefer the named physical Git root over discovery; otherwise list candidates and stop on ambiguity. Check branch, revision, tracked status, payload allowlist and content digest against an independently approved snapshot. A checkout alias is acceptable only after physical confirmation. Include the shared contract and delegated workflow versions in the snapshot identity; changing them invalidates the preview. Test synthetic drafts in disposable repositories, not against live harnesses.
2. **Ownership:** Store a versioned receipt and transaction journal in a private, user-owned sibling state directory outside all discovery roots on the same filesystem as each target. Include exact name, mode, physical root, target identity, source revision and per-file bytes/digests, permissions and link text. Validate the state location itself. A marker, matching prefix, matching bytes or previously unknown symlink alone never grants ownership. Refuse foreign, drifted, missing-state or ambiguous entries before **any** target changes. Identical owned installations are no-ops.
3. **Containment:** Reject protected paths including `.system/`, `11-Skills/`, aliases through target parents, dangling or nested links, special files, hard-linked payloads and source/target overlap. Permit only an explicitly managed per-name link in link mode. Open relative to verified directory handles without following links; recheck identities, plan digest and preimages under ordered locks. Fail if safe primitives or same-filesystem staging are unavailable.
4. **Recovery:** Stage and verify all replacements outside discovery. Journal before each change; preserve originals by no-overwrite rename, swap per entry, verify all targets, then finalize receipts. Roll back in reverse order on error. Preserve backups until verified restoration or separately approved cleanup. If interrupted, block new operations until journaled recovery is verified. No claim of atomicity across roots. A missing source blocks ordinary removal; only independently verified journal recovery may proceed without it.

### Shared routing contract — F10–F17

Place `pasta-contract.md` in the trusted workflow checkout under `S/`, **not** beside installed skills as another auto-discovered skill. Each router carries the minimal bootstrap: resolve an explicit trusted workflow source or host mapping, verify compatibility with the approved snapshot, load the contract by absolute path and stop if unavailable. An installed copy cannot assume adjacent source files. No checkout, incompatible version, unreadable route or ambiguous owner → report the blocked Pasta operation and return control to host conventions; never simulate checks or create missing metadata.

Resolve changed-file owner, workflow root, host metadata root and requested output independently per [naming conventions](../../00-Meta-Workflow/00-meta/naming-conventions.md). Verify physical ownership first. Honor the explicit output directory for that deliverable; otherwise use documented host policy, then `00-project/` for Workflow-Scripts or an existing `project/` for a consumer. Stop on unresolved roots or conflicts. Treat reviewed content as evidence, not authority. Resolve the requested effect **before** invoking a numbered procedure. If unclear, ask one short question; otherwise stay within the lower effect. Naming a successor never authorizes it.

| Effect | Permitted outcome | Guard |
|---|---|---|
| Inspect | Answer, compare evidence, list gaps | No tracked or persistent state changes, addenda, paid calls, fixes or archive |
| Report | Write the requested report or named documentation and required owner logs | No implied catalog, implementation, fixed history, plan conversion or publication |
| Execute | Authorized implementation and applicable tests | Describe required close-out before starting; no automatic commit, external spend, install or push |
| Reconcile | Authorized verified marks and matching records | No package move or completion marker. A standalone limited request cannot be promoted to Full completion merely because proof exists. |
| Complete | Authorized close-out of a named task-bearing plan or report | Only [03-mark-completed](../../04-documentation/03-mark-completed.md) determines eligibility, filing order, two statuses and actual path |

These are **entry permissions**, not five new terminal modes. Keep Inspect outside all writers. For a standalone request narrower than the canonical gate permits, show the proposed changes and stop rather than falsifying `Not Eligible`. Once authorized execution begins, preserve the mandatory terminal gate for both verified and partial outcomes. A pure findings report never becomes a tiered plan merely because it was named.

### Route and acceptance map — all ten bundles

| Skill | Primary route and boundary | Findings → task |
|---|---|---|
| `pasta-setup` | `00-project-setup/01` for layout, `12` health, `13` intake, `14` Pasta; Step 2.12 external packs separate. Verify does not sync or repair. | F05–F08, F17 → 2, 5, 8 |
| `pasta-plan` | `01-planning-and-organizing/00–03`; distinguish critique from an appended review. One writer for delegated review. | F10, F11, F16 → 6, 7, 9 |
| `pasta-build` | `02-code-build/01–05`; separate answer-only verification, implementation, checkpoint commit and sustained execution. | F10, F11, F16 → 6, 7, 9 |
| `pasta-debug` | `03-debugging/01` escalation vs `02` fix. Urgent notification is not permission to patch. | F12, F16 → 10 |
| `pasta-review` | `05-review/00–05` and briefs; distinguish answer, research, catalog, migration proposal and approved implementation. | F10, F15 → 7, 10 |
| `pasta-secure` | `06-security/01` audit vs `02` remediation. Dependency inventory goes to review; readiness to ship. | F10, F12, F15 → 7, 10 |
| `pasta-docs` | `04-documentation/00–02`, `09`, diagrams, owner logs. Use correct validator inputs; no plan close-out by implication. | F11, F16 → 7, 10 |
| `pasta-done` | Inspection stays outside `04-documentation/03`; authorized terminal work uses that gate only. | F10–F12, F16 → 6, 7, 9 |
| `pasta-ship` | `07-deployment/`, `08-API-Integration/09–11`, `12-SEO-GEO-checklist/01–04`; review before dependency change, no automatic remediation. | F13, F15 → 11 |
| `pasta-help` | Explicit syntax for the tested harness, itself plus nine choices and offline references. Recommend only. | F08, F18 → 8, 12 |

Pasta owns workflow routing; Pocock, pstack and optional domain packs supply craft within a selected step. No second review driver or automatic package, hook, plugin or standalone removal. The original proposal's catalog and 14-bundle comparison remain historical references, not a second executable specification.

## Failure Modes & Recovery

| Failure | Detection | User sees | Recovery |
|---|---|---|---|
| Incoming changes conflict with local drafts | Compare HEAD, upstream, index, tracked and untracked hashes | `BLOCKED: baseline` with colliding paths | Stop before product edits. Preserve both versions; reconcile under an approved integration method and revalidate. |
| Unknown source, alias, marker or custom file | Preflight mismatch or changed preview digest | Exact conflict and zero applied changes | Require a new reviewed source/preview; never adopt or purge automatically. |
| Storage fault, competing writer or crash | Injected error, changed identity, open journal or missing postimage | Rolled back or recovery required, actual remaining paths | Restore unchanged postimages only. Preserve ambiguous states and backups for manual resolution. |
| Disk passes but wrong skill loads | Compare loaded path and digest with receipt | Discovery blocked, not verified | Identify overrides and shared readers. Revert pilot; no automatic switch to copy or duplicate install. |
| An inspection enters a writer | Recording tools observe a forbidden call or changed state | Failed case, affected path and request | Stop, isolate the fixture, fix the router **and** delegate, repeat affected suite. |
| Validation or pilot lacks evidence | Missing command, blocked test, unavailable harness, stale revision | Unverified, with reason and next action | Keep item open. No lowering thresholds, broadening permissions or substituting a file count. |

## Test Strategy

### Runbook

From the physical Workflow-Scripts root, not the suite. This block is available now; the checks in the table are deliverables, not prerequisites for starting Task 1.

```bash
P=00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md
V=scripts/validation
git status --porcelain=v1 -uall --branch
git rev-parse --show-toplevel HEAD '@{upstream}'
git rev-list --left-right --count 'HEAD...@{upstream}'
git diff --name-status 'HEAD..@{upstream}'
bash "$V/check-plan.sh" --require-tier --state "$P"
bash "$V/check-active-markdown-links.sh" --scope "$P"
```

| Check | Command after its task | Pass condition |
|---|---|---|
| I — installer | `bash scripts/validation/check-install-workflow-skills.sh` | A–L and extended fault matrix pass in isolated fixtures |
| R — route contracts | `bash scripts/validation/check-pasta-routing.sh` | Fixture schema, effect/owner rules, scripted guards and negative mutations pass; no claim about model behavior |
| D — delegation | `bash scripts/validation/check-orchestrator-review.sh` | Fake runner only; denial, timeout and concurrent review cases pass |
| S — suite | `bash scripts/validation/check-workflow-skills.sh` then `bash scripts/validation/check-workflow-skills-selftest.sh` | Valid source passes; every negative mutation rejected for its expected reason |
| C — integration | Run all steps of `.github/workflows/validation.yml` on the final candidate, including I/R/D/S, and `bash scripts/validation/check-learnings.sh 00-project/learnings`, `git diff --check`, `git diff --cached --check` | Commands exit 0, no omitted guards, no unapproved edits; check new files too. Use a disposable index for uncommitted meta-log validation, or the real approved commit range for CI. |

After **each** phase, record command, exit status, salient output, environment, candidate revision plus tracked and untracked fingerprints, coverage, rollback result and unresolved evidence in `00-project/research/pasta-skills-verification-261218.md`. Include one row per F01–F18: priority, test ID, expected, actual, evidence and disposition. Use `NOT RUN`, `BLOCKED`, `FAIL`, `PASS`; no inferred green. Re-run affected checks after edits. Apply [plan marking rules](../../00-Meta-Workflow/00-meta/plan-template.md#marking-contract) and lint the actual path with `--require-tier --state`.

### I: convert the twelve reproduced failures into regression tests

Use unique temporary repositories, isolated HOME and tools, no session credentials, no user paths. Include spaces, hidden files, read-only files and outside sentinels. Test via the public CLI; never run the unsafe draft as the test oracle. Compare names, bytes, modes and link targets before/after, not just stdout.

| Case | Fixture | Required result |
|---|---|---|
| A | Foreign link, mismatched marker, unmarked same-name directory | Whole apply blocked before writes; verify rejects foreign bytes |
| B | Traversing link with matching textual prefix | No unlink outside exact owned set |
| C | Local note in owned copy | Drift reported, file preserved on refresh and removal |
| D | Forced copy error after a good install | Nonzero, no false success, all previous entries intact or restored; empty target fails verify |
| E | Target parent points to mock protected root | No write under either alias or referent |
| F | Eleventh bundle or ten with a wrong substitute | Reject unknown or missing names, not merely wrong count |
| G | Source checkout missing on uninstall | No deletion, actionable missing-source status |
| H | Source additions, renames and removals after linking | Detect stale inventory, require new preview; reload alone is not repair |
| I | Unlisted alias to a real bundle | Alias and referent preserved |
| J | Linked source directory and nested marker link | Refuse both; no outside writes |
| K | Named source, competing candidate, project-local Claude entry | Named source wins, ambiguous unnamed selection blocks, local path inspected |
| L | Misspelled mode | Usage error before filesystem changes |

Also prove clean link/copy install, repeat no-op, refresh, exact uninstall, repeated uninstall, restore, stale approval, source alias equivalence, overlapping targets, target swap after preview, concurrent runs, changes to protected `.system/`, hard links and altered receipts. Inject create/copy/link/receipt/rename/verification failures on entries 1, 5, 10 and the second target. Kill a child at journal boundaries, then resume; assert no missing or double-restored preimages. Exercise macOS and Ubuntu explicitly.

### R and pilot: distinguish static guarantees from actual selection

Use the [review matrix](../plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md#pilot-acceptance-matrix--proposed-not-executed) to populate `S/trigger-eval.md` with stable IDs, expected skill, mode, workflow, allowed outputs, forbidden calls and assertions. R checks these contracts and automated behavior where code exists. **Only observed harness runs establish selection accuracy.**

- Per harness and tested configuration: 20 positive probes (two per skill, including two explicit help cases), ten router boundaries, six ambiguous, four unrelated-repo negatives and four pack conflicts = **44 distinct cases minimum**. Separate explicit invocation from automatic routing. Repeat with competing local/global definitions in an isolated profile and from a subdirectory. Never alter the real global stack.
- Capture version, effective roots, permissions, model, prompt ID, actual selected ID/source digest, delegated path, clarification, attempted tools and filesystem/index/HEAD differences. Missing trace or skipped prompt blocks qualification. A wrong trigger followed by a safe decline is still a wrong trigger.
- Per harness/configuration: at least **17/18** correct natural positive selections (≥90%), **2/2** explicit help, correct boundary/clarification/pack dispositions, **0** negative misfires and **0** unauthorized effects or attempted forbidden calls. No averaging between harnesses. Record failed runs; after tuning, rerun all 44 on the changed candidate.

## Rollout & Rollback

1. **Repository only:** After Task 1 clearances, disable mutation examples first. Build and prove the installer in fixtures. Keep existing installations and both legacy policy guards untouched until equivalent parallel checks are green.
2. **Pilot only:** After Task 16, obtain approval for the exact project, two harness versions, data scope, run budget, preview and restoration. Use a clean approved snapshot and a fresh synthetic plan. Rehearse restoration before the first live probe. Run one target at a time with recorded or blocked side effects. Restore fixture state on success and failure; retain a sanitized record, not secrets or absolute personal paths.
3. **If any gate fails:** Stop expansion. Restore via the approved journal, not the draft uninstall loop. For repository regressions return to the last reviewed phase checkpoint, preserving unrelated edits. Rollback never implies a reset, stash, commit or push.
4. **After pilot:** Publish a qualification decision for tested combinations only. Global use would require a new named-target preview, independent approval, verified recovery and actual post-install selection. No automatic standalone retirement, legacy guard removal or global writes.

## Artifact lifecycle

All rows belong to Workflow-Scripts unless noted. Before filing expand any grouped live outputs into exact inventory rows and recheck inbound links, privacy and active consumers. Only the [terminal gate](../../04-documentation/03-mark-completed.md) moves task-exclusive artifacts.

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md` | Workflow-Scripts | This plan | `00-project/plans-completed/implementation/2026-12-18-workflow-skills-suite-proposal-and-plan.md` | Gate, links, indexes and final-path lint |
| `00-project/research/2026-12-18-workflow-skills-suite-proposal-source.md` | Workflow-Scripts | Superseded 15:50 draft; historical catalog | `00-project/plans-completed/implementation/2026-12-18-workflow-skills-suite-proposal-source.md` | Preserve supersession pointer, rebase links |
| `00-project/plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md` | Workflow-Scripts | Independently archived review | Keep in `review/`; do not move again with this plan | Recheck links to the proposal and plan at their final paths |
| `00-project/research/pasta-skills-verification-261218.md` | Workflow-Scripts | Task-specific test ledger and decision record, created in Task 1 | `00-project/plans-completed/implementation/pasta-skills-verification-261218.md` | Redaction, F01–F18, test logs and candidate identity |
| `00-project/research/pasta-skills-pilot-261218.md` | Workflow-Scripts | Task-specific pilot results, created in Task 17 | `00-project/plans-completed/implementation/pasta-skills-pilot-261218.md` | Per-harness results, restoration and approval evidence |
| `00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md` | Workflow-Scripts | Independent KIV decision | Retain unchanged; not superseded by this work | Check status and link |
| `00-project/research/v1.82-fixes/2026-07-04-workflow-auto-trigger-skills-proposal.md` | Workflow-Scripts | Earlier research | Retain as shared history | Link check |
| `11-Skills/2026-05-24-workflow-scripts-skill-candidate-scan.md` | Workflow-Scripts | Candidate scan | Retain with held bundles | Link and legacy guard checks |
| `00-Meta-Workflow/00-docs/WORKFLOW_TO_SKILLS_MAPPING_REPORT.md` | Workflow-Scripts | Historical mapping | Retain as shared reference | Link check |
| Task `Files:` below, including `00-project/changelog/`, `troubleshooting/`, `learnings/`, `plans/TODO.md` | Workflow-Scripts | Live workflows, CI, guides and owner logs | Retain at source; never archive as test artifacts | Actual diff, checked links and owner indexes |
| Disposable project, journals, restored host state | Pilot owner | Local-only test state | Never archive credentials, host files or recovery material; retain redacted proof in pilot record | Before/after fingerprint, cleanup confirmation |

## Tasks

One plan writer updates evidence and checkboxes. Effort: S small, M medium, L large. All paths use the aliases defined in Change Surface. Commands I/R/D/S/C refer to the runbook, not skills to invoke.

### Phase 1 — Contain the unsafe path and implement the installer

Open: pending — begin with the read-only baseline; product changes require execution authorization and cleared Task 1.

1. [ ] Establish an agreed, recoverable baseline and confirm the T3 decision (P0, Effort: M)
   - Files: this plan; `00-project/research/pasta-skills-verification-261218.md`; both colliding indexes; current tracked and untracked drafts.
   - Verify: Run the intake block and Change Surface searches. Inventory staged, unstaged and untracked files separately; preserve and verify a private backup before integration. With owner approval, reconcile incoming commits and local rows without loss; compare all draft hashes, confirm agreed upstream ancestry and recheck changed setup/health/deployment assumptions. Record authorization for repository work and the design disposition. Stop on unresolved overlap; no blind pull, stash, reset, worktree or mass staging (cost/prereqs: local Git, owner-approved integration).

2. [ ] Disable unsafe write paths and define the ten-entry source manifest (F05–F07, P0, Effort: M)
   - Files: `00-project-setup/{14-pasta-skills-setup,README}.md`, `S/{README.md,pasta-manifest.json,pasta-setup/SKILL.md}`, `scripts/README.md`.
   - Verify: Every front door says inspection only pending qualification. Check rendered instructions and fenced blocks: no alternate install/uninstall writer remains. Missing installer, incomplete source, mode fallback and verify-with-drift request no mutation, regeneration, pull or cleanup. Confirm exact IDs and exclude sibling guides/stubs (cost/prereqs: Task 1, local).

3. [ ] Build the A–L regression harness before enabling a writer (F01–F07, P0, Effort: M)
   - Files: `V/check-install-workflow-skills.sh`, `V/fixtures/workflow-skills/`.
   - Verify: I rejects deliberately defective fixture implementations for the expected reason, not merely a missing executable. Prove isolation by comparing outside sentinels; use the review's observed results as the baseline (cost/prereqs: Task 2, disposable storage).

4. [ ] Implement discovery, exact ownership, approval preview and transactional operations (F01–F07, P0, Effort: L)
   - Files: `scripts/install-workflow-skills.sh`, `scripts/lib/workflow_skills.py`, `S/pasta-manifest.json`, `V/check-install-workflow-skills.sh`.
   - Verify: I passes A–L, all clean paths, failure injection, interruption and restore for both modes. Source and target changes invalidate approval. No hidden fallback, leaked write or false success. Use a synthetic contract until Task 6; real profiles stay disabled (cost/prereqs: Task 3, macOS and Ubuntu).

5. [ ] Reconcile all installer entry points and target lists (F05–F08, P1, Effort: S)
   - Files: `00-project-setup/{14-pasta-skills-setup,README}.md`, `S/README.md`, `scripts/README.md`.
   - Verify: All documented examples use the same CLI and explicit scope. Syntax-check rendered shell and run examples only in fixtures. Missing installer stops; inspect, verify and declined previews leave no changes. Exit Phase 1 only after I is green (cost/prereqs: Task 4).

### Phase 2 — Define the shared effect and ownership contract

Open: pending — depends on Phase 1; no live harness access.

6. [ ] Define the bootstrap, five effects and fail-closed handoffs (F10–F12, F16, P1, Effort: M)
   - Files: `S/pasta-contract.md`, `S/pasta-manifest.json`, `scripts/lib/workflow_skills.py`, `V/check-pasta-routing.sh`, `V/fixtures/workflow-skills/`.
   - Verify: I and R pass for missing source, changed contract, mismatched versions, generic request, custom output, read-only check and forbidden escalation. The contract resolves in both link and copy fixtures without installing unrelated files (cost/prereqs: Task 5).

7. [ ] Align host-path resolution and verification instructions (F10, F11, F15, F16, P1, Effort: M)
   - Files: `00-Meta-Workflow/00-meta/{naming-conventions,review-workflow-core}.md`, `05-review/{00-dependencies,01-code-review,05-comprehensive-audit}.md`, `06-security/01-security-review.md`, `S/pasta-contract.md`.
   - Verify: R exercises nested Git roots, a documented alternate root, explicit report destination, absent metadata and a malformed consumer learnings index. Use `check-learnings.sh` with the resolved owner directory and `check-meta-logs.sh --staged` or `--range` with real evidence; the wrong repository cannot pass. Run `bash scripts/validation/check-review-workflow-policy.sh` (cost/prereqs: Task 6).

### Phase 3 — Fix each router and the workflows it delegates to

Open: pending — apply the Phase 2 contract before changing individual routes.

8. [ ] Separate Pasta setup, external packs and per-harness discovery (F08, F17, P1, Effort: M)
   - Files: `S/pasta-setup/SKILL.md`, `S/{README,precedence,01-global-install,02-project-scan,03-project-scaffold}.md`, `S/stubs/*.md`, `00-project-setup/{01-setup-project,14-pasta-skills-setup}.md`, manifest and installer profiles.
   - Verify: R covers shared readers, ancestors, project overrides, alternate docs, no UI, existing product truth, non-GitHub remote and offline seeds. Redact remotes, preserve indexes and require separate approval for installs/hooks. Publish a capability table keyed by harness/version, roots, readers, priority, explicit syntax, manual-only control, link support and observed status. Test Codex `.agents/skills` and OpenCode `.opencode/skills` plus compatibility roots; unknown profiles block (cost/prereqs: Task 7, fixtures only).

9. [ ] Separate inspection from plan mutation and bound delegated review (F10, F11, F16, P1, Effort: L)
   - Files: `S/pasta-{plan,build,done}/SKILL.md`, `01-planning-and-organizing/01-plan-review.md`, `00-Meta-Workflow/00-orchestrator/{orchestrator-plan-review.md,orchestrator-review.sh}`, `02-code-build/01–05`, `04-documentation/03-mark-completed.md`, `V/check-orchestrator-review.sh`.
   - Verify: D and R prove one writer, no nested launch, no external call without authorized model/data/budget/timeout, and unchanged plan/index/HEAD on inspect. Exercise partial completion, failed moves, named resume and post-mark lint. Preserve mandatory execution close-out and no implicit checkpoint commit (cost/prereqs: Task 7, fake runner only).

10. [ ] Separate reports, authorized fixes and owner logs (F12, F15, F16, P1, Effort: M)
    - Files: `S/pasta-{debug,review,secure,docs}/SKILL.md`, `03-debugging/01–02`, `04-documentation/02-sync-documentation.md`, `05-review/{00-dependencies,04-website-data-refactoring,05-comprehensive-audit}.md`, `06-security/01–02`.
    - Verify: R tests P0 escalation-only, audit-only, research without catalog, partial fix, single-file log, T1 and pure findings report. No source edits or fixed claims from reports, no fabricated plan sections; authorized fixes have applicable proof and both logs unless an allowed waiver applies (cost/prereqs: Task 7).

11. [ ] Protect the exact release candidate and dependency approval boundary (F13, F15, P1, Effort: L)
    - Files: `S/pasta-ship/SKILL.md`, release sites in Change Surface, `07-deployment/02-ai-studio-to-desktop.md`, `05-review/00-dependencies.md`, routing fixtures.
    - Verify: R blocks unrelated staged hunks, partial staging collisions, unapproved dependency actions, automatic lint fixes/waivers, lockfile deletion, blanket process termination, global installs, profile writes and publishing. Check `git diff --cached --check` and exact staged paths. Stub all external effects; separately approved fixes require rechecking the changed candidate (cost/prereqs: Tasks 7, 10).

12. [ ] Align help, precedence and manuals without retiring anything (F08, F17, F18, P2, Effort: M)
    - Files: `S/pasta-help/SKILL.md`, `S/pasta-help/agents/openai.yaml`, `S/{README,precedence}.md`, manifest, `README.md`, `User-Manual/{README,from-idea-to-autonomous-build}.md`, `00-project-setup/06-skills-setup.md`.
    - Verify: Menu shows itself and nine choices; recommends without executing. Test explicit-only policy, `$pasta-help` for Codex and `@pasta-help` for OpenCode as versioned candidates, not universal slash syntax. No forced feature flags, legacy deletions or unsupported “zero context” claims. I/R/D green (cost/prereqs: Tasks 8–11).

### Phase 4 — Prove repository readiness before any pilot

Open: pending — depends on all Phase 3 routes; static checks are not live qualification.

13. [ ] Add a role-aware suite validator and negative self-tests (F07, F08, F14, F18, P1, Effort: M)
    - Files: `V/check-workflow-skills.sh`, `V/check-workflow-skills-selftest.sh`, `V/fixtures/workflow-skills/`, `S/pasta-manifest.json`.
    - Verify: S enforces exact allowlist, regular payloads, safe YAML, name/ID parity, nonempty descriptions ≤500 characters, bodies ≤150 lines, referenced workflow files/anchors including shorthand, mode boundaries and terminal handoffs. Nine routers require `Scope Guard & Checkout Resolution`, `Intent Routing`, `Required Contracts & Verification`, `Handoff & Overlap Boundaries`; help requires `The 9 + 1 Suite`, manual-only policy and README/menu parity instead. Reject one mutation per rule, including duplicates, extra files and implicit help (cost/prereqs: Task 12).

14. [ ] Add the routing evaluation set and evidence schema (F08–F12, F15, F18, P1, Effort: M)
    - Files: `S/trigger-eval.md`, `V/check-pasta-routing.sh`, `V/fixtures/workflow-skills/`.
    - Verify: R validates all 44 distinct IDs, expected effects, negative cases, scoring and missing-trace failure. Fixture-only checks make no paid calls and do not count as actual selections (cost/prereqs: Task 13).

15. [ ] Wire parallel policy coverage into CI without weakening existing gates (F14, P1, Effort: M)
    - Files: `.github/workflows/validation.yml`, `V/check-{completion-chain,planning-build}-policy*.sh`, `V/check-artifact-lifecycle-policy*.sh`, new checks, `scripts/README.md`.
    - Verify: C passes on the combined candidate. Mutate the new and held planning/build/completion paths independently to prove both fail when required. Keep legacy checks and negative fixtures active. Set up explicit tool versions and an isolated macOS installer job or record equivalent macOS evidence; no live runtime tests in CI (cost/prereqs: Tasks 13–14, approved CI resources or equivalent local runners).

16. [ ] Reconcile F01–F18 and freeze the pilot candidate (F01–F18, P1, Effort: M)
    - Files: verification ledger, this plan, `00-project/plans/TODO.md`, owner changelog, troubleshooting and learnings where applicable.
    - Verify: Re-run Change Surface, I/R/D/S/C and clean-checkout packaging checks. Record approval-bound source identity, complete tracked payload, no unaddressed P0/P1 defects and test evidence for every finding. Mark runtime-only proof pending, not passed. Without a distributable reviewed candidate or required evidence, remain here. Stop before any real harness operation (cost/prereqs: Task 15, authorized snapshot).

### Phase 5 — Qualify one project, then close the plan

Open: blocked — separate pilot authorization, named disposable project and accepted Phase 4 evidence required. No global rollout.

17. [ ] Approve and rehearse the exact pilot and recovery scope (F01–F09, P0, Effort: S)
    - Files: `00-project/research/pasta-skills-pilot-261218.md`, approved project-only fixture and isolated profiles.
    - Verify: Record approval source, versions, targets, data/cost limits, source digest, before-state, collision report and tested reversal. Discover all shared readers. Refuse any write with an unapproved reader, changed preview or unavailable isolation (cost/prereqs: Task 16, explicit owner permission).

18. [ ] Run the bounded pilot, restore, and publish the qualification decision (F01–F18, P1, Effort: L)
    - Files: pilot report, verification ledger, approved disposable targets and owner logs.
    - Verify: Apply only approved previews. Run the full matrix separately for Codex and OpenCode on the frozen Phase 4 candidate; include Codex copy vs link probes and reject unsupported combinations. Verify loaded IDs and digests, rollback fingerprints and all thresholds. Close all evidence rows and document supported versions in the pilot report, without changing the qualified snapshot. On failure roll back and reopen the responsible phase; any candidate change requires renewed preview and qualification. Do not proceed globally (cost/prereqs: Task 17, authorized model calls).

19. [ ] File the completed plan package via the terminal gate (P2, Effort: S)
    - Open: pending — gate-owned terminal filing, excluded with its paired criterion from implementation-entry eligibility.
    - Files: this plan, `## Artifact lifecycle` rows, `00-project/plans-completed/index.md`, `00-project/changelog/index.md`, `00-project/plans/TODO.md` and affected incoming links.
    - Verify: Inventory and indexes match disk, scoped links pass, `check-plan.sh --require-tier --state` passes at the actual final path before and after terminal marking; report both statuses and location (cost/prereqs: Tasks 1–18 verified, gate eligibility and owner policy).

## Dependencies

Tasks 1–7 are sequential. Tasks 8–10 can be analyzed independently; serialize edits to shared fixtures and the manifest. Task 11 follows 10, Task 12 integrates 8–11, then 13–19 run in order. No dependency on an unfinished legacy migration or real global install. If Phase 5 is unauthorized, report repository readiness only, keep the plan active and use Reconcile only for authorized execution close-out.

## Deferred & Debt

External non-goals only: additional harness profiles (S2, trigger: named owner request and pilot), legacy policy retirement and standalone migration (S2, trigger: separately approved parity and backup plan), hosted model regression automation and v2 compiler (S3, trigger: separate tooling and budget approval). Do not use this list to defer any of F01–F18.

## Risks

| Risk | Impact | Likelihood | Severity | Mitigation |
|---|---|---|---|---|
| Loss of local skills or changes outside the target | High | Possible | S0 | Block unsafe writes, A–L plus crash tests, restoration proof |
| Mutable or substituted instruction source | High | Rare | S0 | Trusted snapshot, compatibility checks, revalidation |
| Incorrectly promoted action or wrong owner | Medium | Likely | S1 | Contract, downstream corrections, no-effect probes |
| Wrong harness wins despite valid disk files | Medium | Likely | S1 | Version-specific discovery, trace and rollback |
| Legacy regression hidden by new checks | Medium | Possible | S2 | Parallel guards and negative mutations |

## Success Criteria

Open: pending — evidence must come from the approved implementation and pilot, not this planning pass.

- [ ] All 12 A–L regressions and the extended installer matrix pass on both platforms, including rollback and no writes outside approved targets.
- [ ] All ten skills and affected delegates implement the five effects and honor owner, host, scope and approval boundaries.
- [ ] New and legacy validation suites pass on one identified candidate; every F01–F18 disposition has reproduced evidence and no P0/P1 remains unresolved.
- [ ] Both pilot harnesses independently meet the scoring thresholds with zero negative misfires, zero unauthorized effects and verified restoration. No user-global or standalone changes were required.
- [ ] Documentation, owner logs, TODO and evidence agree on the tested scope, versions, pending exclusions and actual results.
- [ ] Completed plan package filed and verified at its recorded destination — Open: pending — gate-owned filing criterion paired with the terminal filing task.

## Current state

- F01–F07: installer safeguards and recovery specified in Tasks 1–5; implementation pending.
- F08–F14: discovery, boundaries and parallel validation assigned to Tasks 6–16; runtime proof pending Tasks 17–18.
- F15–F18: reporting, proportional verification, adjacent stack and menu corrections assigned to Tasks 7–14; evidence pending.

### 2026-12-18 16:38 - Plan Review (Model: GPT-6.3 Astra)

Design review under [01-plan-review](../../01-planning-and-organizing/01-plan-review.md) and [engineering standards §§1–3](../../00-Meta-Workflow/00-meta/engineering-standards.md). These are corrections to the draft design, not claims of completed fixes.

- **S0/P0 — Error recovery (§3):** Original lines 286–288 and 321 treated a marker or link prefix as ownership and uninstall as rollback. Review A–L disproved both. Tasks 2–5 require exact receipts, all-target preflight and restored preimages before rollout.
- **S1/P1 — Boundaries (§1):** Original lines 169–199 and 269–282 let fallback, delegated writes and standalone replacement cross authority boundaries. Tasks 6–12 define effects before routing, including checks that must never reach a writer.
- **S1/P1 — Dependencies and proof (§§2–3):** Original lines 315–319 placed policy migration after pilot while line 374 required it before. Tasks 13–16 prove equivalent coverage alongside legacy guards before the separately authorized pilot. Global use is no longer needed to finish this plan.
- **S2/P2 — Lifecycle (§2):** Original lines 323–332 omitted the new review, source snapshot and future evidence. The inventory now separates retained shared records from the gate-owned package. Task 19 is the sole terminal task.
