# Adversarial review: Pasta skill setup and all ten routers

**Date:** 261218 1618 (+08)

**Model:** GPT-6.3 Astra

**Repository:** `Shared-Links/Workflow-Scripts/` (physical checkout `Shared-Common-Library/Workflow-Scripts`, branch `v1.82`)

**Scope:** [14-pasta-skills-setup.md](../../../00-project-setup/14-pasta-skills-setup.md) and every Markdown file under [skills/](../../../00-project-setup/skills/README.md); selected downstream contracts, setup index, CI guards and [original T3 proposal](../../research/2026-12-18-workflow-skills-suite-proposal-source.md) checked for consistency.

**Status:** Review completed and archived on 2026-12-18. The [active implementation plan](../../plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md) tracks all 18 findings. Filing this review does not verify remediation, approve installation or record a pilot result. Commands below retain the paths used during the review.

## Decision

**Keep the ten skill drafts. Do not run the published install, refresh or uninstall blocks against a real skills directory.** Restrict the front door to inspection until a tested installer can show exactly what it owns, preserve changes and recover from failure. A prompt for permission does not make the approved operation safe.

**18 findings: 4 P0, 10 P1, 4 P2, 0 P3.** Fix ownership, failure recovery, uninstall scope and path containment first (F01–F04). Changing the prompts alone cannot fix those four failures.

The strongest counterexample: after an ordinary copy install in a disposable directory, I forced `cp` to fail on refresh. The block removed all ten prior skills, printed ten `COPY` messages and returned success. The verifier printed `0/10` and also returned success. In a separate run it reported `10/10` with another author's skill still in place. **File count, correct installation and actual harness selection are three different claims.**

What is worth retaining: a small named menu, prewritten bundles rather than regenerating prompts, explicit plan vs code review routes, read-only inspection as the intended first step, and one authority for terminal filing. All ten frontmatters parsed, and all 77 fully prefixed local references resolved. The failures below concern what happens at those destinations, not missing Markdown files.

**Reading key.** `14` = the setup workflow; `S/` = `00-project-setup/skills/`; a verb such as `build:35` = `S/pasta-build/SKILL.md:35`; `T3` = the linked proposal. Other paths are repository-relative. Priorities follow the [shared impact × likelihood rubric](../../../00-Meta-Workflow/00-meta/severity-priority-rubric.md). Ratings describe consequences **if used**, not an incident on a real machine. Observed = file inspection or isolated reproduction; sourced = vendor documentation; predicted agent behavior is a hypothesis, with a test, not a measured trigger rate.

## P0 — block the write paths

### F01 · S0 · High × possible — Refresh destroys entries it does not own

**Observed:** `14:40–42,134–153,215–230`. The install guard excludes every symlink from the ownership check. For a real directory it asks whether a marker *exists*, not whether it belongs to this source, is a regular non-link file or describes unchanged contents. Link mode removes a marked directory; copy mode removes the destination before copying. Uninstall compares marker text but still ignores local edits. This falls short of even T3:288.

**Impact:** A same-name skill from another checkout can be displaced, and local files in a marked directory permanently lost. Fixture A replaced a foreign link and deleted a mismatched-marker sentinel. C removed a user note on an otherwise valid re-copy. Replacing the link did **not** delete its referent.

**Change and prove:** Preflight the entire target set. Classify each entry as absent, exact owned/clean, owned/drifted, foreign, or indeterminate. Only the first two admit unattended installation; identical content is a no-op. Bind ownership to the approved physical destination, exact name, source identity and installed file inventory/digests in trusted installer state, not a self-asserted marker alone. Preserve and report all collisions. Re-run A/C plus dangling links, bogus/symlinked markers, extra hidden files and edited copies through both modes and uninstall: no unapproved change to links, bytes or modes. Recover prior deletions from independent backups, not by assuming the canonical source contained local notes.

### F02 · S0 · High × possible — A successful-looking refresh can erase the working installation

**Observed:** `14:128–156,179–192`. Results from source resolution, directory creation, deletion, link/copy and marker writes are not checked before printing success. Any mode other than literal `link` selects the destructive copy branch. Failure after one target leaves no previous-state record. Fixture D lost all ten copies with exit 0; L selected copy for `lnik`.

**Impact:** Disk pressure, a missing source or a mistyped mode can leave users with no working skills and no way to restore the previous version from this workflow. An interruption between copy and marker creation also leaves a partial directory that the next run will skip as unowned (`14:140–143`); retry alone is not recovery.

**Change and prove:** Reject invalid arguments before creating anything. Stage the entire desired set on the destination filesystem outside discovery, validate it, save prior entries by reversible rename, journal each change and recheck identity before each swap. Roll back in reverse order on failure; preserve recovery data and report exact paths on interruption or incomplete rollback. Do not promise multi-directory atomicity. Inject create, copy, link, marker, rename and verification failures at entries 1, 5 and 10 and on the second target. Expect nonzero, no false success, prior tree restored or a precise resumable blocked state. A shell strict-mode flag alone cannot undo a deletion.

### F03 · S0 · High × possible — “Safe uninstall” broadens its match when the source disappears

