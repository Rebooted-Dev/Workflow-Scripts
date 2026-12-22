# Implementation Plan & Design Proposal: Workflow-Scripts Skill Suite (pasta-*)

**Created:** 2026-12-18 15:50
**Status:** Superseded by the [consolidated execution plan](../plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md). Historical design input only; do not execute these instructions, install skills or retire bundles from this document.
**Tier:** T3
**Owner repository:** Workflow-Scripts (branch `v1.82`)
**Prior art reassessed:** [`00-project/research/v1.82-fixes/2026-07-04-workflow-auto-trigger-skills-proposal.md`](../research/v1.82-fixes/2026-07-04-workflow-auto-trigger-skills-proposal.md) (incl. §14 Review Addendum), [`00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md`](../plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md), [`11-Skills/2026-05-24-workflow-scripts-skill-candidate-scan.md`](../../11-Skills/2026-05-24-workflow-scripts-skill-candidate-scan.md), [`00-Meta-Workflow/00-docs/WORKFLOW_TO_SKILLS_MAPPING_REPORT.md`](../../00-Meta-Workflow/00-docs/WORKFLOW_TO_SKILLS_MAPPING_REPORT.md)

## Goal

Replace the high-friction "recall workflow filename + drag-and-drop `Workflow-Scripts/<category>/<file>.md`" invocation model with a compact, collision-free, zero-memorization **`pasta-*` skill suite** — **9 model-invoked single-word lifecycle verb skills + 1 user-invoked zero-context-load menu skill (`pasta-help`)** — that covers 100% of active `Workflow-Scripts/` procedures while keeping the workflow `.md` files as the single source of truth.

## Scope and non-goals

**In scope:**
- Reassessing KIV Plan 06 (`06-decide-skills-adoption-and-pilot.md`) and the 14 held bundles in `11-Skills/` against the live `v1.82` repository and live machine skill directories.
- Designing a consistent, easy-to-remember `pasta-<single-word>` naming convention (`^pasta-[a-z]+$`) with zero collisions against installed global skills and harness slash commands.
- Mapping every active directory in `Workflow-Scripts/` (`00-project-setup/` through `12-SEO-GEO-checklist/`, `00-Meta-Workflow/00-orchestrator/`, and `User-Manual/`) into the 9 + 1 skill suite, with explicit boundary/exclusion rules for non-skill offline reference libraries.
- Defining the thin `SKILL.md` blueprint (progressive disclosure, scope guard, checkout resolution, intent-routing table, contract pointers, overlap boundaries).
- Specifying precedence and handoff rules alongside the adopted October 2026 curated global stack ([`00-project-setup/skills/precedence.md`](../../00-project-setup/skills/precedence.md)) and existing standalone skills (`mark-completed`, `$sustained-build`).
- Designing a static skill validator (`scripts/validation/check-workflow-skills.sh` + selftest), an empirical trigger evaluation fixture (`00-project-setup/skills/trigger-eval.md`), a safe opt-in multi-harness installer (`scripts/install-workflow-skills.sh` + selftest), CI policy guard migration from `11-Skills/`, and a single-project pilot before any global install.

**Non-goals:**
- Copying or rewriting authoritative workflow `.md` prose into skill bodies (`Workflow-Scripts/**/*.md` remain the single source of truth).
- Building the full Workflow-Scripts v2 `wf` CLI/compiler proposed in [`Drag-Free-v2/2026-07-06-workflow-system-v2-redesign-proposal.md`](../plans/Drag-Free-v2/2026-07-06-workflow-system-v2-redesign-proposal.md).
- Absorbing the 6 app-specific held bundles from `11-Skills/` (`live-bot-launch-verification`, `webhook-bot-hardening-reviewer`, `export-render-parity-debugger`, `prompt-quality-auditor`, `provider-capability-verification`, `provider-plumbing-auditor`) into generic workflow skills.
- Converting offline SDK/API reference libraries (`08-API-Integration/01-genkit/`, `08-API-Integration/02-AI-SDK/`, `08-API-Integration/03-higgsfield-mcp/`, `10-technical-docs/Gemini/`) into always-loaded skills.
- Writing to `~/.agents/`, `~/.claude/`, `~/.gemini/`, `~/.codex/`, or `~/.cursor/`, modifying `11-Skills/`, or changing existing lifecycle workflows (`01-planning-and-organizing/`–`07-deployment/`) during this proposal pass (10 `00-project-setup/skills/pasta-*/SKILL.md` bundles and `00-project-setup/14-pasta-skills-setup.md` were pre-rendered on 2026-12-18 per user direction; CI migration and pilot/global installation await design review and approval).

## Assumptions