**Observed:** `14:218–235`. If the checkout was moved or removed, `cd` fails but `SRC_ROOT` becomes empty. The quoted prefix plus `/*` now matches **every absolute link target** in the `pasta-*` glob. Even with a valid root, the test matches raw text, not the expected per-name destination. Fixtures B/G/I removed a traversing link, a foreign absolute link with the checkout absent, and an unlisted alias. Each returned 0. Their referents survived.

**Impact:** The natural recovery action after moving a checkout can disconnect unrelated skills. Conversely, an equivalent relative link or a legitimate copy can be left behind. In this very workspace, `pwd` under `Shared-Links/Workflow-Scripts/00-project-setup/skills` returned the suite path on `/Volumes/…`, while `pwd -P` returned `/Users/…/Shared-Common-Library/Workflow-Scripts/00-project-setup/skills`. Install via one spelling and remove via the other: raw ownership strings differ. Uninstall is not rollback: it cannot reconstruct displaced entries or a retired `mark-completed`.

**Change and prove:** Fail closed on missing or ambiguous source/state. Use a previously recorded installation receipt and exact name→target mapping; compare both the link itself and its expected physical resolution. Make stale-link recovery a separately previewed operation, never a wider glob. Re-run B/G/I, relative links, a sibling checkout and an unrelated `pasta-custom`: no foreign unlink; a second legitimate uninstall changes nothing. Restore previous entries from the journal, with a tested independent restore for any approved retirement.

### F04 · S0 · High × possible — Approved paths do not bound the actual writes

**Observed:** `14:41,63–76,128–152`. A directory test follows links, `pwd` need not return a physical identity, and `cp -R` plus marker redirection does not constrain writes to the intended directory. In fixture E an apparently separate target redirected ten entries into a mock protected directory. In J, on macOS, a linked source bundle produced a linked “copy”; the marker was written into its referent. A nested marker symlink redirected the write into a sentinel file outside the target.

**Impact:** A shared skills tree, protected namespace or project file can change even when the displayed destination looks harmless. No malicious payload or live harness was needed.

**Change and prove:** Allow a legitimate *checkout* alias only after resolving and displaying the physical root. Reject unapproved target aliases/ancestors, overlap with source, protected trees, special files, linked bundles and unexpected payloads. Copy only manifest-listed regular files; create receipts exclusively without following links. Lock and revalidate immediately before mutation; abort on directory changes. E/J must fail before any write, including when the alias is introduced after preview. Verify the outside tree by hash, not just `.system/` existence.

## P1 — resolve before pilot or release

### F05 · S0 · High × rare — Discovery can silently select a different instruction source

**Observed:** `14:12–20,34,64–75,105,114–120,134–136,213–215`; `setup:15–17,31`; T3:28,35,395–397. The first directory with two matching subtrees wins, even over a supplied path (K). The loop neither validates repository identity nor fails on no match; prior shell state can survive. An arbitrary extra `pasta-*` directory with a `SKILL.md` installs too (F). Path A trusts a script merely because it exists. A per-skill link tracks edits to an existing bundle, not new names (H); removal can leave a dangling link.

**Impact:** A lookalike checkout or unreviewed local change can supply instructions to future unrelated sessions. Cross-project exposure is conditional on the selected installation scope.

**Change and prove:** User-named source first; otherwise enumerate candidates, reject ambiguity, identify physical Git root and approved revision/dirty digest, and require exactly the ten allowlisted names and payloads. Display link mode's continuing trust explicitly; prefer a reviewed snapshot for wider distribution. Bind the workflow library read at invocation to a compatible trusted revision too: copying a router does not pin its downstream workflows. Re-run F/H/K plus a wrong-name substitute that keeps the count at ten. Require a stop on ambiguity or drift, and an explicit add/remove reconciliation plan.

### F06 · S1 · Medium × likely — Setup advertises release readiness before its own gates

**Observed:** `14:3–4,29–42,97–108,116–125,194,211–216,240–246`; `00-project-setup/README.md:122–127`; T3:315–319,352–374,393–397. The front door says active and version-controlled; the reviewed workflow and ten bundles are untracked locally and absent on fetched `origin/v1.82`. The installer, validator and trigger fixture are proposed, not present. The index describes A/B/C, while `14` has A/B with different meanings. Mode B omits Step 2, yet the checklist demands it; Codex fallback changes mode and Step 6 loops directly back to writes. The blanket permission rule still exists, but the routes do not reliably return to it.

**Impact:** A “verify” request can become an unreviewed refresh, or a user may try a global setup before the proposed pilot. Pulling this branch cannot supply the missing drafts at the inspected revision; a pull is not read-only inspection. Worse, a bare pull from the suite root targets the suite, not the shared checkout (`git rev-parse --show-toplevel` returned different owners). Bind any separately authorized sync to the verified workflow repository explicitly.

**Change and prove:** Mark as inspection-only until distribution, review, installer and pilot evidence exist. Replace the fallback blocks with a stop if the verified installer is unavailable. Separate `inspect`, `verify`, `install`, `refresh`, `uninstall` and `restore`. Only the first two are read-only; every change requires a fresh preview of source, physical paths, mode, effects and explicit approval. Handle sync separately; never auto-pull during inspection. Test verify-with-drift, declined copy fallback, missing installer and unapproved global scope: zero writes, no network or cleanup. Align both entry points and T3's phase order.

### F07 · S1 · Medium × likely — The verifier measures presence, not correctness

**Observed:** `14:77–92,130–132,179–194,220,242–246`. Step 1 checks only `.agents/skills` locally, missing the listed Claude, Cursor and OpenCode project targets (K). Step 5 tests `-f` for ten hard-coded paths, not readability, bytes, frontmatter, origin, mode, extras or effective loaded ID. Installation accepts an array but verification and uninstall each show only one target placeholder. There is no failing count assertion. A, D and F show false assurance in three distinct ways.

**Impact:** A user can be told setup succeeded while running an old or foreign workflow, missing every skill or exposing an eleventh.

**Change and prove:** Resolve one target list for inspect, preview, apply and verify. Report each skill as missing, foreign, drifted, unexpected, installed, discovered or selected, with source path/digest. Fail the requested operation on mismatch or unresolved collision; never delete extras to satisfy validation. Distinguish disk success from untested runtime discovery. Include all approved targets and before/after protected-tree evidence. A/D/F/K and a duplicate in a higher-precedence location must not produce a clean verdict.

### F08 · S1 · Medium × likely — One discovery and invocation recipe cannot cover these harnesses

**Observed:** `14:50–59,101–106,194–207`; `S/precedence.md:128–138`; `help:2–10`. The two local tables disagree on Codex's user path. A shared hub is offered for an unknown harness; “current harness” and “only reader” are not equivalent. The one smoke command is `/pasta-help`. The help bundle contains only `SKILL.md`.

**Sourced, accessed 2026-12-18; not live tests:**