- **Multi-harness macOS developer environment** (confirmed 2026-12-18 by directory inspection): skills are discovered across `~/.agents/skills/` (58 entries), `~/.gemini/config/skills/` (65 entries), `~/.claude/skills/` (75 entries), `~/.codex/skills/` (41 entries including `.system/`), and `~/.cursor/skills/` (20 entries).
- **Codex symlink vs. copy discovery** (confirm by: disposable pilot probe before Phase 4 default): `~/.codex/skills/` currently contains mostly real directories plus a protected `.system/` folder and two symlinks (`resolve-sermon-editing`, `sermon-slide-generation`). The installer must verify empirically whether Codex loads symlinked `pasta-*` skills cleanly or requires `--mode copy` for Codex.
- **`disable-model-invocation: true` portability** (confirm by: checking harness frontmatter behavior during the Phase 4 pilot): harnesses that honor `disable-model-invocation: true` (per [`SKILL-MECHANICS.md`](file:///Users/jessesng/.gemini/config/skills/writing-for-agents/SKILL-MECHANICS.md)) exclude `pasta-help` from always-loaded context; for harnesses that ignore the flag, keeping `pasta-help`'s `description` ultra-short (~25 tokens) bounds fallback cost.
- **KIV Plan 06 reactivation gate**: the user's 2026-12-18 request to study `Workflow-Scripts` and file a skill-suite proposal authorizes this planning/reassessment artifact; actual skill creation, CI guard changes, and any pilot/global installation remain gated on T3 design review (`01-plan-review.md`) and explicit user approval.

## Change Surface

| Behavior | Sites (`file:line`) | Class | Found with |
|---|---|---|---|
| New canonical `pasta-*` skill suite, cheat-sheet, and trigger eval | `00-project-setup/skills/pasta-*/SKILL.md`, `00-project-setup/skills/README.md`, `00-project-setup/skills/trigger-eval.md` (proposed) | implements | `pre-rendered 10 `SKILL.md` bundles in `00-project-setup/skills/` on 2026-12-18; `trigger-eval.md` pending |
| Installer & validator scripts | `scripts/install-workflow-skills.sh`, `scripts/validation/check-workflow-skills.sh`, `scripts/validation/check-workflow-skills-selftest.sh`, `scripts/validation/check-install-workflow-skills.sh` (proposed), `.github/workflows/validation.yml:1-69` | implements / guards | `cat .github/workflows/validation.yml` |
| Existing CI policy guards coupled to `11-Skills/` | `scripts/validation/check-completion-chain-policy.sh:39`, `scripts/validation/check-planning-build-policy.sh:22-23`, `scripts/validation/check-planning-build-policy-selftest.sh:91-95` | guards | `grep -rn "11-Skills" scripts/validation/ .github/` |
| Repo & manual documentation of `11-Skills/` hold | `README.md:40`, `README.md:959`, `User-Manual/README.md:126`, `User-Manual/README.md:144`, `User-Manual/README.md:201`, `User-Manual/README.md:538`, `00-project-setup/06-skills-setup.md:118`, `11-Skills/README.md:1-8` | restates | `grep -rn "11-Skills" README.md User-Manual/ 00-project-setup/ 11-Skills/` |
| Standalone `$sustained-build` skill shortcut doc | `User-Manual/from-idea-to-autonomous-build.md:39-41` | restates | `grep -rn "sustained-build" User-Manual/ 02-code-build/` |
| Adopted global curated skills stack & precedence | `00-project-setup/skills/precedence.md:1-151`, `00-project-setup/skills/README.md:1-59`, `00-project-setup/01-setup-project.md:1117-1255` | implements | `find 00-project-setup/skills -maxdepth 2` |
| Reusable harness setup workflow for `pasta-*` | `00-project-setup/14-pasta-skills-setup.md`, `00-project-setup/README.md` | implements / restates | authored companion setup workflow |
| Prior KIV plan, candidate scan, and skill proposals | `00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md:1-72`, `00-project/plans/v1.82-fixes/00-meta-v1-82-fixes-roadmap.md:63`, `00-project/research/v1.82-fixes/2026-07-04-workflow-auto-trigger-skills-proposal.md:1-471`, `11-Skills/2026-05-24-workflow-scripts-skill-candidate-scan.md:1-377`, `00-Meta-Workflow/00-docs/WORKFLOW_TO_SKILLS_MAPPING_REPORT.md:1-319` | historical | `grep -rn "11-Skills" 00-project/plans/v1.82-fixes/` |
| Live global skill namespace & standalone `mark-completed` | `~/.gemini/config/skills/mark-completed/SKILL.md` plus `~/.agents/skills`, `~/.gemini/config/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills` | guards | `ls -1 ~/.agents/skills ~/.gemini/config/skills ~/.claude/skills ~/.codex/skills ~/.cursor/skills` |

## Decision

- **Option A (minimal):** Keep workflows as manual drag-and-drop markdown files, or un-hold and install the 14 existing `11-Skills/` bundles as-is after rewriting their `description` fields. *Pros:* smallest initial diff. *Cons:* inconsistent 3–4 word names (`workflow-plan-review-finalize`, `filed-code-review-to-remediation`), mixes 6 app-specific skills (chatbot, export parity, AI provider plumbing) with generic workflows, leaves Oct–Nov 2026 workflows (`12-health-check.md`, `13-guided-project-intake.md`, `05-sustained-autonomous-execution.md`, `04-review-finalise-commit-execute.md`, `11-agent-learnings.md`) unwrapped, and creates namespace/trigger overlap with the Oct 2026 Matt Pocock + pstack + Impeccable stack.
- **Option B (recommended — `pasta-<single-word>` lifecycle verb suite in `00-project-setup/skills/`):** Pre-render **9 model-invoked single-word lifecycle verb skills + 1 user-invoked zero-context-load menu (`pasta-help`)** under `00-project-setup/skills/` (`00-project-setup/skills/pasta-<verb>/SKILL.md`), keeping `Workflow-Scripts/**/*.md` as the sole authoritative procedure via thin intent-routing tables, paired with `00-project-setup/skills/README.md`, `00-project-setup/skills/trigger-eval.md`, `scripts/validation/check-workflow-skills.sh`, and an opt-in `scripts/install-workflow-skills.sh` piloted in one repo before any global rollout. *Pros:* ~650-token total context budget (vs. ~3,500+ for 32 skills), zero memorization via `pasta-` autocomplete + `pasta-help`, zero word-order guesswork, 100% coverage of active workflows, zero collisions with existing global skills, clean coexistence with Pocock/pstack/Impeccable. *Cons:* requires migrating two CI scripts off `11-Skills/` and updating `README.md` / `User-Manual/`.
- **Option C (one skill per workflow file + auto-trigger `wf-router`, or full v2 `wf` CLI/compiler):** Create ~32 granular skills or build the full v2 platform (`Drag-Free-v2`). *Pros:* 1:1 file mapping. *Cons:* excessive always-loaded context tax, severe trigger overlap collisions across near-duplicate descriptions, unworkable priority-based `wf-router` assumption (already refuted in `2026-07-04` §14.4), and disproportionate engineering scope.
- **Chosen:** **Option B (`pasta-<single-word>` suite in `00-project-setup/skills/`)**. **Reversibility:** cheap — `pasta-*` subdirs are additive and self-contained, workflow `.md` prose is untouched, `11-Skills/` stays intact until CI guards migrate in Phase 3, and `install-workflow-skills.sh --uninstall` cleanly removes only owned symlinks/copied markers.

## Design & Interfaces

### 1. Naming Convention & Cognitive-Load Architecture

**Canonical naming rule:** `pasta-<verb>` matching `^pasta-[a-z]+$` — a fixed namespace prefix (`pasta-`) followed by **one lowercase everyday English word** (4–6 characters).

Why this minimizes cognitive load without sacrificing precision:
1. **Autocomplete-as-memory:** Typing `/pasta-` or `$pasta-` in any agent CLI surfaces the entire 10-skill suite in one short list. The user never needs to recall directory numbers (`00-` through `12-`) or multi-word slugs.
2. **Zero word-order guesswork:** Multi-word names force users to remember `plan-review` vs `review-plan`, `bug-fix` vs `fix-bug`, or `docs-sync` vs `sync-docs`. Single-word suffixes eliminate ordering ambiguity completely.
3. **Story-shaped mental model:** The 9 active skills map directly onto the natural software lifecycle sentence, plus 1 safety-net menu:
   - **Core spine:** `pasta-setup` → `pasta-plan` → `pasta-build` → `pasta-done`
   - **Specialists:** `pasta-debug` · `pasta-review` · `pasta-secure` · `pasta-docs` · `pasta-ship`
   - **Zero-memorization cheat-sheet:** `pasta-help` (user-invoked only)
4. **Collision-free namespace:** Verified on 2026-12-18 against all installed skills in `~/.agents/skills`, `~/.gemini/config/skills`, `~/.claude/skills`, `~/.codex/skills`, and `~/.cursor/skills`. Existing tools already claim bare verbs (`research`, `implement`, `code-review`, `diagnosing-bugs`, `security-audit`, `seo`, `mark-completed`, `perfect-docs`, `tdd`, `grilling`, `token-efficiency`) and harnesses reserve `/plan`, `/goal`, `/review-work`, `/commit`. The `pasta-` prefix guarantees zero name collisions across all harnesses.

~~~~text
  [pasta-setup] ──▶ [pasta-plan] ──▶ [pasta-build] ──▶ [pasta-done] (terminal gate)
                         ▲                 │                 ▲
                         │                 ▼                 │
                   [pasta-debug]     [pasta-review]     [pasta-docs]
                         │           [pasta-secure]          │
                         └─────────────────┴─────────────────┴──▶ [pasta-ship]

  Stuck or unsure which workflow applies? Run `/pasta-help` (zero context load).
~~~~

### 2. Complete 9 + 1 Skill Catalog

#### Design rationale vs. the 2026-07-04 §14 proposal
The July 2026 review addendum recommended 8 verb skills (`wf-plan`, `wf-execute`, `wf-review`, `wf-debug`, `wf-secure`, `wf-document`, `wf-bootstrap`, `wf-ship`). Re-studying the live `v1.82` repository (which added `04-review-finalise-commit-execute.md`, `05-sustained-autonomous-execution.md`, `12-health-check.md`, `13-guided-project-intake.md`, and the terminal-gate `03-mark-completed.md` contract in Oct–Nov 2026) leads to **three sharper cognitive-load upgrades**:
1. **Use everyday short words over jargon:** `pasta-setup` (not `wf-bootstrap`), `pasta-build` (not `wf-execute`), `pasta-docs` (not `wf-document`).
2. **Split `pasta-done` from `pasta-docs`:** `04-documentation/03-mark-completed.md` is the **sole plan-level terminal authority** (`Implementation verification`, `Package filing`, `check-plan.sh --state`, `plans-completed/` archival, `TODO.md` reconciliation) — completely distinct from writing/syncing `docs/`. Giving it `pasta-done` prevents agents from skipping the terminal gate during documentation updates and gives a clean successor to the standalone `~/.gemini/config/skills/mark-completed` skill.
3. **Add user-invoked `pasta-help` (`disable-model-invocation: true`):** per `writing-for-agents/SKILL-MECHANICS.md`, a human-invoked router/cheat-sheet spends zero permanent context load while eliminating any need to memorize the 9 skills or non-skill reference paths.

#### Quick-reference catalog

| Skill | Invoked by | Mental hook | Everyday user prompts | Do NOT use for (negative boundary) | Canonical Workflow-Scripts targets |
|---|---|---|---|---|---|
| **`pasta-setup`** | Model + User | *"Set up, intake, or check a project"* | "set up this repo", "guided intake for my idea", "health check", "sync workflow-scripts", "update repo map", "setup MCP/skills/learnings" | Feature planning (`pasta-plan`), writing product docs (`pasta-docs`) | `00-project-setup/13-guided-project-intake.md`, `01-setup-project.md`, `07-migrate-project-structure.md`, `12-health-check.md`, `04-track-repos-and-agent-map.md`, `11-agent-learnings.md`, `03-sync-workflow-scripts.md`, `02-optimize-workflow-scripts.md`, `05-mcp-and-config-setup.md`, `06-skills-setup.md`, `skills/*`, `09-seo-skill-setup.md`, `10-claude-cache-statusline.md` |
| **`pasta-plan`** | Model + User | *"Research, review, or finalise a plan"* | "research and plan X", "review this plan", "finalise the plan", "run delegated/multi-model plan review" | Implementing code (`pasta-build`), verifying/closing a finished plan (`pasta-done`) | `01-planning-and-organizing/00-research-and-plan.md`, `01-plan-review.md`, `02-finalise-plan.md`, `03-plan-review-and-finalise.md`; `00-Meta-Workflow/00-orchestrator/orchestrator-plan-review.md` (`orchestrator-review.sh`); `00-Meta-Workflow/00-meta/plan-template.md` |
| **`pasta-build`** | Model + User | *"Implement and confirm a plan"* | "implement this plan", "execute Phase 2", "execute and confirm", "review, finalise, commit, and execute", "sustained autonomous build" | Drafting/reviewing a plan from scratch (`pasta-plan`), standalone terminal close-out (`pasta-done`) | `02-code-build/01-execution.md`, `02-confirm-execution.md`, `03-execute-and-confirm.md`, `04-review-finalise-commit-execute.md`, `05-sustained-autonomous-execution.md` (absorbs `$sustained-build`) |
| **`pasta-debug`** | Model + User | *"Investigate and fix a bug"* | "debug this bug", "why is X failing", "triage error logs", "write a bug description report" | Security vulnerabilities (`pasta-secure`), routine pre-merge review (`pasta-review`) | `03-debugging/02-bug-fix-workflow.md` (default entry), `01-bug-description.md` (escalation/persistent bugs; preserves P0/S0 immediate containment rule) |
| **`pasta-review`** | Model + User | *"Review code, deps, perf, or whole repo"* | "code review", "review dependencies", "find performance bottlenecks", "refactoring candidates", "comprehensive repo audit" | Reviewing a plan file (`pasta-plan`), dedicated security audit (`pasta-secure`) | `05-review/01-code-review.md`, `00-dependencies.md`, `briefs/dependency-security-scan.md`, `02-code-optimization.md`, `03-code-refactoring.md`, `briefs/identify-refactor-candidates.md`, `04-website-data-refactoring.md`, `05-comprehensive-audit.md` |
| **`pasta-secure`** | Model + User | *"Security audit or vulnerability fix"* | "security review", "audit auth/secrets/injection", "fix security vulnerabilities" | Package dependency inventory/upgrades (`pasta-review`), non-security bugs (`pasta-debug`) | `06-security/01-security-review.md`, `06-security/02-security-fix.md` (cross-routes dependency inventory/CVEs to `05-review/00-dependencies.md` per `06-security/README.md`) |
| **`pasta-docs`** | Model + User | *"Create/sync docs and update logs"* | "create project docs", "sync docs with code", "update the logs / changelog / troubleshooting", "add ASCII diagrams" | Verifying plan tasks or archiving completed plans (`pasta-done`) | `04-documentation/01-create-docs.md`, `02-sync-documentation.md`, `00-doc-templates.md`, `09-optional.md`, `ascii-art-prompts.md`; changelog/troubleshooting/learnings conventions |
| **`pasta-done`** | Model + User | *"Verify completion and close out a plan"* | "mark completed", "mark done", "verify plan completion claims", "archive/file completed plan" | Writing general product docs (`pasta-docs`), implementing unfinished plan tasks (`pasta-build`) | `04-documentation/03-mark-completed.md` (terminal authority gate: Full completion vs. Reconcile only, `check-plan.sh --require-tier --state`, artifact lifecycle filing) |
| **`pasta-ship`** | Model + User | *"Release prep, Electron, ports, SEO, safe publish"* | "pre-deploy check", "package macOS Electron app", "fix dev port conflict", "SEO/GEO launch checklist", "commit/push dirty worktree", "Firebase/Nginx/Next.js deploy" | Broad code/security audits (`pasta-review` / `pasta-secure`) | `07-deployment/08a-pre-deployment-security-check.md`, `01a-MACOS_ELECTRON_GUIDE.md`, `01b-electron-vite.md`, `02-ai-studio-to-desktop.md`, `08-port-relocation/*`; `08-API-Integration/09-nextjs-react-update.md`, `10-firebase-setup.md`, `11-nginx.md`; `12-SEO-GEO-checklist/01..04`; dirty-worktree publish protocol |
| **`pasta-help`** | User only (`disable-model-invocation: true`) | *"Show Workflow-Scripts cheat-sheet & route me"* | User types `/pasta-help` or `/pasta-help <what I'm trying to do>` | Never auto-invoked by model; zero permanent context load on compliant harnesses | `00-project-setup/skills/README.md`, `User-Manual/README.md`, `User-Manual/from-idea-to-autonomous-build.md` |

### 3. Exhaustive Workflow-Scripts Directory Coverage Audit (Zero Orphaned Files)

Every top-level directory and non-archive file in `Workflow-Scripts/` is explicitly accounted for below:

| Directory / File | Disposition | Owner Skill / Reason |
|---|---|---|
| `00-project-setup/` (all 13 files + `skills/*` + `README.md`) | Routed | `pasta-setup` |
| `01-planning-and-organizing/` (`00`–`03` + `README.md`) | Routed | `pasta-plan` |
| `00-Meta-Workflow/00-orchestrator/` (`orchestrator-plan-review.md`, `orchestrator-review.sh`, `README.md`) | Routed | `pasta-plan` (delegated review mode) |
| `02-code-build/` (`01`–`05` + `README.md`) | Routed | `pasta-build` (mandatory terminal gate handoff to `pasta-done`) |
| `03-debugging/` (`01`–`02` + `README.md`) | Routed | `pasta-debug` |
| `04-documentation/` (`00`, `01`, `02`, `09`, `ascii-art-prompts.md`, `README.md`) | Routed | `pasta-docs` |
| `04-documentation/03-mark-completed.md` | Routed | `pasta-done` |
| `05-review/` (`00`–`05`, `briefs/*`, `README.md`) | Routed | `pasta-review` |
| `06-security/` (`01`–`02` + `README.md`) | Routed | `pasta-secure` |
| `07-deployment/` (`01a`, `01b`, `02`, `08-port-relocation/*`, `08a`, `README.md`) | Routed | `pasta-ship` (`07-deployment/07-*.plan.md` and `08b-*` are historical reports, excluded) |
| `08-API-Integration/09-nextjs-react-update.md`, `10-firebase-setup.md`, `11-nginx.md` | Routed | `pasta-ship` (deploy/runtime ops — matches `07-deployment/README.md`) |
| `08-API-Integration/01-genkit/`, `02-AI-SDK/`, `03-higgsfield-mcp/`, `gemini-token-caching-analysis.md`, `2026-06-03-*` | **Offline reference** (NOT a skill) | Domain SDK/API references pointed to by `pasta-help` / `08-API-Integration/README.md`; official docs must be verified live when integrating |
| `10-technical-docs/Gemini/` | **Offline reference** (NOT a skill) | Offline Gemini API docs; pointed to by `pasta-help`, never loaded into always-on context |
| `12-SEO-GEO-checklist/01..04` | Routed | `pasta-ship` (defers to installed `seo` skill when SEO CLI/MCP is present) |
| `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/` | **Historical plan artifacts** (NOT a skill) | Project-specific SEO Dashboard plans; excluded |
| `00-Meta-Workflow/00-meta/*` (`plan-template.md`, `naming-conventions.md`, `severity-priority-rubric.md`, `review-workflow-core.md`, `agent-spawning-policy.md`, `engineering-standards.md`, `workflow-applicability.md`, `glossary.md`) | **Shared contracts** (referenced, never copied) | Linked by `pasta-*` skills as single sources of truth |
| `00-Meta-Workflow/00-token-efficiency/fable-token-savings.md` | **Superseded** | Already superseded in practice by the globally installed `token-efficiency` skill |
| `11-Skills/` (14 bundles + scan + README) | **Reassessed / retired** | See §5 below: 8 generic/cross-cutting folded into `pasta-*`, 6 app-specific kept archived/relocated |
| `User-Manual/`, `scripts/`, `00-project/`, `media/` | **Manuals / tooling / repo meta** | Referenced by `pasta-setup`, `pasta-help`, and CI validators |

### 4. Standard `SKILL.md` Contract & Exact Frontmatter Descriptions

Every `00-project-setup/skills/pasta-*/SKILL.md` obeys the discipline in `writing-for-agents` and `agy-customizations`:
- **Context budget:** `description` ≤ 480 characters (hard CI cap 500 chars; total suite budget ~650–800 tokens across the 9 model-invoked skills). Body ≤ 120 lines (hard CI cap 150 lines).
- **Description formula (3 sentences):** `<What it does in Workflow-Scripts>. Use when <intent + 4–6 natural phrasings>. Do NOT use for <adjacent pasta-* or external exclusions>.`
- **No prose duplication:** Skills never copy checklists, templates, rubrics, or marking rules from `.md` workflows; they resolve the Workflow-Scripts checkout, route intent to the exact `.md` file(s), ask at most 1 clarifying question (≤ 3 options) when an intent inside the verb is genuinely ambiguous, state mandatory verification/gate pointers, and declare overlap boundaries.

#### Proposed exact frontmatter descriptions (all 10 skills)

| Skill | Proposed `description` (and flags) |
|---|---|
| `pasta-setup` | `Bootstrap, migrate, sync, or health-check a project using Workflow-Scripts conventions. Use when starting project intake, setting up project/ logs and AGENTS.md, mapping multi-repo boundaries, configuring MCP/skills/learnings, or syncing Workflow-Scripts. Do NOT use for feature planning (pasta-plan) or writing product docs (pasta-docs).` |
| `pasta-plan` | `Research, draft, review, or finalise tiered implementation plans under Workflow-Scripts contracts. Use when turning a goal into a plan, reviewing an existing plan, running delegated multi-model plan review, or structuring T1-T3 tasks and Decision options. Do NOT use for implementing code (pasta-build) or closing out finished plans (pasta-done).` |
| `pasta-build` | `Implement and verify an approved plan using Workflow-Scripts execution and confirmation gates. Use when executing plan phases, confirming code against a plan, running the review-finalise-commit-execute pipeline, or sustaining multi-turn plan execution. Do NOT use for creating/reviewing plans without building (pasta-plan) or standalone plan archival (pasta-done).` |
| `pasta-debug` | `Diagnose and fix non-security bugs using Workflow-Scripts hypothesis-driven debugging. Use when triaging error logs, reproducing failures, isolating root causes, writing a bug description escalation report, or fixing failing behavior with regression tests. Do NOT use for security vulnerabilities (pasta-secure) or routine code reviews (pasta-review).` |
| `pasta-review` | `Run evidence-backed code, dependency, performance, refactoring, or comprehensive repository audits under Workflow-Scripts standards. Use when reviewing branches/PRs, auditing dependencies/upgrades, profiling bottlenecks, identifying refactor candidates, or running a full repo audit. Do NOT use for plan reviews (pasta-plan) or dedicated security audits (pasta-secure).` |
| `pasta-secure` | `Perform dedicated application security reviews and remediate vulnerabilities under Workflow-Scripts security workflows. Use when auditing auth, authorization, injection, secrets, or API security, or fixing confirmed security findings with regression tests. Do NOT use for package dependency inventory/upgrades (pasta-review) or non-security bugs (pasta-debug).` |
| `pasta-docs` | `Create or synchronize repository documentation, changelog/troubleshooting logs, and architecture diagrams under Workflow-Scripts rules. Use when writing initial docs, syncing docs after code changes, updating changelog/troubleshooting/learnings, or generating ASCII diagrams. Do NOT use for verifying plan completion or archiving finished plans (pasta-done).` |
| `pasta-done` | `Act as the terminal completion gate: verify every plan task and criterion against code, reconcile logs/TODO, and archive completed plan packages. Use when asked to mark complete/done, verify claimed completions, check plan state, or close out an active plan. Do NOT use for implementing unfinished tasks (pasta-build) or general docs updates (pasta-docs).` |
| `pasta-ship` | `Prepare releases and runtime environments using Workflow-Scripts deployment, packaging, port, SEO/GEO, and safe-publish workflows. Use for pre-deploy security checks, macOS Electron/electron-vite builds, dev port conflicts, SEO/GEO launch checklists, Firebase/Nginx/Next.js setup, or safe commits in dirty/nested worktrees. Do NOT use for broad code audits (pasta-review).` |
| `pasta-help` | `disable-model-invocation: true` + `description: Show the Workflow-Scripts pasta-* skill cheat-sheet and recommend the right skill or reference folder for a task.` |

#### Worked Blueprint 1: `00-project-setup/skills/pasta-plan/SKILL.md`

~~~~markdown
---
name: pasta-plan
description: >-
  Research, draft, review, or finalise tiered implementation plans under Workflow-Scripts
  contracts. Use when turning a goal into a plan, reviewing an existing plan, running
  delegated multi-model plan review, or structuring T1-T3 tasks and Decision options.
  Do NOT use for implementing code (pasta-build) or closing out finished plans (pasta-done).
---

# Workflow Plan (`pasta-plan`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the current repository (repo root if working in `Workflow-Scripts` itself; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `workflows/`, or `Shared-Links/Workflow-Scripts/`).
2. If no `Workflow-Scripts` checkout exists in the active workspace, tell the user and fall back to general engineering planning rather than fabricating workflow paths.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the user's request and attached files, then read and follow the matching workflow file:

| User intent | Workflow to read & follow |
|---|---|
| Goal/idea with no plan yet ("research and plan X") | `<workflow-scripts>/01-planning-and-organizing/00-research-and-plan.md` |
| Existing plan needs critique only | `<workflow-scripts>/01-planning-and-organizing/01-plan-review.md` |
| Reviewed plan needs consolidation & phasing | `<workflow-scripts>/01-planning-and-organizing/02-finalise-plan.md` |
| Existing plan needs review + finalisation in one pass | `<workflow-scripts>/01-planning-and-organizing/03-plan-review-and-finalise.md` |
| Non-interactive review via another model (`opencode`) | `<workflow-scripts>/00-Meta-Workflow/00-orchestrator/orchestrator-plan-review.md` |

If intent is genuinely ambiguous (e.g. a draft plan is attached with *"check this"*), ask **one** question with at most 3 options: review only (`01`), review + finalise (`03`), or delegated multi-model review (`orchestrator`).

## Required Contracts & Verification

- Every new or finalised plan MUST follow `<workflow-scripts>/00-Meta-Workflow/00-meta/plan-template.md` (`**Tier:** T1|T2|T3`, required sections, Change Surface, Artifact lifecycle, terminal filing pair).
- Validate structure before reporting a drafted, reviewed, or finalised plan:
  ```bash
  bash <workflow-scripts>/scripts/validation/check-plan.sh --require-tier <plan>
  ```
- Do not modify application code during planning unless the user explicitly moves to execution.

## Handoff & Overlap Boundaries

- **Ambiguous product requirements first:** suggest Matt Pocock `/grill-me` or `pasta-setup` (`13-guided-project-intake.md`) before drafting a T2/T3 plan.
- **Ready to implement:** hand off to `pasta-build`.
- **Plan already implemented and ready to close:** hand off to `pasta-done`.
~~~~

#### Worked Blueprint 2: `00-project-setup/skills/pasta-help/SKILL.md` (User-Invoked Router)

~~~~markdown
---
name: pasta-help
disable-model-invocation: true
description: Show the Workflow-Scripts pasta-* skill cheat-sheet and recommend the right skill or reference folder for a task.
---

# Workflow-Scripts Skill Menu (`pasta-help`)

When the user runs `/pasta-help` with no argument, print the cheat-sheet below concisely.
When the user describes a task after `/pasta-help`, recommend the single best `pasta-*` skill (or offline reference folder) and the exact phrase or `/pasta-*` invocation to run next.

## The 9 + 1 Suite

| Invoke | Use when you want to… |
|---|---|
| `pasta-setup` | Start guided intake, scaffold `project/` + `AGENTS.md`, map repos, run `health-check`, setup MCP/skills/learnings, or sync `Workflow-Scripts` |
| `pasta-plan` | Research a feature, draft a tiered plan, review a plan, finalise a plan, or run delegated multi-model review |
| `pasta-build` | Execute an approved plan, confirm execution against code, run review→finalise→commit→execute, or run sustained autonomous execution |
| `pasta-debug` | Triage error/execution logs, diagnose and fix a bug, or write a reproduction-ready bug escalation report |
| `pasta-review` | Run code review, dependency/CVE upgrade review, performance optimization, refactoring audit, or full repo audit |
| `pasta-secure` | Run a dedicated application security audit or remediate security vulnerabilities |
| `pasta-docs` | Generate docs from scratch, sync docs with code, update changelog/troubleshooting/learnings, or draw ASCII diagrams |
| `pasta-done` | Verify plan completion claims against code, tick `[✅]`, reconcile TODO/debt, and archive completed plan packages |
| `pasta-ship` | Run pre-deploy security checks, build macOS Electron/electron-vite, fix dev ports, run SEO/GEO checklists, or safely publish a dirty worktree |

## Offline Reference Folders (not skills — attach only when needed)

- `08-API-Integration/` (`01-genkit`, `02-AI-SDK`, `03-higgsfield-mcp`, `gemini-token-caching-analysis.md`)
- `10-technical-docs/Gemini/` (offline Gemini API docs)
~~~~

### 5. Reassessment of `11-Skills/` (14 Held Bundles) & KIV Plan 06

**Contradiction discovered in live tree (2026-12-18):** [`11-Skills/README.md`](../../11-Skills/README.md) states that the unfinished skill bundles were moved out of `Workflow-Scripts` on 2026-08-18 to `../Core-Knowledge/Tech-notes/Workflow-Scripts/11-Skills/`. However, on branch `v1.82`, **all 14 skill folders are still present in `11-Skills/`**, and CI validation scripts actively couple to two of them:
- [`scripts/validation/check-completion-chain-policy.sh:39`](../../scripts/validation/check-completion-chain-policy.sh#L39) checks `11-Skills/execute-and-confirm-plan/SKILL.md`.
- [`scripts/validation/check-planning-build-policy.sh:22-23`](../../scripts/validation/check-planning-build-policy.sh#L22-L23) checks `11-Skills/workflow-plan-review-finalize/SKILL.md` and `11-Skills/execute-and-confirm-plan/SKILL.md`.
- [`scripts/validation/check-planning-build-policy-selftest.sh:91-95`](../../scripts/validation/check-planning-build-policy-selftest.sh#L91-L95) tests those exact paths.

Therefore, `11-Skills/` **must not be deleted until Phase 3 migrates those CI policy guards to `00-project-setup/skills/pasta-plan`, `00-project-setup/skills/pasta-build`, and `00-project-setup/skills/pasta-done`**.

#### Disposition table for all 14 bundles in `11-Skills/`

| Existing `11-Skills/` bundle | Scope classification | Disposition in `pasta-*` rollout |
|---|---|---|
| `workflow-plan-review-finalize` | Generic workflow | **Folded into `pasta-plan`**; migrate `check-planning-build-policy.sh` guard to `00-project-setup/skills/pasta-plan/SKILL.md` |
| `multi-agent-plan-orchestration` | Generic workflow | **Folded into `pasta-plan` & `pasta-build`** (delegated/multi-model orchestration) |
| `execute-and-confirm-plan` | Generic workflow | **Folded into `pasta-build`** (execution/confirmation) + **`pasta-done`** (terminal gate); migrate CI guards |
| `workflow-bug-fix-plan-and-logs` | Generic workflow | **Folded into `pasta-debug`** |
| `execution-artifact-triage` | Generic workflow | **Folded into `pasta-debug`** (evidence-first log/artifact intake) |
| `filed-code-review-to-remediation` | Generic workflow | **Folded into `pasta-review`** (findings report) → **`pasta-plan`** (remediation plan) |
| `repo-logs-and-docs-sync` | Generic workflow | **Folded into `pasta-docs`** (changelog/troubleshooting/docs) + **`pasta-done`** (plan close-out) |
| `dirty-worktree-safe-publish` | Generic workflow | **Folded into `pasta-ship`** (mixed-worktree commit/push safety) |
| `live-bot-launch-verification` | App-specific (WhatsApp/Kapso/ngrok bot) | **Out of scope** — retain in archive or relocate to the owning bot repo |
| `webhook-bot-hardening-reviewer` | App-specific (public webhook bot) | **Out of scope** — retain in archive or relocate to the owning bot repo |
| `export-render-parity-debugger` | App-specific (HTML/MD/PDF/ZIP export parity) | **Out of scope** — retain in archive or relocate to the owning app repo |
| `prompt-quality-auditor` | App-specific (UI-gen prompt system) | **Out of scope** — retain in archive or relocate to the owning app repo |
| `provider-capability-verification` | App-specific (AI provider catalog audit) | **Out of scope** — retain in archive or relocate to the owning app repo |
| `provider-plumbing-auditor` | App-specific (UI→API provider plumbing) | **Out of scope** — retain in archive or relocate to the owning app repo |

**KIV Plan 06 disposition:** Once this T3 plan passes design review and implementation starts, mark [`00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md`](../plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md) as superseded by this plan (retaining its historical record and updating [`00-project/plans/v1.82-fixes/00-meta-v1-82-fixes-roadmap.md`](../plans/v1.82-fixes/00-meta-v1-82-fixes-roadmap.md)).

### 6. Coexistence & Precedence with the Curated Global Stack

Per [`00-project-setup/skills/precedence.md`](../../00-project-setup/skills/precedence.md), **no `pasta-*` skill replaces specialized domain packs.** The governing rule is: **`pasta-*` owns the Workflow-Scripts process shell, metadata paths, verification bars, and logs; domain packs own specialized craft inside the matching step.**

| Existing global / standalone skill | Overlap risk | Resolution / Precedence contract |
|---|---|---|
| Matt Pocock (`grill-me`, `to-spec`, `to-tickets`, `tdd`, `domain-modeling`, `research`) | Medium (`pasta-plan`, `pasta-build`) | Pocock owns pre-plan alignment, specs, tickets, and TDD craft; `pasta-plan` wraps outputs in `project/plans/` T1–T3 contracts and `check-plan.sh`. |
| Matt Pocock (`code-review`, `diagnosing-bugs`, `perfect-docs`) | High (`pasta-review`, `pasta-debug`, `pasta-docs`) | `pasta-*` descriptions anchor explicitly to *"Workflow-Scripts"* / *"repository logs & research reports"*; when in a Workflow-Scripts consumer repo, `pasta-*` orchestrates the workflow + filing while Pocock/pstack heuristics apply inside the review/debug pass. |
| `pstack` (`/poteto-mode`, `unslop`) | Medium (`pasta-build`, `pasta-review`) | `pstack` owns in-session execution discipline; `pasta-build` owns plan phases, `check-plan.sh --state`, and the terminal gate handoff to `pasta-done`. |
| `Impeccable`, `shadcn`, `React Doctor`, `web-design-guidelines` | Low | Domain UI/React craft; untouched by `pasta-*`. `pasta-setup` Step 2.12 still installs/scans them. |
| `iannuttall/seo` (`seo`) | Low–Medium (`pasta-ship`) | `seo` CLI/MCP owns technical SEO audits; `pasta-ship` routes `12-SEO-GEO-checklist/` launch tasks and defers live SEO/Search Console sweeps to `seo` when installed. |
| `token-efficiency` | Low | Global cost discipline; untouched (`fable-token-savings.md` stays superseded). |
| Standalone `~/.gemini/config/skills/mark-completed` | **Direct 1:1 overlap (`pasta-done`)** | Built from `04-documentation/03-mark-completed.md`. In Phase 5 (opt-in global rollout), replace or alias it cleanly with `pasta-done` so only one terminal-gate skill exists. |
| Referenced `$sustained-build` (`User-Manual/from-idea-to-autonomous-build.md:39-41`) | **Direct overlap (`pasta-build`)** | Update `User-Manual/from-idea-to-autonomous-build.md` in Phase 5 so `$sustained-build` points to `pasta-build` (`02-code-build/05-sustained-autonomous-execution.md`). |

### 7. Installer, Validator & Evaluation Interfaces

1. **Multi-harness installer (`scripts/install-workflow-skills.sh`):**
   - Flags: `--target <agents|claude|gemini|codex|cursor|project:<path>|all>`, `--mode <link|copy>` (default `link`; configurable per target if Codex pilot requires `copy`), `--dry-run`, `--uninstall`, `--verify`.
   - **Ownership & safety invariants:** operates **only** on `pasta-*` entries whose symlink resolves inside `$SOURCE_DIR` or whose copied directory contains `.pasta-skill-source` matching `$SOURCE_DIR`. Never touches `.system/` in `~/.codex/skills/`, never touches foreign skills, and refuses to overwrite an unowned existing directory.
2. **Static CI validator (`scripts/validation/check-workflow-skills.sh` + `check-workflow-skills-selftest.sh`):**
   - Verifies every `pasta-*` directory under `00-project-setup/skills/`: name matches `^pasta-[a-z]+$`, YAML `name` equals directory name, `description` ≤ 500 chars (and non-empty), body ≤ 150 lines, required headings present (`## Scope Guard`, `## Intent Routing`, `## Required Contracts`, `## Handoff`), zero broken `<workflow-scripts>/...` file references, and 1:1 parity across `00-project-setup/skills/pasta-*`, `00-project-setup/skills/README.md`, and `00-project-setup/skills/pasta-help/SKILL.md`.
3. **Trigger evaluation fixture (`00-project-setup/skills/trigger-eval.md`):**
   - ≥30 prompts: 2+ positive prompts per `pasta-*` skill (18+), 6 in-verb disambiguation prompts (testing single-question behavior), 4 non-Workflow-Scripts negative-guard prompts (confirming scope guard fires), and 4 boundary prompts testing Pocock/`seo`/generic tasks.

## Failure Modes & Recovery

| Failure | Detection | User sees | Recovery |
|---|---|---|---|
| Scope leakage: `pasta-*` fires in a repo without `Workflow-Scripts/` | Scope guard in step 1 finds no checkout | Agent states no `Workflow-Scripts/` checkout exists and proceeds cleanly without inventing paths | Fix `description` phrasing if misfire rate > 10% on negative prompts in `trigger-eval.md` |
| Trigger collision with Pocock (`code-review`, `diagnosing-bugs`) or standalone `mark-completed` | `trigger-eval.md` or live session loads wrong skill | Wrong output format or missing `project/` filing | Tune negative boundary clause in `description`; retire standalone `~/.gemini/config/skills/mark-completed` once `pasta-done` rolls out globally |
| CI scripts fail if `11-Skills/` is retired prematurely | `check-completion-chain-policy.sh` or `check-planning-build-policy.sh` exits non-zero | CI red on `validation.yml` | Migrate both CI scripts and their selftest to `00-project-setup/skills/pasta-*` **before** archiving/removing any `11-Skills/` folder (enforced by Phase 3 → Phase 5 ordering) |
| Codex fails to discover symlinked skills in `~/.codex/skills/` | Phase 4 pilot check shows `pasta-*` absent in Codex skill list | Codex ignores `$pasta-*` or natural-language triggers | Set Codex target default in `install-workflow-skills.sh` to `--mode copy` with `.pasta-skill-source` provenance markers |
| Workflow `.md` file renamed or moved, leaving dead pointer in `SKILL.md` | `check-workflow-skills.sh` and `check-active-markdown-links.sh` fail | CI blocks merge naming exact skill + broken path | Update the single routing-table cell in that `00-project-setup/skills/pasta-*/SKILL.md` |
| Copy-mode target drifts after `git pull` in `Workflow-Scripts` | `install-workflow-skills.sh --verify` reports checksum/mtime mismatch | Agent runs stale skill routing table | Re-run `install-workflow-skills.sh` (or hook into `pull-workflows.sh` / user update script) |
| `pasta-help` loads into context on a harness ignoring `disable-model-invocation: true` | Pilot inspection of loaded skill list | ~25 extra tokens in context; negligible collision risk | Keep `pasta-help` description one plain sentence with zero workflow action triggers |

## Test Strategy

- **Static structural suite:** `bash scripts/validation/check-workflow-skills.sh` and `bash scripts/validation/check-workflow-skills-selftest.sh` (covering valid suite + negative fixtures for bad name, oversized description, oversized body, broken workflow path, missing parity in `pasta-help`/`README.md`).
- **Repository CI suite:** run all existing checks in `.github/workflows/validation.yml` (`check-active-markdown-links.sh`, `check-completion-chain-policy.sh`, `check-planning-build-policy.sh` + selftest, `check-review-workflow-policy.sh`, `check-meta-logs.sh --staged`).
- **Installer sandbox selftest:** `bash scripts/validation/check-install-workflow-skills.sh` using disposable temp directories simulating `~/.agents`, `~/.claude`, `~/.gemini`, `~/.codex` (including a mock `.system/` dir and foreign skills), and a mock project `.agents/skills/` — testing `--mode link`, `--mode copy`, `--dry-run`, idempotent re-run, `--verify`, foreign-dir preservation, and `--uninstall`.
- **Empirical single-project pilot:** install into one named consumer project's project-local skills dir via `--target project:<path>` and execute `00-project-setup/skills/trigger-eval.md` across at least two active harnesses (e.g., Antigravity and Claude Code / Codex), recording pass/fail per prompt before authorizing any global `~/.` install.

## Rollout & Rollback

1. **Stage 0 — Design Review & Approval (current gate):** Run [`01-plan-review.md`](../../01-planning-and-organizing/01-plan-review.md) on this T3 plan and obtain user approval of the 9 + 1 skill catalog, naming, and `11-Skills/` disposition.
2. **Stage 1 — In-Repo Authoring & Static CI:** Create `00-project-setup/skills/pasta-*/SKILL.md`, `00-project-setup/skills/README.md`, `00-project-setup/skills/trigger-eval.md`, and `scripts/validation/check-workflow-skills.sh` (+ selftest, `.github/workflows/validation.yml`). Zero local/global installs yet.
3. **Stage 2 — Safe Installer & Single-Project Pilot:** Add `scripts/install-workflow-skills.sh` + selftest, pilot in one authorized consumer project, empirically confirm symlink/copy discovery (including Codex), and tune descriptions from `trigger-eval.md` results.
4. **Stage 3 — Policy Migration & Doc Reconciliation:** Update `check-completion-chain-policy.sh`, `check-planning-build-policy.sh` (+ selftest) to enforce invariants on `00-project-setup/skills/pasta-plan`, `00-project-setup/skills/pasta-build`, and `00-project-setup/skills/pasta-done`; update `README.md`, `User-Manual/README.md`, `User-Manual/from-idea-to-autonomous-build.md`, `00-project-setup/06-skills-setup.md`, `00-project-setup/skills/precedence.md`, `11-Skills/` archive disposition, and KIV Plan 06 status.
5. **Stage 4 — Opt-In Global Rollout (requires separate user confirmation):** Run `install-workflow-skills.sh --target all` across machine-global harnesses and reconcile standalone `~/.gemini/config/skills/mark-completed`.

**Rollback path:** Every stage is cleanly reversible without touching any workflow `.md` prose: run `scripts/install-workflow-skills.sh --uninstall` to remove only owned `pasta-*` symlinks/copies, and `git revert` in `Workflow-Scripts` to restore prior state.

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md` | Workflow-Scripts | this plan | move to `00-project/plans-completed/implementation/2026-12-18-workflow-skills-suite-proposal-and-plan.md` at terminal gate | `check-plan.sh --require-tier --state` + gate filing check |
| `00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md` | Workflow-Scripts | superseded KIV source | retain in place under `00-project/plans/v1.82-fixes/`; mark superseded when Phase 2 starts | retained-link check |
| `00-project/research/v1.82-fixes/2026-07-04-workflow-auto-trigger-skills-proposal.md` | Workflow-Scripts | prior research provenance | retain in place under `00-project/research/v1.82-fixes/` | retained-link check |
| `11-Skills/2026-05-24-workflow-scripts-skill-candidate-scan.md` | Workflow-Scripts | prior art | retain in place (or archive with `11-Skills/` if `11-Skills/` is retired) | retained-link / gate check |
| `00-Meta-Workflow/00-docs/WORKFLOW_TO_SKILLS_MAPPING_REPORT.md` | Workflow-Scripts | historical analysis | retain in place under `00-Meta-Workflow/00-docs/` | retained-link check |
| `00-project-setup/skills/README.md`, `00-project-setup/skills/trigger-eval.md`, `00-project-setup/14-pasta-skills-setup.md`, `00-project-setup/README.md`, `README.md`, `User-Manual/README.md`, `User-Manual/from-idea-to-autonomous-build.md`, `00-project-setup/skills/precedence.md`, `00-project/changelog/...` | Workflow-Scripts | live product & governance docs | retain in place — canonical live records | `check-active-markdown-links.sh` |

## Tasks

### Phase 1: Design review & approval gate

1. [ ] Conduct T3 design review of this proposal via `01-plan-review.md` and confirm owner sign-off on the `pasta-*` catalog, naming, and `11-Skills/` disposition (P0, Effort: S)
   - Files: `00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md`
   - Verify: Review addendum recorded and user approves proceeding to Phase 2; `bash scripts/validation/check-plan.sh --require-tier 00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md` prints `OK` (cost/prereqs: none)

### Phase 2: Author canonical `00-project-setup/skills/pasta-*` suite, cheat-sheet & trigger eval

2. [ ] Verify & finalise the pre-rendered 9 model-invoked `pasta-*` skills (`pasta-setup`, `pasta-plan`, `pasta-build`, `pasta-debug`, `pasta-review`, `pasta-secure`, `pasta-docs`, `pasta-done`, `pasta-ship`) under `00-project-setup/skills/` (initial versions pre-rendered 2026-12-18) (P0, Effort: L)
   - Files: `00-project-setup/skills/pasta-setup/SKILL.md`, `00-project-setup/skills/pasta-plan/SKILL.md`, `00-project-setup/skills/pasta-build/SKILL.md`, `00-project-setup/skills/pasta-debug/SKILL.md`, `00-project-setup/skills/pasta-review/SKILL.md`, `00-project-setup/skills/pasta-secure/SKILL.md`, `00-project-setup/skills/pasta-docs/SKILL.md`, `00-project-setup/skills/pasta-done/SKILL.md`, `00-project-setup/skills/pasta-ship/SKILL.md`
   - Verify: All 9 files exist, each `<= 150` lines with `description <= 500` chars and zero missing workflow paths (cost/prereqs: Phase 1 approval)

3. [ ] Verify `00-project-setup/skills/pasta-help/SKILL.md` (`disable-model-invocation: true`) and expand `00-project-setup/skills/README.md` with the 1-page cheat-sheet (initial `pasta-help` pre-rendered 2026-12-18) (P0, Effort: S)
   - Files: `00-project-setup/skills/pasta-help/SKILL.md`, `00-project-setup/skills/README.md`
   - Verify: Both files list all 9 + 1 skills identically and `pasta-help` sets `disable-model-invocation: true` (cost/prereqs: Task 2)

4. [ ] Create empirical trigger evaluation fixture `00-project-setup/skills/trigger-eval.md` covering >=30 positive, ambiguous, scope-guard, and stack-boundary prompts (P1, Effort: S)
   - Files: `00-project-setup/skills/trigger-eval.md`
   - Verify: Fixture contains >=30 categorized test cases covering every `pasta-*` skill and negative boundaries (cost/prereqs: Task 2)

### Phase 3: Static validator & CI policy migration

5. [ ] Implement `scripts/validation/check-workflow-skills.sh` + selftest and wire both into `.github/workflows/validation.yml` (P1, Effort: M)
   - Files: `scripts/validation/check-workflow-skills.sh`, `scripts/validation/check-workflow-skills-selftest.sh`, `.github/workflows/validation.yml`
   - Verify: `bash scripts/validation/check-workflow-skills.sh` and `bash scripts/validation/check-workflow-skills-selftest.sh` exit `0` (cost/prereqs: Tasks 2–3)

6. [ ] Migrate CI completion-chain and planning/build policy guards to enforce invariants on `00-project-setup/skills/pasta-plan`, `00-project-setup/skills/pasta-build`, and `00-project-setup/skills/pasta-done` (P1, Effort: M)
   - Files: `scripts/validation/check-completion-chain-policy.sh`, `scripts/validation/check-planning-build-policy.sh`, `scripts/validation/check-planning-build-policy-selftest.sh`
   - Verify: `bash scripts/validation/check-completion-chain-policy.sh` and `bash scripts/validation/check-planning-build-policy-selftest.sh` exit `0` (cost/prereqs: Task 2)

### Phase 4: Safe multi-harness installer & single-project pilot

7. [ ] Implement idempotent multi-harness installer `scripts/install-workflow-skills.sh` with ownership checks, `--dry-run`, `--verify`, `--mode link|copy`, `--uninstall`, and disposable-dir selftest (P1, Effort: M)
   - Files: `scripts/install-workflow-skills.sh`, `scripts/validation/check-install-workflow-skills.sh`, `scripts/README.md`
   - Verify: `bash scripts/validation/check-install-workflow-skills.sh` passes all link, copy, `.system/` preservation, foreign-skill preservation, dry-run, and uninstall assertions (cost/prereqs: Tasks 2–3)

8. [ ] Run bounded single-project pilot (`--target project:<pilot-repo>`), probe Codex symlink discovery, execute `00-project-setup/skills/trigger-eval.md` across >=2 active harnesses, and tune descriptions if any misfire occurs (P1, Effort: M)
   - Files: `00-project-setup/skills/trigger-eval.md`, any tuned `00-project-setup/skills/pasta-*/SKILL.md`, `00-project/research/` pilot report
   - Verify: Pilot report records >=90% expected trigger accuracy, zero misfires on negative scope-guard cases, and empirical Codex link vs. copy result (cost/prereqs: Tasks 4–7 + named pilot repo)

### Phase 5: Documentation reconciliation, `11-Skills/` retirement & opt-in global rollout

9. [ ] Update `README.md`, `User-Manual/README.md`, `User-Manual/from-idea-to-autonomous-build.md`, `00-project-setup/06-skills-setup.md`, `00-project-setup/skills/precedence.md`, KIV Plan 06 status, and `11-Skills/` retirement disposition (P2, Effort: M)
   - Files: `README.md`, `User-Manual/README.md`, `User-Manual/from-idea-to-autonomous-build.md`, `00-project-setup/06-skills-setup.md`, `00-project-setup/skills/precedence.md`, `00-project/plans/v1.82-fixes/06-decide-skills-adoption-and-pilot.md`, `00-project/plans/v1.82-fixes/00-meta-v1-82-fixes-roadmap.md`, `11-Skills/`
   - Verify: `bash scripts/validation/check-active-markdown-links.sh` and full `.github/workflows/validation.yml` suite exit `0` (cost/prereqs: Tasks 6 and 8)

10. [ ] Execute user-authorized global install (`scripts/install-workflow-skills.sh --target all --verify`) and reconcile standalone `~/.gemini/config/skills/mark-completed` (P2, Effort: S)
    - Files: user-global skill dirs only (`~/.agents/skills`, `~/.gemini/config/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills`), `00-project/changelog/`
    - Verify: `bash scripts/install-workflow-skills.sh --target all --verify` exits `0` with all 10 `pasta-*` skills owned and zero duplicate `mark-completed` conflict (cost/prereqs: explicit separate user authorization + Task 9)

### Phase 6: close-out

11. [ ] File the completed plan package via the terminal gate (P2, Effort: S)
    - Open: pending — gate-owned terminal filing, excluded with its paired criterion from implementation-entry eligibility
    - Files: this plan; `## Artifact lifecycle` rows; `00-project/plans-completed/index.md`; `00-project/changelog/index.md`; `00-project/plans/TODO.md`
    - Verify: gate filing verified — inventory matches disk, affected links/indexes repaired, `bash scripts/validation/check-plan.sh --require-tier --state` passes at the final path (cost/prereqs: verified implementation, resolved owner archive policy)

## Dependencies

- Task 1 (T3 design review + owner approval) gates Phases 2–5.
- Task 6 (CI policy guard migration) must land before Task 9 retires or removes any `11-Skills/` directory.
- Task 8 (single-project pilot + empirical Codex symlink check) gates Task 10 (any global `~/.` rollout), which additionally requires separate explicit user authorization.

## Deferred & Debt

- **6 app-specific held bundles in `11-Skills/`** (`live-bot-launch-verification`, `webhook-bot-hardening-reviewer`, `export-render-parity-debugger`, `prompt-quality-auditor`, `provider-capability-verification`, `provider-plumbing-auditor`) — `11-Skills/` — trigger: owning app team requests relocation into its app repository — S3.
- **Full v2 `wf` CLI / frontmatter compiler** (`Drag-Free-v2/2026-07-06-workflow-system-v2-redesign-proposal.md`) — `00-project/plans/Drag-Free-v2/` — trigger: separate future v2 redesign approval — S3.
- **Automated LLM-in-the-loop CI trigger regression runner** — `00-project-setup/skills/trigger-eval.md` — trigger: headless model test harness (Plan 03 / Plan 05) matures — S3.

## Risks

Use the shared [`severity-priority-rubric.md`](../../00-Meta-Workflow/00-meta/severity-priority-rubric.md) for impact, likelihood, and severity levels.

| Risk | Impact (Low/Medium/High) | Likelihood (Rare/Possible/Likely) | Severity (S0–S3) | Mitigation |
|---|---|---|---|---|
| Global skills trigger in non-Workflow-Scripts repos | Medium | Likely | S2 | Scope guard step 1 + explicit "Workflow-Scripts" framing in `description` + negative cases in `trigger-eval.md` |
| Trigger overlap with Matt Pocock / pstack / `mark-completed` | Medium | Possible | S2 | Explicit `Do NOT use for ...` clauses, Phase 6 precedence table, and retiring standalone `mark-completed` upon global rollout |
| Installer accidentally clobbers `.system/` or user-authored skills | High | Rare | S1 | Strict `pasta-*` + symlink-target / `.pasta-skill-source` ownership guard + `--dry-run` + selftest |
| Deleting `11-Skills/` breaks CI policy scripts | Medium | Likely (if unsequenced) | S2 | Hard dependency: Task 6 migrates CI scripts before Task 9 touches `11-Skills/` |
| Codex ignores symlinks in `~/.codex/skills/` | Medium | Possible | S2 | Empirical Phase 4 probe + `--mode copy` fallback in `install-workflow-skills.sh` |

## Success Criteria

- [ ] T3 design review completed and user approves the 9 + 1 `pasta-*` skill catalog and `11-Skills/` disposition.
- [ ] All 10 skills (`pasta-setup`, `pasta-plan`, `pasta-build`, `pasta-debug`, `pasta-review`, `pasta-secure`, `pasta-docs`, `pasta-done`, `pasta-ship`, `pasta-help`) verified under `00-project-setup/skills/` with zero workflow-prose duplication and passing `check-workflow-skills.sh`.
- [ ] Full `.github/workflows/validation.yml` suite passes after migrating completion-chain and planning/build policy guards off `11-Skills/`.
- [ ] `scripts/install-workflow-skills.sh` passes its sandbox selftest and succeeds in a bounded single-project pilot (`trigger-eval.md` verified across >=2 active harnesses).
- [ ] `README.md`, `User-Manual/`, `00-project-setup/`, and `11-Skills/` / KIV Plan 06 records reconciled with zero broken Markdown links.
- [ ] Completed plan package filed and verified at its recorded destination — Open: pending — gate-owned filing criterion paired with the terminal filing task