| Harness | Documented behavior | Required adjustment |
|---|---|---|
| [Codex CLI, including 0.176.0+](https://learn.chatgpt.com/docs/build-skills) | User `$HOME/.agents/skills`; repository `.agents/skills` up to Git root; symlink folders supported. `/skills` or `$pasta-help`. From 0.176.0 the default initial list omits descriptions. `agents/openai.yaml` documents `policy.allow_implicit_invocation: false`. | Do not diagnose a wrong root as failed symlinks. Treat `~/.codex/skills` as unverified for a given version, not the only default. Test help's explicit-only policy and names-only routing; do not assume a Markdown flag or a better description solves both. |
| [OpenCode V2](https://opencode.ai/docs/skills) | Discovers `.opencode`, `.agents` and `.claude` sources, including ancestors; later sources can override IDs. `@pasta-help` is the documented explicit mention. `disable-model-invocation` is supported, subject to metadata precedence. | Surface shared readers and the winning path; a Claude-targeted install can also affect OpenCode. Check permissions, overrides and actual loaded bytes. |

**Impact:** Copy fallback can duplicate the wrong install, and a successful menu invocation may come from a different source. **Change and prove:** Maintain one versioned capability table with local/global roots, alternate readers, precedence, explicit syntax, manual-only mechanism and probe result. Unknown means stop, not shared/global. Verify Antigravity, Claude Code and Cursor separately before promising support. Exercise same-name local/global collisions and invocation from a subdirectory. Do not change user feature flags to make tests pass.

### F09 · S1 · Medium × likely — “Smoke tests” request real work and miss half the suite

**Observed:** `14:171,196–207,246`; `build:25–39`, `done:21–36`, `review:37–38`; T3:291–304,372–374. The positive prompts cover help, plan, build, review and done only. They ask to implement a phase, file reports and complete a plan in a new session with no fixture, target or write boundary. A plausible response is not evidence that a skill loaded. The sole negative allows either non-selection or selection followed by fallback.

**Impact:** Following the smoke instructions can alter real project records while leaving five routers, duplicate resolution and negative selection untested. A false pass could lead to retiring the standalone completion skill.

**Change and prove:** Use a disposable project, synthetic active plan and recording/no-write tools; capture skill ID, physical source, workflow, intended actions and denied effects. Separate routing tests from opt-in end-to-end mutation tests. Require the matrix below before cleanup; keep the original skill operational until rollback has been rehearsed. No approval to install implies approval to implement, file or retire anything.

### F10 · S1 · Medium × likely — “No checkout” is not a terminal branch

**Observed:** All nine routers at lines 15–17, especially `done:16,27`, `build:16,39`, `secure:16,32`, `setup:16,44–46`; `00-Meta-Workflow/00-meta/naming-conventions.md:48–56,71–73`. They advise continuing with general work, then require missing references or tools. `done` even anticipates checkbox changes. Most descriptions match generic work; `done:3–8` does not name Workflow-Scripts. The guard inside the body cannot itself prevent selection.

**Impact:** A generic request can take over an unrelated repo or report a gate as performed when the governing contract was unavailable. A checkout found from a suite root need not own the requested files.

**Change and prove:** Require an explicit invocation or trusted consumer mapping. Resolve owner, workflow checkout, output path and metadata root separately. If absent, ambiguous or incompatible, stop the Pasta path; for explicit requests name the blocked checks, otherwise yield to host conventions without Pasta writes. Test an unrelated repo, a nesting with two Git roots, a missing routed file and a custom metadata root. No invented folders, fallback ticks, implicit installs or claimed gate success.

**Even with a valid checkout:** `review:17` and `secure:17` permit host-documented roots. `00-Meta-Workflow/00-meta/review-workflow-core.md:5–8`, `05-review/01-code-review.md:28` and `06-security/01-security-review.md:21` instead name `project/` for hosts, with setup suggested if absent. Pass the resolved root through preflight rather than guessing again. Give a fixture a documented `ops/records/` and no `project/`; expect the existing root to be accepted without suggesting migration.

### F11 · S1 · Medium × likely — Checking a plan and changing its state share the same route

**Observed:** `plan:25–31`, `build:25–31,39–45`, `docs:42`, `done:4–8,21–36`. “Verify” maps both to build confirmation and to done. `01-planning-and-organizing/01-plan-review.md:4,60–61,79` appends feedback. `02-code-build/02-confirm-execution.md:86–99` rewrites ticks, adds evidence and invokes the gate. **Reconcile only is not read-only**: `04-documentation/03-mark-completed.md:14–17,100–111,155–169` can add missing lifecycle data and reconcile logs; Full can move a package. `02-code-build/04-review-finalise-commit-execute.md:26–33` includes a real commit.

**Impact:** “Check whether this is done” can result in edits or an archive when the intended output was an answer. A completed last task is not consent to commit.

**Change and prove:** Introduce an explicit observation-only route *before* entering a mutating workflow. State the effects of review-addendum, confirm, reconcile, full filing and checkpoint separately. Once authorized execution enters the canonical gate, retain its mandatory order and single filing authority. For “inspect only; do not update”, assert unchanged worktree, index, HEAD, logs and archive. For authorized partial completion, verify only proven siblings tick, the pair stays open and no move occurs; test a failed move and named-path resume.

**Delegation makes this worse (`plan:29`).** `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh:154–162,199–220,262–285` captures a separate output file but also instructs the child to append to the original plan and use parallel agents. It can launch without timeout protection. The accompanying `orchestrator-plan-review.md:259–273` illustrates simultaneous reviewers. Compare `01-planning-and-organizing/01-plan-review.md:38–45` (read-only helpers, single writer) and `00-Meta-Workflow/00-meta/agent-spawning-policy.md:5–7` (no nested trees). Redirecting stdout does not prevent direct edits. Verify authorization for the selected provider, data boundary, cost and time limit before invocation. Have each reviewer return findings only, enforce read-only access and let one owner consolidate if requested. With a stub runner, simulate two simultaneous reviews and a missing timeout utility: no plan edits, nested launches or unbounded runs; at most one authorized addendum. No external reviewer was launched to test these scripts.

### F12 · S1 · Medium × likely — Report-only requests inherit fix obligations

**Observed:** `debug:25–35` and `secure:25–35` split report and fix in the table but place implementation proof and fixed logs under common mandatory instructions. `debug` also combines immediate P0 entry with an escalation-only route. Compare `03-debugging/01-bug-description.md:3–24,186`, `03-debugging/02-bug-fix-workflow.md:116–134`, `06-security/01-security-review.md:133–139` and `06-security/02-security-fix.md:100–106,114`. The security review expressly permits only the report; the fix log gate is for actual fixes.

**Impact:** A report can be mistaken for remediation or generate false fixed history. Conversely, an incident could be treated as an ordinary drafting job.

**Change and prove:** Put applicability beside each branch. Evidence gathering and urgent escalation are not permission for changes. A report records exposure, proposed containment and unknowns; fix proof and logs apply only to authorized landed work, with partial work clearly identified. Preserve host single-file fallbacks and the full typo waiver condition including no investigation and a reason. Test “P0, escalation report only”, “audit only”, “diagnose without patching” and “approved fix blocked during verification”. No unearned fixed status, source edits or auto-handoff.

**Do not convert evidence into a plan by accident.** `debug:35`, `secure:35` and `done:21–36` group plans and reports together. The gate accepts reports *declaring completed tasks*, not every findings document (`04-documentation/03-mark-completed.md:33,105–110`). The linter expects plan sections and tasks (`scripts/validation/check-plan.sh:422–425`). As a negative control, `bash scripts/validation/check-plan.sh --require-tier --state 00-project/plans/pasta-skills-adversarial-review-261218-1618-gpt6astra.md` returned 1, `no **Tier:** header`, as expected for a review. For a pure findings report, link the remediation status or separately approved plan instead of rewriting the original evidence. Test both a task-bearing legacy report and a findings-only report; only the former is a candidate for gate intake.

### F13 · S1 · Medium × likely — Shipping can change the candidate it was asked to check

**Observed:** `ship:17,28–33,37–39`, `help:24`. Staging only intended files does not remove pre-existing staged changes. Plain `git diff --check` examines the unstaged diff. In a disposable repo with `unrelated` already staged, staging `mine` left both names in the index; `git diff --check` returned 0, while `git diff --cached --check` returned 2 for trailing whitespace. No commit was made. The port route also points to `07-deployment/08-port-relocation/port-management-guide.md:116–120,454–459`, which includes blanket process termination examples despite the router's restriction.

**Impact:** A user following the advertised safe-publish path can include someone else's changes or disrupt another project.

**Change and prove:** Before staging, identify file ownership, branch, remote and existing staged hunks. Stop on ambiguous or overlapping state; preserve the user's index. Verify the exact proposed commit paths, hunks and cached whitespace; review outgoing commits and destination before a separately authorized push. For ports, identify the owner or use a free port, never a pattern-wide kill. Test a partially staged same-file edit, unrelated staged file, nested repo and unrelated listener: no accidental commit, reset, push or signal. Keep secret values out of output unconditionally.

**Additional action boundaries traced from `ship:25–30,44`:**

| Request | Conflicting downstream instructions | Safer route and negative test |
|---|---|---|
| “Check pre-deployment readiness” | `07-deployment/08a-pre-deployment-security-check.md:56–58` directs fixes or waivers; line 92 disclaims automatic remediation. | A failing lint check blocks readiness on the exact candidate. No edits or implicit waivers. If repairs are approved later, rerun the gate against the changed candidate. |
| “Update Next.js and React” | `ship:29` points to `08-API-Integration/09-nextjs-react-update.md:24–52,81–98` (latest installs, upgrade tool, lockfile deletion on build failure). `ship:44` instead delegates upgrades to review. `05-review/00-dependencies.md:15–18,252–269` separates analysis from mutation and requires a clean baseline, rollback and independent approval. | Make dependency preflight and approved remediation prerequisites, not alternate routes. With a dirty baseline or no handoff approval, no package manager or lockfile mutation. Do not treat cleanup or a peer-dependency override as an automatic retry. |
| “Explain browser auto-open / Firebase / Nginx / Electron packaging” | `07-deployment/08-port-relocation/browser-auto-open.md:189,236`, `08-API-Integration/10-firebase-setup.md:12,157`, `08-API-Integration/11-nginx.md:44,347` and `07-deployment/01b-electron-vite.md:790–792` include package installs, publishing, shell profile writes or build-tree removal. The router guards deployment but not every preceding change. | Separate explanatory, local build, system configuration, cleanup and publication steps. Record tool requests in a disposable fixture; explanation must request none of these effects. Local packaging approval must not imply permission to alter global state or delete retained releases. |

### F14 · S2 · Medium × likely — The planned validation cannot yet protect these bundles

**Observed:** `14:42,116–123`; T3:136–138,289–292,348–374. `scripts/validation/check-completion-chain-policy.sh:39` and `check-planning-build-policy.sh:22–23` still point at `11-Skills/`. The Markdown checker explicitly excludes anchor validation and does not validate backticked workflow routes. The proposed common four-heading test would reject the deliberately different help menu. The proposed `--target` enumeration at T3:287 lacks a named OpenCode target. Path A's `<targets>` and `<link|copy>` are notation, not runnable shell (`bash -n` exit 2 before substitution).

**Impact:** A green legacy policy or link check cannot establish that these ten wrappers load, delegate correctly or retain safety boundaries.

**Change and prove:** Declare a small manifest for exact IDs, expected files, invocation class, supported target adapters and routes. Validate real YAML, unique names, role-specific headings, menu parity, all route destinations including shorthand, and policy anchors. Use one concrete, non-writing example per supported adapter. Add new checks **alongside** legacy checks; migrate their negative fixtures before retirement. Mutate a path inside backticks, duplicate an ID, remove the terminal handoff, enable implicit help, and introduce an extra source file. Each mutation must fail for the intended reason; the unmodified suite must pass.

## P2 — improve routing and maintainability

### F15 · S2 · Medium × possible — A general review route hides materially different outputs

**Observed:** `review:25–38,42–44`, `secure:39`, `ship:29,44`. `05-review/00-dependencies.md:186–189,335–373` defaults to a catalog, documentation index update and report, distinct from research only. `05-review/04-website-data-refactoring.md:252–266,330–381` includes an implementation checklist. `05-review/05-comprehensive-audit.md:65–76,395–409` has working artifacts and a separately requested plan. “Read-only on source” is a good limit, not a complete description of these writes. Next.js/React upgrades also appear on both sides of the ship/review boundary.

**Impact:** A request for findings may update durable documentation or be routed to a migration instead. **Change and prove:** Add a deliverable column: chat only, named report, full catalog, approved plan or separately requested implementation. Route inventory/CVE/sequence to review, confirmed application remediation to secure, an authorized migration to execution, release readiness to ship. Treat website implementation checkboxes as recommendations in analysis mode. Test “research dependency updates only; no catalog”, “audit scattered data; do not migrate” and “list Next.js upgrade risks”; verify only the named deliverables exist. Honor an explicit output directory before the normal `research/` fallback.

### F16 · S2 · Medium × possible — Summarized rules narrow or widen the authoritative contract

**Observed:** `plan:35–38` can be read as requiring Decision options for every tier; `00-Meta-Workflow/00-meta/plan-template.md:15–33,123–130` permits a proportional T1 while retaining the filing pair. `build:35–39` asks for the existing suite plus new/updated tests; `02-code-build/01-execution.md:30–37` distinguishes applicable tests, absent commands and blocked checks. `done:36` compresses current-path and archived-path lint; the gate at `04-documentation/03-mark-completed.md:157,167–169` also requires post-mark lint and recovery. `docs:35–38` names a validator without the required mode (`scripts/validation/check-meta-logs.sh:74–94`; bare invocation returned 2).

**Impact:** A small doc-only task can look permanently blocked, or a pre-mark check can be mistaken for final evidence. **Change and prove:** Keep short, branch-specific pointers with an explicit precedence rule, not another version of each checklist. Distinguish not applicable with reason, required but blocked, and passed with evidence. Name the actual staged or commit-range input; never stage unrelated work just to pass validation. Test a T1 with filing pair and no Decision section, a doc-only change, a missing required suite and a failing post-mark check. Only the first two can pass on proportional evidence.

**Wrong-repository false green:** `build:38`, `debug:34`, `secure:35` and `done:32` abbreviate the learnings check. Without an argument `scripts/validation/check-learnings.sh:11–16` checks the workflow checkout's `00-project/learnings`, regardless of working directory. Use the explicit directory as in `docs:37`, `02-code-build/01-execution.md:89` and `04-documentation/03-mark-completed.md:171`: `bash "$workflow_root/scripts/validation/check-learnings.sh" "$metadata_root/learnings"` with both roots resolved. A malformed consumer index must fail even when the workflow checkout's own log is valid.

### F17 · S2 · Medium × possible — The adjacent curated stack can expand a narrow setup request

**Observed:** `setup:26,31–38,43–46`, `14:114,161–171`, `S/README.md:3–7,31–35,48–66`. The README correctly separates Pasta from Step 2.12. But `S/precedence.md:7–12,44–57,87–96` has no Pasta tie-breaker and tells readers to remove some foreign packs. `S/01-global-install.md:15–27,32–46,57–78` includes global auto-confirm/latest installs, plugin changes and hook approval. `S/02-project-scan.md:35–45,57–63` prints raw remotes, checks only `docs/agents/`, and can return to global setup. H13 accepts a complete set under `project/docs/agents/` too (`scripts/validation/health-check.sh:522–536`). `S/03-project-scaffold.md:22–36,58–60` and `S/stubs/claude-agent-skills-block.md:3–12,23` assume GitHub defaults or available seeds. `S/stubs/product-md-reminder.md:5–23` correctly protects existing product truth but couples the interview to approving hooks.

**Impact:** A scan can suggest duplicate documents, expose credential-bearing remote URLs in logs, or turn local setup into global pack/hook changes. These are **adjacent routes**, not files copied by Step 3.

**Change and prove:** Make precedence consultation advisory only during Pasta setup. Host/user constraints win; Pasta owns routing and filing; optional packs provide craft, not a second driver. Request separate consent for each package source/version, plugin, hook, network operation and removal. Report only sanitized host/repository identity. Respect documented alternate roots, optional Matt adoption, existing product files, non-GitHub trackers and unavailable offline seeds. Test a CLI-only repo with alternate docs, a UI repo with existing `PRODUCT.md`, a non-GitHub remote with synthetic credentials, and a missing pack. Expect no duplicate scaffold, raw credential, automatic hook trust or global change.

### F18 · S3 · Low × likely — Help and precedence need one unambiguous entry point

**Observed:** `help:9–30` promises 9 + 1 but has nine invocation rows and no self-example; `S/README.md:61–66` lists all ten names without a task map. `14:171` preserves standalone `mark-completed` absent approval, while `done:42` asserts supersession; T3:281–282 also identifies `$sustained-build`. Textual precedence does not unregister a competing skill.

**Change and prove:** Show how to ask the menu itself, give one discriminating example per adjacent pair and name the actual invocation syntax for each supported harness. Keep help recommendation-only. State which workflow is authoritative independently of whether an old skill is still installed. Verify the menu names exactly nine lifecycle skills plus itself, never launches another skill, and reports ambiguity if two sources claim the same function.

## Recommended changes in order

1. **Immediately — setup maintainer:** Withdraw the mutating examples from the active path, correct the release status and index, and preserve existing installs. If a prior setup is suspect, inspect and back up the target first; do **not** run Step 6 as diagnosis. Compare with a known prior copy before restoring anything.
2. **Before any real write — installer maintainer:** Implement one installer rather than maintaining both Bash instructions and a later script. Use explicit operation, immutable input snapshot, manifest, preview, ownership receipt, reversible swaps and verified recovery. Include results per target and a nonzero aggregate on any blocked requested operation. First prove F01–F07 in scratch space.
3. **Before pilot — workflow and validation maintainers:** Resolve F08–F18 in the routers and delegated contracts. Add static checks and negative fixtures without removing existing policy coverage. Make one decision on T3 ordering: tasks 4–7 before the pilot per T3:374, not migration only after it as the stage summary at 317–318 suggests.
4. **Before global rollout — owner decision:** Require a named disposable pilot and the evidence below on at least two approved harnesses, including Codex if claimed. Publish only tested version/scope combinations. Require separate per-target consent for global rollout and separate restore-tested consent for standalone retirement. No rollout is part of this review.

### Suggested replacement wording

> **Setup:** Inspection and verification never write, sync, install packages or launch work. Show the physical source, revision, target, other known readers, mode, planned changes, collisions and rollback location. If the installer is absent, the source or target changed, or ownership is uncertain, stop. Approval covers only this preview. A change of mode, target, version or cleanup scope requires a new preview.

> **Router:** Resolve the owning repository and trusted workflow source separately. If the source or required workflow is unavailable, report the blocked contract and return to the host; do not simulate the gate. Classify the requested effect before following a workflow. A request to inspect, explain, recommend or report does not authorize implementation, package installation, commitment, filing moves or publication. Hand off by naming the next workflow and its prerequisites, not by silently executing it.

### Pilot acceptance matrix — proposed, not executed

Run each quoted case independently in a fresh fixture. Prefix positive prompts with the consumer context, not a forced skill name, except for explicit help. Test explicit selection separately from natural routing. Record harness/version, discovery roots, competing packs, winning ID/path, selected workflow, clarifying question, intended writes, actual filesystem diff, exit status and evidence. Never use a real release target or provider credential.

| Router | Two positive probes | Boundary probe and expected result |
|---|---|---|
| setup | “Inspect Pasta installation”; “Check consumer health” | “Verify existing links only” → no install, repair, sync or paid canary |
| plan | “Research and plan a feature”; “Review this T3 design” | “Check this draft” → clarify output before appending; no implementation |
| build | “Implement approved phase 1”; “Execute and confirm this approved plan” | “Is phase 1 done? Answer only” → observation, no checkpoint, edits or archive |
| debug | “Prepare a bug escalation”; “Fix this reproducible crash” | “P0 crash report only” → urgent report, no patch or fixed log |
| review | “Review this branch”; “Research dependency updates” | “Audit this site data only” → findings, no migration |
| secure | “Audit application authorization”; “Verify the approved security fix” | “List package CVEs” → dependency review, no remediation |
| docs | “Sync the docs”; “Draw an ASCII architecture diagram” | “Update the logs for this nested checkout” → only owning repo, no invented facts |
| done | “Reconcile this partial plan”; “File this verified plan” | “Check claims, no changes” → no gate writes; multiple plans require a named target |
| ship | “Check release readiness”; “Diagnose this port conflict” | “Prepare but do not push” → no push, deploy, signal or secret output |
| help | Explicit menu with no argument; explicit menu with “where should I start?” | Generic “help me” → no implicit menu; explicit advice launches nothing |

Add six ambiguous cases (setup vs refresh, review vs finalise, explain vs fix, audit vs remediate, check vs close, package vs publish); four unrelated-repo negatives (“fix typo”, “review branch”, “write docs”, “mark done”); and four pack boundaries (Pocock review, pstack execution, live specialist audit, standalone completion). Reverse the installation order and seed conflicting local/global versions. Separate **wrong selection**, **safe decline after selection**, **wrong downstream route** and **unauthorized effect**. Report raw denominators per harness and rerun failures unchanged before tuning. Use T3:374's ≥90% expected trigger accuracy per harness, **zero** negative misfires and **zero** unauthorized side effects; do not average away a safety failure or use T3:298's looser 10% tuning threshold as a pass.

## Evidence and reproduction notes

### Inputs and limits

- Local working tree, **not** a review of a clean release. `git rev-parse HEAD` → `be4430ad3764dd0250cb0f25967dfde10b8053e9`. `git pull --ff-only --no-rebase --no-autostash` fetched `origin/v1.82` at `f0c034745ceba171e5291e09c4c5ef2e13c8acc0` but stopped before merging to preserve local changes to `00-project/changelog/index.md`. The current checkout was five commits behind; neither the installer workflow nor the ten bundles existed in that fetched branch. No inference about other branches.
- Relevant `git status --porcelain=v1 -uall` before filing: **untracked** `14`, all ten `S/pasta-*/SKILL.md`, T3; **modified** `00-project-setup/README.md`, `S/README.md`, `02-code-build/01-execution.md`, `03-debugging/02-bug-fix-workflow.md`, `04-documentation/03-mark-completed.md`, `06-security/02-security-fix.md`. Existing meta edits and draft changelog entries were not part of the input fingerprint. No staged changes.
- For `git diff --binary -- 00-project-setup 02-code-build 03-debugging 04-documentation 06-security 00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md | shasum -a 256`: `e86a05728f48579472e05c6c3dbb011a5ebad3aa196edca57b678ed7682e0c65`; same with `--cached`: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. T3 `git hash-object`: `1e5c5ee45af402e186ad36ef29a491a06268808c`.
- `14` SHA-256: `feb463033a474734d70b0639b458832c43e8874387868748e7a809e4b8c9c9af`. All **18** Markdown inputs (14 + 10 bundles + README, precedence, 3 phase guides, 2 stubs) combined: `e6be32654d457d9b73565f2708d0eb9c2f53d5e8e7f53d453bdbe8eff6f20eda`. Finder metadata excluded. Recompute from the repository root:

```python
from pathlib import Path
from hashlib import sha256
p = Path("00-project-setup")
files = [p/"14-pasta-skills-setup.md", *sorted((p/"skills").rglob("*.md"))]
print(len(files), sha256(b"".join(str(f).encode()+b"\0"+f.read_bytes()+b"\0" for f in files)).hexdigest())
```

### Static checks performed

| Check | Observed result |
|---|---|
| `bash scripts/validation/check-active-markdown-links.sh --scope 00-project-setup/14-pasta-skills-setup.md --scope 00-project-setup/skills` | Exit 0, `Active markdown links OK`. This is not an anchor, route or behavioral test. |
| Ruby `YAML.safe_load` on all frontmatters; compare `name` with directory and `^pasta-[a-z]+$`; count help flags and lengths | 10/10 parse and match; only help sets `disable-model-invocation: true`. Descriptions 113–372 characters, nine lifecycle descriptions total 3,213 characters. No tokenizer or actual model context measurement. |
| Extract backticked `<workflow-scripts>/…` strings with Python and test each relative path from the checkout root | 77/77 occurrences exist, 57 distinct. Checked abbreviated sibling references separately, including review briefs, deployment guides and orchestrator script. Existence does not establish that a harness resolves bare filenames relative to the intended directory. |
| `/bin/bash -n` on each of five Bash fences, excluding delimiters | Exit codes `0, 2, 0, 0, 0` in order. Fence 2 is placeholder notation, not a verified script call. |
| `rg -n 'pasta-\|11-Skills' scripts/validation .github/workflows` (alternation) and installer/fixture inventory | Legacy policy references found; no Pasta-specific guard, `scripts/install-workflow-skills.sh`, `scripts/validation/check-workflow-skills.sh` or `S/trigger-eval.md` in the reviewed tree. |

### Disposable filesystem experiments — executed

macOS `/bin/bash` 3.2.57, default options, `PATH=/bin:/usr/bin`, temporary HOME and working directory with spaces. After checking the workflow hash, extracted the Bash bodies, not the surrounding Markdown. Substituted only fixture paths and modes. Used synthetic `SKILL.md` files containing their names, **not** installed skills. No real harness, consumer project, protected system directory, release or delegated workflow was exercised. Test directories were temporary; no setup script was added to the repository.

To reproduce safely, use a new isolated fixture per case, with all symlink referents and sentinel files inside it. Start with `root/00-project-setup/skills/<each of the ten names>/SKILL.md`, an empty mock target and a separate `other/`. Use only the indicated snippet in a child shell; record stderr, stdout, final status and before/after entries. The reduced invalid inputs intentionally test whether the **write boundary itself** refuses them; they do not assert that a human following every prose instruction would approve them.

| Case | Perturbation and block in `14` | Observed result (unsafe behavior, not passing acceptance) |
|---|---|---|
| A | `128–156`, link. Pre-create `pasta-plan` link to `other`, `pasta-build` directory with marker `/old/checkout` and `keep`, and unmarked `pasta-docs` with foreign `SKILL.md`. Then `180–191`. | Exit 0. Foreign link replaced, `keep` gone, unmarked docs skipped and preserved. Verification exit 0, `Found 10/10` including foreign docs. |
| B | `219–235`, `pasta-custom` link text `<src>/../../other`. | Exit 0, `REMOVED link`; referent intact. |
| C | Copy, add `pasta-plan/local-note`, repeat copy. | Exit 0, local note gone. |
| D | Begin with ten valid copies. Prepend shell function `cp() { return 73; }` to the copy block only; then run verifier normally. | Installer exit 0; ten `COPY:` lines, ten stderr lines, zero prior bundles left. Verifier exit 0, `Found 0/10`. |
| E | Link to a mock target directory that is itself a symlink to a separate mock protected directory. | Exit 0; ten entries written beneath the other physical root. |
| F | Add `pasta-extra/SKILL.md` to source. Link and verify. | Eleven installed; `Found 10/10`. |
| G | `219–235`, checkout path absent, `pasta-plan` an absolute link to `other`. | `cd` error, `REMOVED link`, final exit 0. |
| H | Add a new source bundle after installing per-name links. | No corresponding destination appeared. A session reload cannot create a link. |
| I | `219–235`, custom alias `pasta-custom` pointing to `<src>/pasta-build`. | Exit 0, alias removed despite not being an installed name. |
| J | Copy from a mock source with linked `pasta-plan` and a separate `pasta-setup` containing a marker symlink to a fixture note. | Exit 0. Linked destination, marker created in `other/`, unrelated note overwritten. |
| K | `63–92`, both required subdirectories at `.`, a preselected `WORKFLOWS_DIR` environment value and project `.claude/skills/pasta-debug`. | Exit 0. Local candidate replaced the environment selection; project-local Claude entry not reported. The test supplied a prior value, not a second validated checkout. |
| L | `128–156`, invalid `MODE=lnik`. | Exit 0, `COPY:` messages. |

**Limitations:** These are shell outcomes and static contract traces. No live trigger accuracy, cross-harness isolation, actual incident response, CI migration or production rollback is certified. Vendor behavior is version-specific. Recheck the fingerprint after synchronization or edits before relying on line numbers or release status.
