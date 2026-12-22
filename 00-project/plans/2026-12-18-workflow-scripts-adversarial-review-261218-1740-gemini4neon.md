# Adversarial Review: Workflow-Scripts Repository (Full Audit)

**Date:** 261218 1740 (+08)  
**Model:** Gemini 4 Neon (High)  
**Repository:** `Shared-Links/Workflow-Scripts/` (physical checkout: `/Users/jessesng/Development Projects/Shared-Common-Library/Workflow-Scripts`, branch `v1.82` reconciled to `origin/v1.82` @ `f0c0347` with `core.hooksPath=scripts/hooks`)  
**Scope:** Full repository audit across all 16 top-level directories (~724 non-git, non-`.DS_Store` files): `scripts/` & `scripts/validation/` (21 local scripts + `scripts/hooks/pre-commit`), `.github/workflows/validation.yml`, `00-Meta-Workflow/` (`00-meta/`, `00-orchestrator/`, `00-docs/`, `00-plans*`, `00-token-efficiency/`), `00-project-setup/` (`01`–`14` + `skills/` + `pasta-*`), `01-planning-and-organizing/`, `02-code-build/`, `03-debugging/`, `04-documentation/`, `05-review/` (incl. `briefs/`), `06-security/`, `07-deployment/`, `08-API-Integration/`, `10-technical-docs/`, `11-Skills/`, `12-SEO-GEO-checklist/`, `User-Manual/`, root governance docs, `00-project/` meta-structure, and live global harness skill directories (read-only).  
**Status:** P0 Resolved (14/14 P0 ✅ RESOLVED & verified on 2026-12-18; P1–P3 open)

> **Scoring Rubric & Ordering:** All findings are classified and ordered strictly per [`00-Meta-Workflow/00-meta/severity-priority-rubric.md`](../../00-Meta-Workflow/00-meta/severity-priority-rubric.md): **P0 → P1 → P2 → P3**, and within each priority tier **S0 → S1 → S2 → S3**.
>
> **Relationship to the 2026-12-18 16:18 Pasta-Only Review:** An earlier review ([`../plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md`](../plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md)) audited only `00-project-setup/14-pasta-skills-setup.md` and `00-project-setup/skills/`. Its 18 findings (`F01–F18`) remain 100% unfixed (verified via identical 18-file SHA-256 `e6be32654d457d9b73565f2708d0eb9c2f53d5e8e7f53d453bdbe8eff6f20eda`), and **after** that review (at `17:04–17:05` local time) all 10 untracked `pasta-*` drafts were live-installed globally across 6 harnesses (`WS-01`). This report audits the **entire** `Workflow-Scripts` repository and integrates the Pasta/Skills findings into the repo-wide priority order.

---

## Executive Verdict & Immediate Containment Alerts

**46 verified findings: 14 P0 (14/14 ✅ RESOLVED on 2026-12-18), 18 P1, 10 P2, 4 P3** (**5 S0**, **18 S1**, **19 S2**, **4 S3**).

While `Workflow-Scripts` has strong recent guardrails around plan completion (`check-completion-chain-policy.sh`, `check-artifact-lifecycle-policy.sh`) and learnings validation (`check-learnings.sh`), its active tooling, templates, skills ecosystem, and operational guides contained severe security vulnerabilities, live data-corruption bugs, PII exposure, and deep internal contradictions. All 14 P0 blockers (`WS-01`–`WS-14`) were resolved and verified on 2026-12-18; P1–P3 items remain open for Waves 2–3.

### Four Immediate Containment Red Alerts (All 4 Resolved on 2026-12-18)

1. **Premature Live Global `pasta-*` Install Violating Active Hold (`WS-01` · S0 / P0 — ✅ RESOLVED):** All 60 premature global `pasta-*` entries across 6 harnesses were removed via verified physical-path allowlist matching while preserving `mark-completed` and `.codex/skills/.system`, and `14-pasta-skills-setup.md` mutation blocks were withdrawn (`WS-05`).
2. **Real Client PII, Phone, Domain & Workstation Paths Committed (`WS-02` · S0 / P0 — ✅ RESOLVED in working tree):** `232 KB` (`6,286` lines) of private client clinic SEO/implementation plans (identifying the clinic, clinician, phone, domain, address, operational notes, and local clinic repo path) were removed from `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/`, and clinic-specific items in `12-SEO-GEO-checklist/` were generalized. *(Note: optional git-history rewrite remains human-gated if pushing to a public/shared remote.)*
3. **Active Code-Execution & Data-Corruption Bugs in Core Tooling (`WS-04`, `WS-06`, `WS-07`, `WS-08`, `WS-09` · S0–S1 / P0 — ✅ RESOLVED):**
   - `orchestrator-review.sh` now validates `--timeout` (positive integer + array execution) (`WS-04`) and allowlists `-f/--focus` (`WS-07`), with negative regression tests in `check-orchestrator-review.sh`.
   - `health-check.sh --repair` H06 no longer doubles `AGENTS.md` (`WS-06`), uses cross-platform `stat` (`WS-09`), and `health-check-selftest.sh` passes with exact H06 line-count assertions and portable `pty_run` (`WS-09`).
   - `pull-workflows.sh` and `update-workflows.sh` now enforce physical Git-root equality (`--show-toplevel` + empty `--show-prefix`) and guard detached HEAD (`WS-08`), verified by new regression tests in `check-update-workflows.sh`.
4. **High-Impact Template Security Bugs & Master Drift (`WS-03`, `WS-10`, `WS-11` · S0–S1 / P0 — ✅ RESOLVED):**
   - Electron guides hardened against `app://` path traversal + missing `sandbox: true`/navigation guards (`01a-MACOS_ELECTRON_GUIDE.md`, `WS-03`) and `process.execPath` fork bomb / `0.0.0.0` LAN bind / `app.asar` `cwd` `ENOTDIR` (`01b-electron-vite.md`, `WS-10`).
   - Shared master fast-forwarded to `origin/v1.82` (`f0c0347`) with all local `2026-12-18` drafts/logs preserved and `git config core.hooksPath scripts/hooks` enabled (`WS-11`).

---

## Master Prioritized Summary Table

| ID | Pri | Sev | Impact × Likelihood | Domain | Summary | Primary Surface |
|---|---|---|---|---|---|---|
| `WS-01` | P0 ✅ | S0 | High × Likely | Skills / Live State | Premature live global `pasta-*` installs across 6 harnesses removed cleanly (`0/10` remaining; `mark-completed` & `.system` intact) | `~/.{agents,claude,codex,cursor,gemini/config,config/opencode}/skills/` |
| `WS-02` | P0 ✅ | S0 | High × Possible | Domain / Privacy | Client PII directory removed (`12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/`) & clinic specifics scrubbed *(history rewrite optional)* | `12-SEO-GEO-checklist/` |
| `WS-03` | P0 ✅ | S0 | High × Possible | Domain / Security | Electron `app://` path traversal fixed (`path.resolve` + `path.relative` 403) + `sandbox: true` & navigation guards | `07-deployment/01a-MACOS_ELECTRON_GUIDE.md:550-563,996-1020` |
| `WS-04` | P0 ✅ | S0 | High × Possible | Scripts / Security | `--timeout` integer validation + `TIMEOUT_ARGS` array invocation + negative tests added | `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh` |
| `WS-05` | P0 ✅ | S0 | High × Possible | Skills / Setup | Inline install/refresh/uninstall blocks withdrawn; `14-pasta-skills-setup.md` locked to `DRAFT / INSPECTION-ONLY` | `00-project-setup/14-pasta-skills-setup.md`, `00-project-setup/README.md` |
| `WS-06` | P0 ✅ | S1 | High × Possible | Scripts / Correctness | `health-check.sh --repair` H06 (`project-import`) `AGENTS.md` doubling fixed + line-count regression test added | `scripts/validation/health-check.sh`, `health-check-selftest.sh` |
| `WS-07` | P0 ✅ | S1 | High × Possible | Scripts / Security | `-f/--focus` strictly allowlisted + `[ $# -ge 2 ]` guards + traversal regression tests added | `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh` |
| `WS-08` | P0 ✅ | S1 | High × Possible | Scripts / Safety | `pull-workflows.sh` & `update-workflows.sh` enforce physical Git root + detached HEAD guard + regression tests | `scripts/pull-workflows.sh`, `scripts/update-workflows.sh` |
| `WS-09` | P0 ✅ | S1 | High × Likely | Scripts / CI | Reconciled upstream fixtures/`.gitkeep`s + cross-platform `stat`/`script` portability; `health-check-selftest.sh` passes | `scripts/validation/health-check{,-selftest}.sh`, `00-project/learnings/` |
| `WS-10` | P0 ✅ | S1 | High × Possible | Domain / Security | Electron `01b` fixed (`ELECTRON_RUN_AS_NODE`, `HOSTNAME: 127.0.0.1`, unpacked `cwd`, `!app.isPackaged`) | `07-deployment/01b-electron-vite.md:154,260-280,852-864` |
| `WS-11` | P0 ✅ | S1 | High × Likely | Governance / Git | Fast-forwarded `v1.82` to `origin/v1.82` (`f0c0347`), preserved local `2026-12-18` rows, enabled `core.hooksPath` | `Shared-Links/Workflow-Scripts` git state |
| `WS-12` | P0 ✅ | S1 | High × Likely | Core / Setup | `01-setup-project.md` aligned (`ACTIVE` approval, `agent-spawning-policy.md` cap, removed obsolete `2.8` & renumbered `2.6.3`) | `00-project-setup/01-setup-project.md` |
| `WS-13` | P0 ✅ | S1 | High × Likely | Core / Setup | `03-sync-workflow-scripts.md` fixed (`$((... + 1))`, `${1:-}`, `project_name` order, space-safe loop, link to `scripts/`) | `00-project-setup/03-sync-workflow-scripts.md` |
| `WS-14` | P0 ✅ | S1 | High × Likely | Core / Lifecycle | Legacy-plan `--require-tier` deadlock resolved via proportional T1 conversion rule | `plan-template.md:13`, `02-code-build/01-execution.md` |
| `WS-15` | P1 | S1 | High × Rare | Scripts / Safety | `sync-workflow-scripts.sh` pre-fetch checkout bug, orphaned/wrong stashes, symlink/worktree rejection, silent `--auto` | `scripts/sync-workflow-scripts.sh:40-49,149-151,389-547` |
| `WS-16` | P1 | S1 | High × Rare | Scripts / Security | Headless AI CLI invocations lack CLI tool sandboxing (`--tools ""`) and symlink bounds checking | `scripts/validation/check-agent-rules-load.sh:36-43`, `orchestrator-review.sh:199-229` |
| `WS-17` | P1 | S1 | High × Rare | Domain / Security | OAuth `/private/tmp/` exposure, Genkit `innerHTML` XSS, Gatekeeper disable (`spctl`), `0.0.0.0` dev default, shell→Python injection, `chmod 644` DB / EOL PHP | `03-higgsfield-mcp/`, `01-genkit/`, `08-port-relocation/`, `02-ai-studio-to-desktop.md`, `12-SEO-GEO-checklist/` |
| `WS-18` | P1 | S1 | High × Rare | Domain / Security | Nginx missing security/proxy headers, dotfile deny, `chmod 600` TLS key, unauthenticated tunnels; `08a` gate blind spots | `08-API-Integration/11-nginx.md`, `07-deployment/08a-pre-deployment-security-check.md` |
| `WS-19` | P1 | S1 | Medium × Likely | Skills / Architecture | 5-way skills fragmentation: `06-skills-setup.md` recommends banned packs & wrong paths; Step 2.12/`pasta-*` directory collision | `00-project-setup/06-skills-setup.md`, `skills/precedence.md`, `01-setup-project.md`, `12-health-check.md` |
| `WS-20` | P1 | S1 | Medium × Likely | Skills / Governance | `11-Skills/` split-brain: 7 docs claim held outside repo while 30 files remain committed/CI-locked & violate current gates | `11-Skills/*`, `README.md:69`, `SHARING_AND_SYNC.md:15`, `00-project/docs/*` |
| `WS-21` | P1 | S1 | Medium × Likely | Skills / Routing | `pasta-*/SKILL.md` live defects (`F08–F13,F16`), trigger overlaps (`pasta-done`/`mark-completed`), ~30+ unqualified relative paths | `00-project-setup/skills/pasta-*/SKILL.md` |
| `WS-22` | P1 | S1 | Medium × Likely | Governance / CI | Broken escaped-root links in `00-project/plans-completed/README.md:37` silently bypassed by link validator | `00-project/plans-completed/README.md:37`, `scripts/validation/check-active-markdown-links.sh:188-192` |
| `WS-23` | P1 | S1 | Medium × Likely | Core / Concurrency | Sub-agent cap & nesting contradiction (12+nested vs 6+no-nested) + 9 workflows prescribing unbounded/multi-write rosters | `AGENTS.md:8`, `agent-spawning-policy.md`, `workflow-applicability.md`, `04-documentation/`, `05-review/`, `06-security/` |
| `WS-24` | P1 | S2 | Medium × Likely | Core / Governance | Contradictory changelog, troubleshooting, and plan-filing rules across 6+ governance/meta docs | `00-project/AGENTS.md`, `naming-conventions.md`, `glossary.md`, `plans/README.md`, `troubleshooting/README.md` |
| `WS-25` | P1 | S2 | Medium × Likely | Core / Setup | Unsafe git ops (`git add .`, unprompted `git push`, `rm -rf`) & Step 0 template placeholder grep self-blocking setup | `00-project-setup/{01,03,04,07}-*.md` |
| `WS-26` | P1 | S2 | Medium × Likely | Scripts / CI | `check-meta-logs.sh` silent exit 0 on bad `--range` + delete/waiver bypasses; `check-learnings.sh` `ACTIVE` & traversal bypasses | `scripts/validation/check-meta-logs.sh`, `scripts/validation/check-learnings.sh` |
| `WS-27` | P1 | S2 | Medium × Likely | Scripts / CI | `check-plan.sh` `=` filename `awk` injection, H1 state leak, tick bypasses; `pre-commit` skips malformed Tiers & checks unstaged worktree | `scripts/validation/check-plan.sh`, `scripts/hooks/pre-commit` |
| `WS-28` | P1 | S2 | Medium × Likely | CI / Docs | `validation.yml` omits learnings/selftest/pasta checks, broken `BASE_SHA` `HEAD~1`, narrow `v1.8*`, 6 non-exec scripts, doc count drift | `.github/workflows/validation.yml`, `scripts/validation/*.sh`, `00-project/docs/*` |
| `WS-29` | P1 | S2 | Medium × Likely | Core / Handoffs | Sibling build/fix/close-out gate drift: missing `ACTIVE` learnings reads, trust gates, regression-first, `Open: partial` conflict | `02-code-build/{01,02,05}-*.md`, `03-debugging/02-*.md`, `04-documentation/03-*.md`, `06-security/02-*.md` |
| `WS-30` | P1 | S2 | Medium × Likely | Core / Review | Code-review P1/P0 template error; forbidden SLA/priority-phase rubric drift; broken `review-workflow-core.md` link; root JSON dumps | `05-review/{00,01,04,05}-*.md`, `05-review/briefs/*`, `00-meta/review-workflow-core.md`, `00-meta/README.md` |
| `WS-31` | P1 | S2 | Medium × Likely | Core / Migration | `07-migrate-project-structure.md` broken index links & missing `learnings/`; `04-documentation/` single `CHANGELOG.md`; `05-mcp` unpinned `npx -y`; `10` `printf` bug | `00-project-setup/{05,07,10}-*.md`, `04-documentation/{00,01,09}-*.md` |
| `WS-32` | P1 | S2 | Medium × Likely | Domain / Accuracy | 2,253-line vaporware `02-ai-studio-to-desktop.md`; `live-api.md` HTTP 503; `thought-signatures.md` duplicate; broken `../09-11 Misc/` paths; fake Vite/Next/SvelteKit/Genkit APIs | `07-deployment/`, `08-API-Integration/{01-genkit,02-AI-SDK}/`, `10-technical-docs/Gemini/` |
| `WS-33` | P2 | S2 | Medium × Possible | Governance / Drift | Active branch/version-line drift (`v1.8` vs `v1.81` vs `v1.82`) across 5 docs & missing upstream `VERSION` file locally | `00-project/AGENTS.md:54`, `repository-map.md:7`, `00-project/docs/{,deployment/,testing/}README.md` |
| `WS-34` | P2 | S2 | Medium × Possible | Scripts / Logic | `health-check.sh` negated `.gitignore` false PASS, wrong symlink-parent H03 repair, leading `./`, `index.md` H1 duplication | `scripts/validation/health-check.sh:114-141,187-193,707,735-739` |
| `WS-35` | P2 | S2 | Medium × Possible | Scripts / Robustness | `orchestrator-review.sh` unbound `$2` crash, silent missing `--prompt` fallback, broken non-`jq` JSON, `README.md`/doc drift | `00-Meta-Workflow/00-orchestrator/{orchestrator-review.sh,README.md,orchestrator-plan-review.md}` |
| `WS-36` | P2 | S2 | Medium × Possible | Scripts / Selftests | Predictable `/tmp/*.out` + live SSH dependency in selftests; `check-orchestrator-review.sh` trap bug; link checker parser edge cases | `scripts/validation/{check-sync-workflow-scripts,check-update-workflows,check-orchestrator-review,check-active-markdown-links}.sh` |
| `WS-37` | P2 | S2 | Medium × Possible | Domain / Accuracy | Firebase/Next.js hardening gaps, wrong Gemini Token Caching def, stale AI SDK provider scrapes, `@ai-sdk-image-generation` bugs, broken SEO scripts, Electron drift | `07-deployment/{01a,01b}`, `08-API-Integration/{02-AI-SDK,09,10,gemini-token-caching*}`, `12-SEO-GEO-checklist/` |
| `WS-38` | P2 | S2 | Medium × Possible | Meta / Structure | `00-project/` self-compliance gaps: missing `KIV/`, missing `troubleshooting/{build,runtime,data}/`, stray `changelog/plan/`, no `PROJECT.md`, 63-line `00-project/AGENTS.md` | `00-project/` |
| `WS-39` | P2 | S2 | Medium × Possible | Meta / Hygiene | Shadow `00-Meta-Workflow/00-plans*` & `00-docs/` competing with `00-project/`; misfiled web clips/surveys, `[✅]` & duplicates in `TODO.md`, `05-deep-review.md` collision | `00-Meta-Workflow/`, `00-project/plans/`, `00-project/plans/TODO.md` |
| `WS-40` | P2 | S2 | Medium × Possible | Docs / Cross-links | Symlink `.gitignore` trailing-slash gap; leftover `GEMINI.md` rules; broken `@ai-sdk/image-generation` path; broken anchors & truncated `08-kaparthy-template.md`; orphaned `pasta-*` routes | `SHARING_AND_SYNC.md`, `00-project-setup/{01,07,08,README}.md`, `00-project/docs/`, `06-security/README.md` |
| `WS-41` | P2 | S2 | Medium × Possible | Hygiene / Portability | Hardcoded personal paths (`/Users/jesse*`, `/Volumes/Skynet`), app-specific `11-Skills/` leakage, internal Plan 05 leak, custom model aliases, missing `pasta-*/agents/openai.yaml` | `00-project-setup/{03,06,09,10}.md`, `01-planning-and-organizing/00-*.md`, `00-token-efficiency/`, `11-Skills/` |
| `WS-42` | P2 | S2 | Medium × Possible | UX / Token Bloat | Entrypoint bloat & DRY violations (`01-setup-project.md` 1,492L/~25.3k tok; `06-skills-setup.md` 805L; `README.md` 994L stale tree; `User-Manual/README.md` 565L) | `README.md`, `User-Manual/README.md`, `00-project-setup/{01,06}-*.md`, `00-project/docs/architecture/file-map.md` |
| `WS-43` | P3 | S3 | Low × Possible | Hygiene / Bloat | Committed `backups/2026-01-21/`, duplicate Higgsfield note, UUID `.plan.md`, one-off optimization reports, 96 KB embedded npm lockfile | `07-deployment/{07,08b}*`, `08-API-Integration/{backups,OPTIMIZATION_HISTORY,2026-06-03-*,src-core}/` |
| `WS-44` | P3 | S3 | Low × Possible | Hygiene / Git | `.gitignore` gaps (`*.reviews/`, `.claude/settings.local.json`), 10 `.DS_Store` files, troubleshooting index status drift, stale learning note, missing local stage READMEs | `.gitignore`, `00-project/troubleshooting/index.md`, `00-project/learnings/facts/`, `README.md:965` |
| `WS-45` | P3 | S3 | Low × Possible | Docs / Indexes | `00-project-setup/README.md` duplicate `12-health-check.md` row & Mode A/B/C error; `scripts/README.md` stale validator list & hook summary | `00-project-setup/README.md:11-12,126`, `scripts/README.md:28-48` |
| `WS-46` | P3 | S3 | Low × Possible | Scripts / Polish | Policy validator `--root ""`/missing-file edge cases; retained 2026-07-20 addendum in `identify-refactor-candidates.md`; minor `04-doc`/`06-sec`/`12-SEO` formatting drift | `scripts/validation/check-*-policy.sh`, `05-review/briefs/identify-refactor-candidates.md`, `04-documentation/README.md`, `06-security/README.md`, `12-SEO-GEO-checklist/03-*.md` |

---

## P0 Findings — Immediate Blockers (`WS-01` through `WS-14`)

### WS-01 · S0 · P0 · High × Likely — Premature Live Global `pasta-*` Installs Across 6 Harnesses Reproduce Ownership Lock-Out & Collisions — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Removed all 60 live `pasta-*` entries across `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills`, `~/.gemini/config/skills`, and `~/.config/opencode/skills` using exact physical-path verification (`os.path.realpath`) against the 10-name allowlist; verified `0` `pasta-*` entries remain in all 6 directories while preserving `~/.gemini/config/skills/mark-completed` and `~/.codex/skills/.system`.
- **One-line impact:** All 6 coding harnesses on this workstation were loading unreviewed, untracked draft skills across mismatched symlink/copy paths that could not be cleanly uninstalled by the published workflow.
- **Evidence (observed directly on disk):**
  - `00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md` (`lines 7, 17, 34, 40`) states: *"Implementation, pilot and rollout have not started... Do not follow the current mutation examples in setup workflow 14... Any global target or retirement: Out of scope."*
  - Despite that hold and the 16:18 review's stop order, live filesystem checks on 2026-12-18 showed:
    - `~/.agents/skills/pasta-*`, `~/.claude/skills/pasta-*`, `~/.codex/skills/pasta-*`, `~/.cursor/skills/pasta-*`, and `~/.gemini/config/skills/pasta-*` (**50 symlinks**, mtime `Dec 18 17:05`) all pointed to `/Volumes/Skynet/Software Development Projects/RBC Projects/RBC-Suite/Shared-Links/Workflow-Scripts/00-project-setup/skills/pasta-*`.
    - `~/.config/opencode/skills/pasta-*` (**10 copied directories**, mtime `Dec 18 17:04`) contained `.pasta-skill-source` pointing to `/Users/jessesng/Development Projects/Shared-Common-Library/Workflow-Scripts/00-project-setup/skills/pasta-*`.
    - `~/.gemini/config/skills/mark-completed` (mtime `Dec 18 15:16`) remained installed simultaneously alongside `pasta-done`.
- **Exploit / Failure Scenario:**
  1. **Split-path uninstall lock-out:** Running `14-pasta-skills-setup.md:218-236` from the physical path removed `~/.config/opencode/skills/pasta-*` but skipped all 50 symlinks as `SKIP foreign symlink`. Running it from the `/Volumes/Skynet/...` symlink removed the 50 symlinks but skipped all 10 OpenCode copies as `SKIP unowned dir`.
  2. **External-volume bricking:** Unmounting `/Volumes/Skynet` broke 50 global skills across 5 harnesses even though the physical checkout lives on internal storage (`/Users/jessesng/...`).
  3. **Multi-root drift & triple discovery:** OpenCode scanned `~/.config/opencode/skills` (frozen copy) + `~/.agents/skills` (live symlink) + `~/.claude/skills` (live symlink); Codex scanned `~/.agents/skills` + `~/.codex/skills`; Antigravity loaded both `pasta-done` and `mark-completed`.
- **Fix & Verification:** Completed clean removal (`0` remaining across all 6 directories; `mark-completed` and `.system` intact); enforce T3 Phases 1–4 before any disposable single-project pilot.

### WS-02 · S0 · P0 · High × Possible — Real Client PII, Phone Number, Domain, Doctor Name & Local Paths Leaked in `12-SEO-GEO-checklist/` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Deleted `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/` (`2026-03-18-stack-a-seo-dashboard-implementation-plan.md`, `2026-03-18-stack-a-mvp-poc-implementation-plan.md`, `2026-03-18-seo-tool-integration-strategy.md`), removed its note from `12-SEO-GEO-checklist/README.md`, scrubbed Singapore/clinic-specific references from `12-SEO-GEO-checklist/02-semi-automated-tasks.md` and `12-SEO-GEO-checklist/03-manual-human-tasks.md`, and redacted PII strings from this report. *(Human-gated follow-up: rewrite Git history before pushing `Workflow-Scripts` to any public or shared remote.)*
- **One-line impact:** Private client records and operational vulnerabilities for a medical clinic were committed inside a reusable template repository designed to be cloned and synced across unrelated projects.
- **Evidence (redacted):**
  - `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-stack-a-seo-dashboard-implementation-plan.md` (`lines 10, 103, 108, 408, 548, 728, 1003`) leaked a local client-repo path (`/Volumes/Skynet/.../<clinic-repo>/project/plans/2026-03-18-SEO-Dashboard/...`).
  - `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-stack-a-mvp-poc-implementation-plan.md` (`lines 126, 146-148, 519-520, 2179-2180, 2271-2272`) leaked the clinic's Singapore street address, direct phone number (`[REDACTED-PHONE]`), website (`[REDACTED-DOMAIN]`), and clinician name (`[REDACTED-NAME]`).
  - `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-seo-tool-integration-strategy.md` (`lines 14, 311, 631, 867-868, 1033-1037, 1104`) leaked clinic operational weaknesses (`"Clinic owner is sole operator"`).
- **Exploit / Failure Scenario:** Anyone cloning or syncing `Workflow-Scripts` received 232 KB (6,286 lines) of confidential client data, direct contact information, local filesystem paths, and SEO operational notes.
- **Fix & Verification:** Directory removed and clinic specifics scrubbed across `12-SEO-GEO-checklist/`; `grep` check confirms zero remaining PII strings in the working tree.

### WS-03 · S0 · P0 · High × Possible — Arbitrary Local File Read (Path Traversal) in Electron `app://` Protocol Handler — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Hardened [`07-deployment/01a-MACOS_ELECTRON_GUIDE.md`](../../07-deployment/01a-MACOS_ELECTRON_GUIDE.md) (`lines 550-563, 996-1020`) with `sandbox: true`, `setWindowOpenHandler(() => ({ action: 'deny' }))`, `will-navigate` origin checks, `try/catch` URI decoding (`400`), and `path.resolve` + `path.relative` containment (`403 Forbidden`).
- **One-line impact:** Any Electron desktop app built from the recommended macOS Electron guide exposed the entire local filesystem (`~/.ssh`, Keychain, `.env`) to renderer XSS or malicious links.
- **Original Evidence:** `07-deployment/01a-MACOS_ELECTRON_GUIDE.md` (`lines 550-555, 998-1005`) previously called `decodeURIComponent(url.pathname)` followed directly by `path.join(publicDir, pathname)` and `net.fetch(pathToFileURL(absolutePath).href)` without containment, `sandbox: true`, or navigation restrictions.
- **Exploit / Failure Scenario:** Requesting `app://localhost/%2e%2e/%2e%2e/%2e%2e/etc/passwd` traversed upward above `publicDir` and fetched arbitrary local files via `file://`.
- **Fix & Verification:** Updated `01a-MACOS_ELECTRON_GUIDE.md` with `path.relative` containment and `BrowserWindow` hardening.

### WS-04 · S0 · P0 · High × Possible — Arbitrary Command Execution via Unquoted `$TIMEOUT_CMD` & Unvalidated `--timeout` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`00-Meta-Workflow/00-orchestrator/orchestrator-review.sh`](../../00-Meta-Workflow/00-orchestrator/orchestrator-review.sh) to enforce `[[ "$TIMEOUT_MINUTES" =~ ^[1-9][0-9]*$ ]]` (exit `2`), construct `TIMEOUT_ARGS=(timeout "${TIMEOUT_MINUTES}m")`, and invoke `"${TIMEOUT_ARGS[@]}"`; added injection regression tests to [`scripts/validation/check-orchestrator-review.sh`](../../scripts/validation/check-orchestrator-review.sh) (passing).
- **One-line impact:** Passing crafted `--timeout` input to `orchestrator-review.sh` executed arbitrary shell commands instead of running `opencode` with a timeout.
- **Original Evidence:** `orchestrator-review.sh` (`lines 100-103, 263-277`) previously left `TIMEOUT_MINUTES` unvalidated and expanded `$TIMEOUT_CMD` unquoted.
- **Exploit / Failure Scenario:** Passing `-t "1s /bin/sh -c id #"` executed `/bin/sh -c id` directly via word splitting.
- **Fix & Verification:** Verified via `bash scripts/validation/check-orchestrator-review.sh` (`Orchestrator review checks OK`, exit `0`).

### WS-05 · S0 · P0 · High × Possible — Destructive Install/Refresh/Uninstall Bugs (`F01–F04`) Remain Live in `14-pasta-skills-setup.md` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`00-project-setup/14-pasta-skills-setup.md`](../../00-project-setup/14-pasta-skills-setup.md) and [`00-project-setup/README.md`](../../00-project-setup/README.md) to mark `14-pasta-skills-setup.md` as `DRAFT / INSPECTION-ONLY`, switch Step 1B discovery to `pwd -P`, remove auto-pull during inspection, and withdraw all unsafe inline write, count-only verification, and wildcard uninstall Bash blocks pending `scripts/install-workflow-skills.sh` (T3 Phases 1–4).
- **One-line impact:** Executing the previously published inline Bash blocks in `14-pasta-skills-setup.md` could silently destroy existing skills, overwrite foreign symlinks, widen uninstall globs to `/*`, and follow symlinks outside the target tree.
- **Original Evidence:** `14-pasta-skills-setup.md` (`lines 3-4, 118-120, 128-156, 179-192, 218-236`) previously labeled the draft `Active`, ran unchecked `rm -rf`/`cp -R` on typos, excluded symlinks from ownership checks, and expanded empty `SRC_ROOT` to `/*` on uninstall.
- **Fix & Verification:** Verified via `check-active-markdown-links.sh` and file inspection; mutation gates remain blocked until T3 Phases 1–4 complete.

### WS-06 · S1 · P0 · High × Possible — `health-check.sh --repair` H06 (`project-import`) Doubles & Corrupts `AGENTS.md` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Fixed [`scripts/validation/health-check.sh`](../../scripts/validation/health-check.sh) so `cat "$target_abs" > "$tmp_file"` runs only in the `ignore)` branch, leaving `$tmp_file` empty before `project-import)` writes each line once; added line-count (`+1`) and single-anchor/import assertions to [`scripts/validation/health-check-selftest.sh`](../../scripts/validation/health-check-selftest.sh).
- **One-line impact:** Accepting the interactive H06 repair in `health-check.sh --repair` duplicated the entire contents of the consumer repository's `AGENTS.md`.
- **Original Evidence:** `health-check.sh` (`lines 701-720` prior to merge) copied `$target_abs` to `$tmp_file` and then appended every line of `$target_abs` a second time in the `project-import)` loop.
- **Fix & Verification:** Verified via `bash scripts/validation/health-check-selftest.sh` (`health-check-selftest: OK`, exit `0`).

### WS-07 · S1 · P0 · High × Possible — Path Traversal & Arbitrary File Overwrite via Unvalidated `-f/--focus` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Added `[ $# -ge 2 ]` argument checks and strict `FOCUS` allowlisting (`general|security|architecture|performance`, exit `2` otherwise) in [`00-Meta-Workflow/00-orchestrator/orchestrator-review.sh`](../../00-Meta-Workflow/00-orchestrator/orchestrator-review.sh), plus traversal regression tests in [`scripts/validation/check-orchestrator-review.sh`](../../scripts/validation/check-orchestrator-review.sh).
- **One-line impact:** Supplying a traversal path to `-f/--focus` in `orchestrator-review.sh` created arbitrary directories and overwrote `.md`/`.json` files outside the review output directory.
- **Fix & Verification:** Verified via `bash scripts/validation/check-orchestrator-review.sh` (`Orchestrator review checks OK`, exit `0`).

### WS-08 · S1 · P0 · High × Possible — `pull-workflows.sh` & `update-workflows.sh` Mutate/Push Parent Host Repo When `Workflow-Scripts/` Lacks `.git` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`scripts/pull-workflows.sh`](../../scripts/pull-workflows.sh) and [`scripts/update-workflows.sh`](../../scripts/update-workflows.sh) to require physical Git-root equality (`--show-toplevel == pwd -P` and empty `--show-prefix`), added a detached-HEAD guard before `git commit` in `update-workflows.sh`, and added parent-repo hijack and detached-HEAD regression tests to [`scripts/validation/check-update-workflows.sh`](../../scripts/validation/check-update-workflows.sh) (also replacing `/tmp/*.out` with `$temp_dir`).
- **One-line impact:** Running `pull-workflows.sh` or `update-workflows.sh` inside a vendored/non-git `Workflow-Scripts/` copy pulled, committed, and pushed the **host application repository** instead.
- **Fix & Verification:** Verified via `bash scripts/validation/check-update-workflows.sh` (`update-workflows checks OK`, exit `0`).

### WS-09 · S1 · P0 · High × Likely — `health-check-selftest.sh` Fails on `v1.82`, BSD-Only `stat`/`script` Break Linux CI & Fresh Clones Fail Learnings Check — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Reconciled upstream `origin/v1.82` (`copy_healthy_fixture` in `health-check-selftest.sh` and `.gitkeep`s in `00-project/learnings/{code,communication}/`), updated `set_temp_mode()` in [`scripts/validation/health-check.sh`](../../scripts/validation/health-check.sh) to `stat -f '%Lp' ... 2>/dev/null || stat -c '%a' ...`, and made `pty_run()` in [`scripts/validation/health-check-selftest.sh`](../../scripts/validation/health-check-selftest.sh) branch cleanly between macOS BSD `script` and Linux `util-linux` `script -e -c`.
- **One-line impact:** The consumer health-check self-test failed out of the box on `v1.82`, could not run on Linux CI runners, and fresh clones failed `check-learnings.sh`.
- **Fix & Verification:** Verified locally via `bash scripts/validation/health-check-selftest.sh` (`OK`, exit `0`) and `bash scripts/validation/check-learnings.sh` (`OK`, exit `0`).

### WS-10 · S1 · P0 · High × Possible — Electron Server-Backed Template Causes Fork Bomb, `0.0.0.0` LAN Exposure & `app.asar` `ENOTDIR` Crash — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`07-deployment/01b-electron-vite.md`](../../07-deployment/01b-electron-vite.md) (`createWindow`, `startNextServer`, and `§4.2`): set `const isDev = !app.isPackaged;`, resolved `standaloneDir` to `app.asar.unpacked` for both `cwd` and `serverScript`, and added `ELECTRON_RUN_AS_NODE: '1'` and `HOSTNAME: '127.0.0.1'`.
- **One-line impact:** Packaged apps built from `01b-electron-vite.md` spawned an infinite GUI fork bomb on launch, crashed with `ENOTDIR`, and exposed local server APIs to the entire LAN.
- **Fix & Verification:** Verified `01b-electron-vite.md` code blocks match `01a-MACOS_ELECTRON_GUIDE.md` localhost binding and unpacked-asar requirements.

### WS-11 · S1 · P0 · High × Likely — Live Shared Master Is 5 Commits Behind `origin/v1.82` With Conflicting Edits & `core.hooksPath` Unset — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Backed up local `00-project/{changelog,learnings}/index.md`, fast-forwarded `v1.82` cleanly from `be4430a` to `origin/v1.82` (`f0c0347`, bringing in `VERSION`, stage `README.md`s, `cloud-deployment-evidence.md`, and `.gitkeep`s), re-prepended all `2026-12-18` index rows above the `2026-12-04` upstream rows, and enabled `git config core.hooksPath scripts/hooks`.
- **One-line impact:** Every consumer project symlinked to `Shared-Links/Workflow-Scripts` was reading a stale hybrid checkout with unpulled upstream fixes, merge conflicts waiting on `index.md`, and disabled pre-commit guards.
- **Fix & Verification:** Verified `git rev-parse HEAD` = `f0c034745ceba171e5291e09c4c5ef2e13c8acc0`, `git config --get core.hooksPath` = `scripts/hooks`, and `check-learnings.sh` passes (`28 rows, 28 entries`).

### WS-12 · S1 · P0 · High × Likely — `01-setup-project.md` Propagates Broken Learnings Approval, Harness-Locked 12-Agent Config & `CHANGELOG.md` Contradiction — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`00-project-setup/01-setup-project.md`](../../00-project-setup/01-setup-project.md) (while preserving the upstream `**Deployment:**` rule): aligned the `AGENTS.md` `Agent Learnings` rule verbatim with `11-agent-learnings.md` (`"Write new entries as NOTED; mark one ACTIVE only when the developer approves it."`), replaced the harness-locked `gpt-6.1-terra`/`fork_turns`/12-nested-agent rule with `agent-spawning-policy.md` (≤6 agents per session, no nested trees; harness preferences in harness config), deleted the obsolete `### 2.8 Optional: Changelog Folder System` section, and renumbered `### 2.7` troubleshooting migration to `### 2.6.3` across all internal references and checklist items.
- **One-line impact:** Every new project bootstrapped from `01-setup-project.md` received self-contradictory `AGENTS.md` and changelog instructions that failed `check-learnings.sh` and violated `agent-spawning-policy.md`.
- **Fix & Verification:** Verified with `check-completion-chain-policy.sh` and `check-active-markdown-links.sh`.

### WS-13 · S1 · P0 · High × Likely — `03-sync-workflow-scripts.md` Inline Bash Script Crashes on Repo #1 & Paths With Spaces — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`00-project-setup/03-sync-workflow-scripts.md`](../../00-project-setup/03-sync-workflow-scripts.md): added a top recommendation pointing to the maintained [`scripts/sync-workflow-scripts.sh`](../../scripts/sync-workflow-scripts.sh), replaced all 12 `((VAR++))` expressions with `VAR=$((VAR + 1))`, replaced bare `"$1"` with `"${1:-}"`, moved `project_name=$(basename "$project_path")` above the remote-branch check in `check_status()`, and replaced `PROJECTS=($(find_projects))` with a space-safe `while IFS= read -r` loop.
- **One-line impact:** Any sync script generated from `03-sync-workflow-scripts.md` aborted on the first repository under `set -e`/`set -u` and broke on workspace paths containing spaces.
- **Fix & Verification:** Verified zero remaining `((...++))`, bare `"$1"`, or unquoted `$(find_projects)` occurrences in `03-sync-workflow-scripts.md`.

### WS-14 · S1 · P0 · High × Likely — Legacy-Plan Grandfathering Deadlocks Against Mandatory `check-plan.sh --require-tier` — ✅ RESOLVED (2026-12-18)

- **Resolution (2026-12-18):** Updated [`00-Meta-Workflow/00-meta/plan-template.md`](../../00-Meta-Workflow/00-meta/plan-template.md)`#L13` and [`02-code-build/01-execution.md`](../../02-code-build/01-execution.md)`#L22,L48-L50,L104` to remove the contradiction: historical/archived legacy plans stay readable via bare `check-plan.sh <plan>`, whereas any legacy plan entering **review, execution, or terminal filing** undergoes minimal proportional **T1** conversion (`**Tier:** T1`, `## Goal`, `## Change Surface`, checkbox `## Tasks` with `Files:` / `Verify:`, retaining existing acceptance/exit criteria plus the Verification Bar) without forcing T2/T3 Design/Decision/Failure Modes/Test Strategy/Rollout sections unless scope warrants a higher tier.
- **One-line impact:** Agents executing or closing a legacy plan previously hit an unsolvable contradiction between the legacy exemption and `--require-tier`.
- **Fix & Verification:** Verified with `check-completion-chain-policy.sh`, `check-artifact-lifecycle-policy.sh`, and `check-planning-build-policy.sh` (all exit `0`).

---

## P1 Findings — Urgent Before Release / Pilot (`WS-15` through `WS-32`)

### WS-15 · S1 · P1 · High × Rare — `sync-workflow-scripts.sh` Pre-Fetch Checkout, Stash-Loss & Symlink Hazards

- **One-line impact:** Syncing multiple repos with `scripts/sync-workflow-scripts.sh` can fail branch switches, silently orphan or mis-pop stashes, and skip symlinked checkouts/worktrees.
- **Evidence:** [`scripts/sync-workflow-scripts.sh`](../../scripts/sync-workflow-scripts.sh) (`lines 40-49, 139-142, 149-151, 175-181, 224, 356, 372, 389-405, 428-442, 457-491, 535-547`):
  1. `lines 428-442` run `git checkout "$WORKFLOWS_BRANCH"` **before** `git fetch origin` (`line 457`), failing whenever switching to a newly published branch.
  2. Any early `continue` (`lines 421, 437, 461, 468, 478, 490`) after `STASH_CREATED=true` skips the stash recovery notice (`lines 544-547`), silently hiding uncommitted edits; additionally, dirty changes on branch A are stashed and popped onto `$WORKFLOWS_BRANCH` (branch B), and a no-op `git stash push` still sets `STASH_CREATED=true` and pops an older unrelated stash.
  3. `find ... -type d` (`line 151`) skips symlinked checkouts; `[ ! -d "$workflows_path/.git" ]` (`224, 372`) rejects worktrees/submodules; `WORKFLOWS_BRANCH` defaults to `SCRIPT_REPO_BRANCH` without `git check-ref-format` or `--` protection; `find_projects` failure inside `< <(find_projects)` is masked by `set +e` behavior of process substitution and exits `0`.
- **Fix & Verification:** Fetch before switching branches, refuse cross-branch auto-stashing (compare `refs/stash` SHA before/after, always print stash notice via trap/cleanup), validate `WORKFLOWS_BRANCH` with `git check-ref-format --branch`, check `[ -e "$workflows_path/.git" ]`, and capture `find_projects` status explicitly.

### WS-16 · S1 · P1 · High × Rare — Headless AI CLI Invocations Lack CLI Tool Sandboxing & Symlink Containment

- **One-line impact:** Running `check-agent-rules-load.sh` or `orchestrator-review.sh` against an untrusted repository exposes local files and tools to prompt injection.
- **Evidence:** [`scripts/validation/check-agent-rules-load.sh`](../../scripts/validation/check-agent-rules-load.sh)`#L36-L43` relies solely on prompt prose (`"Do not use any tools."`) while copying `CLAUDE.md` with `cp -P` (even if it points outside `$REPO`) and loading `AGENTS.md`. [`00-Meta-Workflow/00-orchestrator/orchestrator-review.sh`](../../00-Meta-Workflow/00-orchestrator/orchestrator-review.sh)`#L199-L229` interpolates paths verbatim into `opencode run` and instructs the child process to edit `$PLAN_PATH` directly on disk without a timeout fallback when `timeout`/`gtimeout` is absent.
- **Fix & Verification:** Pass CLI-level tool restrictions (`--tools ""` / `--allowedTools ""`) and validate `CLAUDE.md` symlink containment in `check-agent-rules-load.sh`; keep `orchestrator-review.sh` strictly read-only (`$OUTPUT_FILE` only; caller consolidates) and require timeout protection or fail closed.

### WS-17 · S1 · P1 · High × Rare — Security Bugs Across Domain Guides (OAuth `/private/tmp/`, XSS, Gatekeeper Disable, `0.0.0.0`, Code Injection, `chmod 644`)

- **One-line impact:** Developers following the API, port-relocation, AI Studio, or SEO guides introduce local secret leaks, DOM XSS, endpoint security weakening, and command/code injection.
- **Evidence:**
  1. **World-readable OAuth tokens:** [`08-API-Integration/03-higgsfield-mcp/higgsfield-mcp-connect-auth-reconnect.md`](../../08-API-Integration/03-higgsfield-mcp/higgsfield-mcp-connect-auth-reconnect.md)`#L111` (and `2026-06-03-...-technical-note.md:72`) moves `~/.mcp-auth/mcp-remote-0.1.37` into shared `/private/tmp/`.
  2. **DOM XSS:** [`08-API-Integration/01-genkit/genkit-integration-guide.md`](../../08-API-Integration/01-genkit/genkit-integration-guide.md)`#L239-L240` runs `securityFilter.sanitizeOutput(accumulatedText)` *before* `marked.parse(...)` and assigns directly to `contentWrapper.innerHTML` (`marked` does not sanitize `[x](javascript:...)` or HTML).
  3. **Gatekeeper weakening, LAN exposure & command injection:** [`07-deployment/08-port-relocation/browser-auto-open.md`](../../07-deployment/08-port-relocation/browser-auto-open.md)`#L277,L290` & [`port-management-guide.md`](../../07-deployment/08-port-relocation/port-management-guide.md)`#L14,L76,L194-L196,L481` recommend `sudo spctl developer-mode enable-terminal`, default Vite to `host: '0.0.0.0'`, and interpolate `packageJson.name` into `execSync(\`pkill -f "${PROJECT_NAME}..."\`)`.
  4. **Shell→Python injection & arbitrary file write:** [`07-deployment/02-ai-studio-to-desktop.md`](../../07-deployment/02-ai-studio-to-desktop.md)`#L158,L324,L1004-L1009` interpolates `$NOTEBOOK_FILE` into `python3 -c "..."`, writes `> /tmp/framework_check`, and writes extracted notebook files without path-traversal checks.
  5. **Weak DB/Docker/hosting specs:** [`12-SEO-GEO-checklist/03-manual-human-tasks.md`](../../12-SEO-GEO-checklist/03-manual-human-tasks.md)`#L239` recommends EOL PHP 7.4 / MySQL 5.7; deleted client plan `mvp-poc:1681` recommends `chmod 644 .../config/*.php` and `strategy:398` runs `docker run -p 3000:3000 -e USER=admin -e PASSWORD=secret`.
- **Fix & Verification:** Use `mkdir -p -m 700 ~/.mcp-auth-backups`; sanitize `marked.parse()` output with `DOMPurify.sanitize()`; remove `spctl`, default `host` to `'127.0.0.1'`, replace `execSync` `pkill -f` with `execFileSync`/PID tracking; delete/rewrite `02-ai-studio-to-desktop.md` and `2026-03-18-SEO-Dashboard/`; update PHP 8.3+ / MySQL 8.0+.

### WS-18 · S1 · P1 · High × Rare — Nginx Hardening Omissions & `08a` Pre-Deployment Security Gate Blind Spots

- **One-line impact:** Production deployments passing `11-nginx.md` or `08a-pre-deployment-security-check.md` can ship with missing TLS/security headers, world-readable private keys, unauthenticated tunnels, stale audits, or leaked client secrets.
- **Evidence:**
  - [`08-API-Integration/11-nginx.md`](../../08-API-Integration/11-nginx.md)`#L136-L170,L221-L228,L253,L271-L278,L331`: omits `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto`, `server_tokens off`, `location ~ /\. { deny all; }`, security headers, `chmod 600` on `server.key`, and `ssl_protocols TLSv1.2 TLSv1.3`; hardcodes `Connection 'upgrade'` unconditionally; teaches unauthenticated `ngrok http 8080` and plaintext `http://public-ip:8080` router forwarding; uses `chmod -R 755` on static `dist/`; lists deprecated `brew install ngrok/ngrok/ngrok` and `ngrok authtoken`.
  - [`07-deployment/08a-pre-deployment-security-check.md`](../../07-deployment/08a-pre-deployment-security-check.md)`#L7-L77,L84-L92`: accepts existing dependency reports with no freshness/presence check, leaves static/runtime security optional, omits checks for `NEXT_PUBLIC_*`/`VITE_*` secret leaks, CSP/CORS, auth/DB rules, and source-map/debug-route stripping, and never cross-links `06-security/01-security-review.md` or `02-security-fix.md`.
- **Fix & Verification:** Add security headers, dotfile deny, `X-Forwarded-*` + `$connection_upgrade`, `chmod 600 server.key`, tunnel auth, and `chmod -R a+rX` to `11-nginx.md`; make audit freshness, client-bundle secret scanning, headers/CORS, and auth/rules mandatory in `08a` and cross-link `06-security/`.

### WS-19 · S1 · P1 · Medium × Likely — Five-Way Skills Architecture Fragmentation & Banned Clash-Pack Recommendations

- **One-line impact:** Setup docs simultaneously recommend packs banned by `skills/precedence.md`, cite conflicting Codex/Claude paths, advertise nonexistent manifests, and mix two incompatible subsystems inside `00-project-setup/skills/`.
- **Evidence:**
  - [`00-project-setup/06-skills-setup.md`](../../00-project-setup/06-skills-setup.md)`#L267-L302,L327-L331,L406-L409,L458,L569,L575` recommends 9 `obra/superpowers` skills, `ui-ux-pro-max`, and non-official `shadcn-ui` packs — all explicitly banned by [`00-project-setup/skills/precedence.md`](../../00-project-setup/skills/precedence.md)`#L10,L59-L61,L87-L96,L144-L149` and [`01-global-install.md`](../../00-project-setup/skills/01-global-install.md)`#L15-L19`.
  - Three docs disagree on storage paths: `06-skills-setup.md:103,149,154` says Codex = `~/.codex/skills/`, denies any universal path, and omits Antigravity/OpenCode; `skills/precedence.md:130-136` says Codex = `~/.agents/skills/` and Claude = `~/.claude/skills/`; `14-pasta-skills-setup.md:52-59` lists both `~/.codex/skills/` and `~/.agents/skills/`.
  - Vaporware tooling: `06-skills-setup.md:186-220` references nonexistent `skills-manifest.yaml`, `skills-lock.yaml`, and `scripts/install-curated-skills`; `14-pasta-skills-setup.md:119-120` references nonexistent `scripts/install-workflow-skills.sh`.
  - Co-locating 10 `pasta-*` bundles inside Step 2.12's `00-project-setup/skills/` causes `14` to warn against copying `01-global-install.md`/`stubs/`, while `01-setup-project.md`, `12-health-check.md` (H13), and `skills/precedence.md` make zero mention of `pasta-*` (and `02-project-scan.md:31-33` checks only `docs/agents/`, ignoring `project/docs/agents/` accepted by H13).
- **Fix & Verification:** Remove/banner banned packs in `06-skills-setup.md` and strip vaporware manifest references; establish one canonical harness-path table; separate `pasta-*` bundles cleanly or isolate via manifest; document `pasta-*` precedence in `skills/precedence.md` and link `14` from `01-setup-project.md`.

### WS-20 · S1 · P1 · Medium × Likely — `11-Skills/` Split-Brain Contradiction & Active Contract Violations

- **One-line impact:** Seven docs claim `11-Skills/` was removed from the repo while 30 files remain committed, CI-enforced, documented as active in `00-project/docs/`, and teaching obsolete rules that bypass `03-mark-completed.md`.
- **Evidence:**
  - Claimed removed/external in [`11-Skills/README.md`](../../11-Skills/README.md)`#L4-L8`, [`SHARING_AND_SYNC.md`](../../SHARING_AND_SYNC.md)`#L15`, [`README.md`](../../README.md)`#L69` (contradicting `README.md:40,959-961`!), [`User-Manual/README.md`](../../User-Manual/README.md)`#L126,L144,L201,L538`, and `06-decide-skills-adoption-and-pilot.md:16`. Yet `git ls-files 11-Skills | wc -l` = **30 files (14 bundles)**, and 7 internal docs (`00-project/docs/architecture/{file-map,systems-architecture,code-architecture}.md`, `00-project/docs/code/modules.md`, `00-project/docs/{api,data}/README.md`, `00-Meta-Workflow/00-meta/glossary.md:41`) still treat `11-Skills/` as the sole active skills directory.
  - [`scripts/validation/check-completion-chain-policy.sh`](../../scripts/validation/check-completion-chain-policy.sh)`#L39,L165` and [`scripts/validation/check-planning-build-policy.sh`](../../scripts/validation/check-planning-build-policy.sh)`#L22-L23,L98-L109` hardcode `11-Skills/` in CI while providing **zero** CI checks for `pasta-*`.
  - Committed `11-Skills/` bundles violate current invariants: `repo-logs-and-docs-sync/SKILL.md:22,39` & `workflow-bug-fix-plan-and-logs/SKILL.md:20,29,42` archive plans directly without `03-mark-completed.md`; `filed-code-review-to-remediation/SKILL.md:28,34,36` orders phases by severity; `dirty-worktree-safe-publish/SKILL.md:28-31` auto-pushes unconditionally; `execute-and-confirm-plan/SKILL.md:44-48` sequences sync after the terminal gate; `workflow-plan-review-finalize/SKILL.md:35,43` hardcodes `project/plans/`.
- **Fix & Verification:** Decide whether to retire `11-Skills/` or banner each held `SKILL.md` as deprecated; remove machine-local `../Core-Knowledge/...` paths from public docs; migrate CI policy guards to `pasta-*` before removing `11-Skills/`; update all 7 `00-project/docs/` files.

### WS-21 · S1 · P1 · Medium × Likely — `pasta-*/SKILL.md` Live Behavioral Defects, Trigger Collisions & Bare Relative Paths

- **One-line impact:** The 10 live `pasta-*` routers can run in unrelated repos, perform silent mutations on read-only checks, skip consumer learnings checks with false greens, and break on unqualified relative paths.
- **Evidence (unchanged since 16:18 review, SHA-256 identical):**
  1. **Unfixed `F08–F13, F16`:** Non-terminal no-checkout fallback (`lines 15-17` of all 9 routers); inspection vs mutation conflation (`pasta-plan:25-31`, `pasta-build:25-31`, `pasta-done:4-8,21-36`); report-only routes inheriting fix/log bars (`pasta-debug:25-35`, `pasta-secure:25-35`); bare `check-learnings.sh` without `<metadata-root>/learnings` (`pasta-build:38`, `pasta-debug:34`, `pasta-secure:35`, `pasta-done:32`) checking `Workflow-Scripts/00-project/learnings` for a false green on consumer repos; bare `check-meta-logs.sh` without `--staged`/`--range` (`pasta-docs:38`, `pasta-ship:39`, exits `2`); `pasta-ship:31` checking `git diff --check` instead of `--cached --check` and routing to both `09-nextjs-react-update.md` and `05-review/00-dependencies.md`.
  2. **Trigger collisions:** `pasta-done/SKILL.md:3-8` omits `Workflow-Scripts` and collides 1:1 with `mark-completed`; `pasta-ship` collides internally & with `pasta-review` on Next.js upgrades; `pasta-build`/`pasta-plan`/`pasta-done` overlap on plan verification; `pasta-debug`/`pasta-secure` overlap on crash/auth bugs; `pasta-help` omits itself from its `"9 + 1"` table and assumes `/pasta-help` across Codex (`$pasta-help`) and OpenCode (`@pasta-help`).
  3. **Portability:** ~30+ unqualified relative references omit `<workflow-scripts>/` across all 10 `SKILL.md` files, and Scope Guards omit single-level `../Workflow-Scripts/` sibling checkouts allowed by H02.
- **Fix & Verification:** Execute T3 Plan Phases 2–3 (Tasks 6–12): extract shared `pasta-contract.md` with explicit read-only vs mutating gates, fully qualify every `<workflow-scripts>/...` path, pass explicit `<metadata-root>/learnings` and `--staged`/`--range` flags, add `../` sibling resolution, and enforce with a new `check-workflow-skills.sh` CI guard.

### WS-22 · S1 · P1 · Medium × Likely — Broken Escaped-Root Links in `00-project/plans-completed/README.md` Masked by Link Validator

- **One-line impact:** Active navigation links in `00-project/plans-completed/README.md` escape the repository root and fail scoped link validation, while default CI link checks silently skip the entire directory.
- **Evidence:** [`00-project/plans-completed/README.md`](../plans-completed/README.md)`#L37` uses `../../../04-documentation/03-mark-completed.md` and `../../../00-Meta-Workflow/00-meta/plan-template.md#artifact-lifecycle-and-terminal-filing` (one `../` too many). Running `bash scripts/validation/check-active-markdown-links.sh` exits `0`, whereas `bash scripts/validation/check-active-markdown-links.sh --scope 00-project/plans-completed/README.md` exits **`1`** with two `(escapes repository root)` errors because [`scripts/validation/check-active-markdown-links.sh`](../../scripts/validation/check-active-markdown-links.sh)`#L191` skips `00-project/plans-completed/` wholesale instead of only archived category subfolders.
- **Fix & Verification:** Change `../../../` to `../../` in `00-project/plans-completed/README.md:37`, and narrow `skipPathPatterns` in `check-active-markdown-links.sh:191` so `plans-completed/README.md` and `plans-completed/index.md` are always checked in default mode.

### WS-23 · S1 · P1 · Medium × Likely — Sub-Agent Concurrency/Nesting Contradiction (12+Nested vs 6+Flat) & Unbounded Workflow Fan-Outs

- **One-line impact:** Loaded root rules permit 12 concurrent sub-agents including nested trees, while linked meta policies cap sessions at 6 flat agents and forbid nesting—and 9 workflows hardcode 10–15+ or unowned multi-write agents.
- **Evidence:**
  - [`AGENTS.md`](../../AGENTS.md)`#L8` & [`00-project/AGENTS.md`](../AGENTS.md)`#L8` allow `12 concurrent sub-agents per task, including any nested sub-agents`.
  - [`00-Meta-Workflow/00-meta/workflow-applicability.md`](../../00-Meta-Workflow/00-meta/workflow-applicability.md)`#L21,L25` & [`00-Meta-Workflow/00-meta/agent-spawning-policy.md`](../../00-Meta-Workflow/00-meta/agent-spawning-policy.md)`#L5-L14` enforce `No nested agent trees` and `total session cap at 6 agents` (also `00-project/docs/architecture/code-architecture.md:38`).
  - Workflows violating the 6-agent / sizing rules: `04-documentation/01-create-docs.md:109-124,153-169` (`Agent A`–`Agent M` = 13 writers), `04-documentation/02-sync-documentation.md:52-63` (unbounded), `06-security/01-security-review.md:39-55`, `06-security/02-security-fix.md:29-44,62-96` (multiple parallel writers with no non-overlapping ownership rule), `05-review/02-code-optimization.md:22-38`, `05-review/03-code-refactoring.md:24-40`, `03-debugging/01-bug-description.md:45-75`, `05-review/04-website-data-refactoring.md:40-63`, `00-project-setup/02-optimize-workflow-scripts.md:88-149`.
- **Fix & Verification:** Establish one unambiguous ceiling and nesting policy across `AGENTS.md`, `agent-spawning-policy.md`, and `workflow-applicability.md`; replace fixed `Agent N`/additive spawns in those 9 workflows with `workflow-applicability.md` sizing and strict write-ownership isolation.

### WS-24 · S2 · P1 · Medium × Likely — Contradictory Changelog, Troubleshooting & Plan-Filing Rules Across Governance Docs

- **One-line impact:** Agents reading `naming-conventions.md`, `glossary.md`, `plans/README.md`, or `README.md` produce misnamed log entries or bypass `03-mark-completed.md` when filing plans.
- **Evidence:**
  1. `00-project/AGENTS.md:43` logs changes to `Workflow-Scripts or 00-project/`, while `line 44` and `check-meta-logs.sh:38-42` scope strictly `outside 00-project/`.
  2. `00-Meta-Workflow/00-meta/naming-conventions.md:67` requires `<YYYY-MM-DD>-<category>-<short-title>.md`, while `lines 107-108` of the same file drop `<category>-` (`2026-04-04-fix-build-errors.md`), `glossary.md:77-78` drops both `-<type>-` and `-<category>-`, `naming-conventions.md:65` drops `YYYY-MM-DD-` on archived plans, and `naming-conventions.md:88` / `README.md:846` cite nonexistent `sync-documentation.md` / `bug-fix-workflow.md`.
  3. `00-project/plans/README.md:20` & `00-project/troubleshooting/README.md:71` tell agents to directly `move from plans/ to plans-completed/`, bypassing `04-documentation/03-mark-completed.md` (violating `TODO.md:7`), and `plans/README.md:18` sends reports to `plans/` instead of `research/`.
  4. `README.md:535` still instructs `Update CHANGELOG and TROUBLESHOOTING` (retired flat files); `00-project/changelog/README.md:54` omits `Notes`; `00-project/docs/data/README.md:41` omits `git` and `workflow` troubleshooting categories (18 of 20 actual entries) and omits `00-project/learnings/`.
- **Fix & Verification:** Align all 7 files to `00-project/docs/agents/changelog-and-troubleshooting.md` and `00-Meta-Workflow/00-meta/naming-conventions.md` (fixing lines `107-108`, `65`, `88` and `glossary.md:77-78`), remove direct-move instructions in `plans/README.md:20` and `troubleshooting/README.md:71`, and update `README.md:535` and `data/README.md:41`.

### WS-25 · S2 · P1 · Medium × Likely — Unsafe Git Commands (`git add .`, Unprompted `git push`, `rm -rf`) & Self-Blocking Template Grep

- **One-line impact:** Setup workflows tell agents to stage everything blindly (`git add .`), push unasked, delete legacy directories after `ls`, or grep the workflow template itself for unreplaced placeholders and halt.
- **Evidence:**
  - `00-project-setup/04-track-repos-and-agent-map.md:133-135,147-149` and `03-sync-workflow-scripts.md:583-585` instruct `git add . && git commit && git push` without secret scans or push consent.
  - `00-project-setup/07-migrate-project-structure.md:384,512,559` runs `git add .` right after creating backups, runs `rm -rf changelog troubleshooting plans plans-completed` after only `ls`, and tells users to `git stash pop` when `git stash` was never run.
  - `00-project-setup/01-setup-project.md:250,267` instructs `grep -n '<PROJECT_NAME>|...' "<WORKFLOWS_DIR>/00-project-setup/01-setup-project.md"` and `"Do not proceed until all placeholders are replaced"` — permanently halting setup or mutating the shared template.
- **Fix & Verification:** Replace `git add .` with explicit path staging + secret check; gate `git push` behind explicit user request; add `git status`/backup checks before `rm -rf`; aim `01-setup-project.md:250` at the generated consumer files, never `<WORKFLOWS_DIR>/...`.

### WS-26 · S2 · P1 · Medium × Likely — `check-meta-logs.sh` & `check-learnings.sh` Validator Bypasses

- **One-line impact:** Commits and learnings indexes with missing logs, deleted entries, empty rule text, or `..` path traversal can pass `check-meta-logs.sh` and `check-learnings.sh` with exit `0`.
- **Evidence:**
  - [`scripts/validation/check-meta-logs.sh`](../../scripts/validation/check-meta-logs.sh)`#L43-L72,L80-L88`: invalid `--range` or flag-like `$range` inside `< <(git rev-list ...)` fails silently, leaving `errors=0` and exiting `0`; deleting (`D`) any changelog entry sets `cl_touched=1` and satisfies Rule 1; adding a blank line to `index.md` satisfies `cl_index`/`ts_index`; adding 2 `fixed/*.md` files with 1 troubleshooting entry passes; `grep -qF "$WAIVER"` matches inside code fences without `— <reason>`; missing `-c core.quotePath=false` breaks non-ASCII paths.
  - [`scripts/validation/check-learnings.sh`](../../scripts/validation/check-learnings.sh)`#L19,L34,L45-L79`: `ACTIVE` with no `;` makes `${status#*;}` expand to `"ACTIVE"` (non-empty), passing `ACTIVE` rows with zero rule text; `file` = `workflow/../code/2026-10-13-workflow-foo.md` passes `[ "${file%%/*}" = "workflow" ]` and `basename` regex; `grep '^| 20'` silently ignores malformed non-`20` rows; `grep -qF "| $rel |"` false-fails on padded table cells; `"$DIR"/*/*.md` misses deeper nesting.
- **Fix & Verification:** Capture `commits=$(git rev-list ...)` before the loop, restrict `cl_touched` to `A|M`, verify entry links inside `index.md`, anchor `WAIVER`, add `-c core.quotePath=false`; in `check-learnings.sh`, require `[[ "$status" == *";"* ]]` for `ACTIVE`, validate full `^$cat/YYYY-MM-DD-$cat-...` path, parse all table rows, and add negative tests for every bypass.

### WS-27 · S2 · P1 · Medium × Likely — `check-plan.sh` & `scripts/hooks/pre-commit` Validator Bypasses & `awk` Injection

- **One-line impact:** Malformed plan headers, non-canonical checkboxes, unstaged fixes in `learnings/`/`policy`, and filenames containing `=` bypass `pre-commit` and `check-plan.sh`.
- **Evidence:**
  - [`scripts/hooks/pre-commit`](../../scripts/hooks/pre-commit)`#L9-L17,L41-L44`: only calls `check-plan.sh` when `grep -qE '^[[:space:]]*\*\*Tier:\*\*[[:space:]]+T[123][[:space:]]*$'` matches — silently skipping malformed Tiers (`T4`, `T1 (draft)`) or removed Tier headers in `plans-completed/`; does not verify staged vs working-tree parity for `00-project/learnings/` or policy scripts.
  - [`scripts/validation/check-plan.sh`](../../scripts/validation/check-plan.sh)`#L72,L105,L130,L210,L234,L283-L307,L437`: passing `"$plan"` as an `awk` file arg causes filenames containing `=` (`in_fence=1.md`) to act as variable assignments (verified on macOS `awk`); `# Heading` (`lines 302-307`) fails to reset `in_tasks` and `in_decision`; non-canonical markers like `[done]`, `[v]`, `[*]` evade `noncanonical_tick` and `--state`; `index(line, "Open:")` matches `ReOpen: pending` ahead of `Open: invalid`; `has_field` matches prose; fence closing ignores fence length (`4` vs `3` backticks).
- **Fix & Verification:** Read via `awk ... < "$plan"`, reset `in_tasks = 0; in_decision = 0` on H1, reject any `[...]` marker other than `" "`/`"✅"`, track fence length, match `(^|[[:space:]])Open:`, and trigger `pre-commit` on any `^\*\*Tier` line + stage-parity checks.

### WS-28 · S2 · P1 · Medium × Likely — CI `.github/workflows/validation.yml` Coverage Gaps, `BASE_SHA` Fallback & Doc Count Drift

- **One-line impact:** Broken `check-learnings.sh`, broken `health-check-selftest.sh`, new `pasta-*` skills, and multi-commit pushes on new branches bypass CI silently, while repo docs advertise contradictory script counts (5 vs 6 vs 8 vs 14 vs 21).
- **Evidence:**
  - [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml)`#L3-L15,L34-L83`: omits `check-learnings.sh`, `check-learnings-selftest.sh`, `health-check-selftest.sh`, `check-completion-chain-policy-selftest.sh` (which introduces an undocumented `python3` dependency), `check-plan.sh`, and any `pasta-*` checks; triggers only on `main`/`v1.8*` (missing `v1.9*`/`v2.*`); `BASE_SHA` falls back to `HEAD~1` when `github.event.before` is all-zeros (new branch) or missing (force-push), skipping earlier commits and crashing on 1-commit branches.
  - Six validation scripts are committed as mode `100644` (`check-active-markdown-links-selftest.sh`, `check-artifact-filing-selftest.sh`, `check-artifact-lifecycle-policy{-selftest,}.sh`, `health-check{-selftest,}.sh`).
  - Docs contradict each other on suite size: `User-Manual/README.md:513` & `00-project/docs/{architecture/*,code/modules.md}` claim **5**; `00-project/docs/README.md:31` vs `:56` says **six** vs **Five**; `deployment/README.md:90` says **6**; `scripts/README.md:30` & `testing/README.md:17` say **8** (actual: **14** in CI, **21** local, **24** on `origin/v1.82`).
- **Fix & Verification:** Wire missing validators/selftests into `validation.yml`, compute `BASE_SHA` via `git merge-base origin/main HEAD`, broaden branch filter (`v*`), `chmod +x` the 6 scripts, and centralize the validator inventory.

### WS-29 · S2 · P1 · Medium × Likely — Broken Handoffs & Missing Mandatory Gates Across Sibling Build/Fix/Close-Out Workflows

- **One-line impact:** Sibling workflows (`01-execution`, `02-bug-fix-workflow`, `02-security-fix`, `05-sustained-autonomous-execution`, `02-confirm-execution`, `03-mark-completed`) enforce inconsistent safety gates and conflict on `Open: partial`.
- **Evidence:**
  1. `03-debugging/02-bug-fix-workflow.md` & `06-security/02-security-fix.md` omit reading `ACTIVE` entries from `<metadata-root>/learnings/index.md` at intake (unlike `02-code-build/01-execution.md:45`).
  2. `03-debugging/02-bug-fix-workflow.md` has no repo-trust / untrusted-content gate before running commands (unlike `06-security/02-security-fix.md:20`).
  3. `06-security/02-security-fix.md` omits `Engineering Standards §4` (failing test before fix) and "skipped/blocked ≠ success" (`01-execution.md:36`).
  4. `02-code-build/01-execution.md:82` restricts logging to `(only for completed tasks that change or affect project code)`, contradicting `line 83` and `02-bug-fix-workflow.md:117`.
  5. `02-code-build/05-sustained-autonomous-execution.md:40-51` §4 loop omits `01-execution.md`'s Change Surface re-runs (`63`), per-phase `check-plan.sh --state` (`79`), `check-learnings.sh` (`89`), and fallback turn/failure-streak stop caps.
  6. `02-code-build/02-confirm-execution.md:97` & `04-documentation/03-mark-completed.md:168-169,179` reference `Open: partial` / contradict `Open: pending` vs `blocked` for `Package filing: PARTIAL`, whereas `check-plan.sh:132` strictly requires `pending|blocked|deferred|retired`.
- **Fix & Verification:** Harmonize intake (`ACTIVE` learnings + trust gate), verification (`Engineering Standards §4` + blocked≠success), log scope, §4 loop bounds, and standardize on `Open: blocked — Package filing: PARTIAL (...)` across `02-confirm-execution.md` and `03-mark-completed.md`.

### WS-30 · S2 · P1 · Medium × Likely — Review & Planning Contract Contradictions, Forbidden Rubric Fields & Root JSON Dumps

- **One-line impact:** Review workflows mis-score P0 blockers as P1, mandate forbidden SLA/trend records, order phases by priority instead of dependency/risk, and write untracked JSON dumps to repo root.
- **Evidence:**
  1. `05-review/01-code-review.md:90` Finding Template scores `High impact + Possible` as `P1`, directly contradicting `severity-priority-rubric.md:22` (`P0 blocker`).
  2. `05-review/briefs/identify-refactor-candidates.md:122,240,256,272` mandates scorer name, SLA, dispute resolution, and score distribution explicitly prohibited by `severity-priority-rubric.md:52-61`, and orders phases by priority (`P0–P3`) instead of dependency→risk (`04-website-data-refactoring.md:256-264`, `05-comprehensive-audit.md:399-407`, `00-project-setup/02-optimize-workflow-scripts.md:263-265`, `01-planning-and-organizing/02-finalise-plan.md:30` residual wording).
  3. `05-review/04-website-data-refactoring.md:342-419` vs `:618` contradicts itself on executing code changes vs planning-only, and omits `review-workflow-core.md`.
  4. `00-Meta-Workflow/00-meta/review-workflow-core.md:12` cites broken relative path `../00-Meta-Workflow/00-meta/severity-priority-rubric.md`, and `00-meta/README.md:17` marks archived `agent-flexibility-review.md` as `Active` while omitting `review-workflow-core.md`.
  5. `05-review/briefs/dependency-security-scan.md:38-44` writes `npm-dependency-tree.json` & `npm-audit.json` to repo root; `05-review/00-dependencies.md:440` & `05-comprehensive-audit.md:73` omit `YYYY-MM-DD-`, `plan-template.md`, `## Artifact lifecycle`, and `--require-tier`.
- **Fix & Verification:** Fix `01-code-review.md:90`, strip forbidden SLA/distribution mandates and align phase ordering to dependency→risk, frame `04-website-data-refactoring.md` Phases 4–5 as a generated plan template, fix `review-workflow-core.md:12` & `00-meta/README.md`, redirect JSON scans to `mktemp -d`, and enforce `plan-template.md` in `00-dependencies.md` Mode 5.

### WS-31 · S2 · P1 · Medium × Likely — Migration Index Corruption, Competing `CHANGELOG.md`, Unpinned Credentialed MCP & `printf` Bug

- **One-line impact:** Structure migrations produce broken changelog links and fail H09; doc workflows create forbidden root `CHANGELOG.md` files; MCP setup runs unpinned `@latest` packages with plaintext tokens; statusline script has a `printf` format-string bug.
- **Evidence:**
  1. `00-project-setup/07-migrate-project-structure.md:86-101,551` & `01-setup-project.md:127` format changelog index links with `project/changelog/fixed/...` targets (resolving inside `project/changelog/` to `project/changelog/project/changelog/...`), and `07` never creates `project/learnings/` (failing H09).
  2. `04-documentation/00-doc-templates.md:368-377`, `01-create-docs.md:40,58`, and `09-optional.md:40-46` tell agents to create root `CHANGELOG.md`, contradicting `01-setup-project.md:607`.
  3. `00-project-setup/05-mcp-and-config-setup.md:1,111-126,169,208-209,248,260-263` runs unpinned `npx -y` / `uvx` on credentialed servers (`NANANA_API_TOKEN`, `GOOGLE_OAUTH_CLIENT_SECRET`, `YOUTUBE_API_KEY`) despite its own rule at `:169`, stores plaintext tokens, hardcodes `zai-coding-plan/glm-5`, and breaks H1 with leading spaces at `:1`.
  4. `00-project-setup/10-claude-cache-statusline.md:95` runs `printf "$(whoami)@$(hostname -s):$(basename "$dir")"` (directory names with `%` break formatting).
- **Fix & Verification:** Fix relative index links & add `project/learnings/` to `07-migrate-project-structure.md`; align `04-documentation/` to `<metadata-root>/changelog/` first; pin `@<version>` and use `{env:VAR}` in `05-mcp-and-config-setup.md`; fix `printf '%s@%s:%s'` in `10-claude-cache-statusline.md:95`.

### WS-32 · S2 · P1 · Medium × Likely — Broken/Hallucinated Domain Guides, HTTP 503 Doc, Duplicate Doc & Broken `../09-11 Misc/` Paths

- **One-line impact:** Multiple technical and deployment guides contain fabricated CLI tools, HTTP 503 error pages, overwritten docs, broken internal directory paths, and non-existent framework APIs.
- **Evidence:**
  1. [`07-deployment/02-ai-studio-to-desktop.md`](../../07-deployment/02-ai-studio-to-desktop.md) (`2,253 lines`): claims Google AI Studio is "formerly Google Colab", instructs `npx universal-portability` (fabricated npm package + GitHub repo), uses `declare -A` (crashes macOS Bash 3.2), and calls `sys.argv[1]` with no CLI args (`IndexError`) + `os.makedirs('')` (`FileNotFoundError`).
  2. [`10-technical-docs/Gemini/Live/live-api.md`](../../10-technical-docs/Gemini/Live/live-api.md)`#L1` is literally 28 bytes: `<h1>Service Unavailable</h1>`.
  3. [`10-technical-docs/Gemini/Thinking/thought-signatures.md`](../../10-technical-docs/Gemini/Thinking/thought-signatures.md) has the exact SHA-256 (`ee10db4b...`) of `thinking.md` — Thought Signatures content is completely missing.
  4. [`07-deployment/README.md`](../../07-deployment/README.md)`#L18-L19,L30` points Firebase, Nginx, and Next.js routes to nonexistent `../09-11 Misc/` (actual files live in `../08-API-Integration/`).
  5. [`07-deployment/08-port-relocation/browser-auto-open.md`](../../07-deployment/08-port-relocation/browser-auto-open.md)`#L67-L79,L124-L127,L174-L176` & `port-management-guide.md:141,321-335` invent invalid Vite `open: { browser }`/`open: ['chrome']`, nonexistent Next.js `devServer: { open: true }`, and wrong SvelteKit `svelte.config.js` `server`, while `PORT=3000 npm run dev` is ignored by their own Vite config.
  6. [`08-API-Integration/01-genkit/genkit-integration-guide.md`](../../08-API-Integration/01-genkit/genkit-integration-guide.md)`#L26,L81,L125-L151,L313-L353` mixes `@genkit-ai/google-ai` vs `google-genai` and uses broken `flow`/`gemini25Flash.generate` contradicted by its own footer (`ai.defineFlow`/`ai.generate`); [`08-API-Integration/02-AI-SDK/ai-sdk-integration-v2.md`](../../08-API-Integration/02-AI-SDK/ai-sdk-integration-v2.md)`#L30,L44` teaches removed `StreamingTextResponse`.
- **Fix & Verification:** Delete or rewrite `02-ai-studio-to-desktop.md`; delete/re-fetch `live-api.md` and `thought-signatures.md`; move `09`/`10`/`11` from `08-API-Integration/` into `07-deployment/` and fix `07-deployment/README.md`; correct `browser-auto-open.md`, `port-management-guide.md`, `genkit-integration-guide.md`, and `ai-sdk-integration-v2.md`.

---

## P2 Findings — Next Sprint (`WS-33` through `WS-42`)

### WS-33 · S2 · P2 · Medium × Possible — Active Version-Line Drift (`v1.8` vs `v1.81` vs `v1.82`) & Missing `VERSION` File Locally

- **Evidence:** Current branch & `origin/v1.82:VERSION` declare **`v1.82`**, yet [`00-project/AGENTS.md`](../AGENTS.md)`#L54`, [`00-project/docs/agents/repository-map.md`](../docs/agents/repository-map.md)`#L7`, [`00-project/docs/README.md`](../docs/README.md)`#L4,L59`, and [`00-project/docs/deployment/README.md`](../docs/deployment/README.md)`#L82` still declare `v1.81` active, while `00-project/docs/testing/README.md:25` names `origin/v1.82` directly. Upstream `VERSION` (`47cd99d`) is unpulled locally.
- **Fix:** Pull `VERSION` from `origin/v1.82` and replace all hardcoded active-branch numbers in docs with a reference to `VERSION` (or `git symbolic-ref --short HEAD`).

### WS-34 · S2 · P2 · Medium × Possible — `health-check.sh` Remaining Logic Bugs (Negated `.gitignore`, Symlink Repair Path, `./`, Header Prepend)

- **Evidence:** [`scripts/validation/health-check.sh`](../../scripts/validation/health-check.sh):
  1. `workflow_path_ignored_by_project` (`lines 187-193`) accepts exit `0` from `git check-ignore -v` even when the matching `.gitignore` rule is a negation (`!Workflow-Scripts/`), causing a false PASS for H03.
  2. When `workflow_rel` is `Shared-Links/Workflow-Scripts` and `Shared-Links` is a symlink (`135-137, 333, 707`), H03 repair appends `$workflow_rel` instead of `$workflow_ignore_probe` (`Shared-Links`), leaving H03 failing after repair.
  3. Leading `./Workflow-Scripts` (`114-126`) passes validation but fails `.gitignore` matching.
  4. `write_header_content` (`735-739`) prepends a full `# Heading` + table header above an existing `index.md`'s original `# Heading`, detaching existing rows from the table header.
- **Fix:** Reject `!`-prefixed `check-ignore` matches and confirm with `check-ignore -q`; append `$workflow_ignore_probe`; reject leading `./`; insert missing table header immediately above the first data row without duplicating `# Heading`.

### WS-35 · S2 · P2 · Medium × Possible — `orchestrator-review.sh` Unbound `$2` Crash, Silent Missing `--prompt` Fallback & Broken Non-`jq` JSON

- **Evidence:** [`00-Meta-Workflow/00-orchestrator/orchestrator-review.sh`](../../00-Meta-Workflow/00-orchestrator/orchestrator-review.sh): `-m/-o/-t/-f/-p` (`92-111`) do `VAR="$2"; shift 2` without `[ $# -ge 2 ]` (crashes under `set -u`); missing `-p` file (`194-197`) silently falls back to the default prompt; `_sanitize()` (`338-353`) uses `echo` (`-n`/`-e` hazard) and omits newline/tab/control escaping; [`00-Meta-Workflow/00-orchestrator/README.md`](../../00-Meta-Workflow/00-orchestrator/README.md)`#L136-L138` documents `REVIEW_MODEL`/`OUTPUT_DIR`/`TIMEOUT_MINUTES` env vars that `orchestrator-review.sh` never reads; `orchestrator-plan-review.md:122,188-215` cites nonexistent `Workflow-Scripts/orchestrator/orchestrator-review.sh` and exits early under `set -e`.
- **Fix:** Guard argument counts (`[ $# -ge 2 ]`), fail closed on unreadable `--prompt`, use `node` for JSON fallback (already a repo requirement), honor documented env vars or update `README.md` & `orchestrator-plan-review.md`.

### WS-36 · S2 · P2 · Medium × Possible — Selftest `/tmp` & Live-SSH Dependencies, Trap Bug & Link-Checker Parser Gaps

- **Evidence:**
  1. `scripts/validation/check-sync-workflow-scripts.sh:33-34,44-47` & `check-update-workflows.sh:61,65,70` write to predictable `/tmp/*.out` paths instead of their existing `$temp_dir`, `check-sync-workflow-scripts.sh` fails on any machine with working GitHub SSH access (attempts live `git fetch origin` against `git@github.com:Rebooted-Dev/Workflow-Scripts.git`), and `check-update-workflows.sh:61` hardcodes `/usr/bin/git`.
  2. `scripts/validation/check-orchestrator-review.sh:117-127` declares `local temp_dir` inside `main()` with `trap 'rm -rf "$temp_dir"' EXIT`, causing an `unbound variable` crash on failure.
  3. `scripts/validation/check-active-markdown-links.sh:188-195,236-238,316-328` `stripFencedCode` ignores `~~~` fences, fence lengths (4-backtick vs 3-backtick), and inline code spans; `linkPattern` fails on titles, `<...>` paths, and `?query` strings; `walkScoped` silently ignores dangling symlinks; `skipPathPatterns` hardcodes stale `Drag-Free-v2`.
- **Fix:** Move `/tmp/*.out` into `$temp_dir`, set `GIT_SSH_COMMAND=/usr/bin/false`, resolve `REAL_GIT`, make `temp_dir` global in `check-orchestrator-review.sh`, and harden `check-active-markdown-links.sh` fence/target/symlink handling.

### WS-37 · S2 · P2 · Medium × Possible — Firebase/Next.js Hardening, Wrong Token-Caching Definition, Stale AI SDK Scrapes, `@ai-sdk-image-generation` Bugs, Broken SEO Scripts & Electron Drift

- **Evidence:**
  - `08-API-Integration/10-firebase-setup.md:49-67` omits `firebase.json` security/cache `headers`; `09-nextjs-react-update.md:30,85-86,98` advises `next@latest`, `rm -rf node_modules package-lock.json`, and `--legacy-peer-deps`.
  - `08-API-Integration/gemini-token-caching-analysis.md:11-50` confuses response caching with Gemini Context/Token Caching and recommends sunset `Vercel KV`.
  - `08-API-Integration/02-AI-SDK/service-providers/{fal,google,openai,openrouter,xai}.md` cite EOL `@google/generative-ai`, retired `gemini-1.5-*`/`grok-beta`/`dall-e-2`, deprecated `experimental_generateImage` (contradicting `src-core/@ai-sdk-image-generation/src/core/generator.ts:5`), 13 broken `/docs/...` links, and raw MDX tags.
  - `src-core/@ai-sdk-image-generation/` registers `gemini-2.5-flash-image-preview` under `google.image()` (`registry.ts:82`), supplies DALL-E sizes to `gpt-image-1` (`registry.ts:21`), omits `fal.config` key in `getFalClient()` (`fal.ts:37-44`), uses `~` in `dotenv.config` (`test-fal.js:11`), and silently falls back to different paid providers (`generator.ts:255-288`).
  - `12-SEO-GEO-checklist/02-semi-automated-tasks.md:208,222-223` misses pretty-printed `"severity": "critical"` in `npm audit` and crashes `[ "$LCP" -gt 2500 ]` on float values; `01-fully-automated-tasks.md:192` uses wrong IndexNow path `/.well-known/indexnow`; `07-deployment/07-seo-..._1cca3e93.plan.md:150-152` puts `Applebot-Extended` and `ClaudeBot` on the allow-citation list.
  - `07-deployment/01a:1042,1094` (`APPLE_ID_PASSWORD`, `"Reduce default height (e.g., 1100 instead of 900)"`) vs `01b:92,717,744,755,1202-1203` (`APPLE_APP_SPECIFIC_PASSWORD`, wrong Mac App Store notarization comment, `outDir` inside excluded `dist/`, reversed changelog dates, leaked `Flash UI Idea Generator` refs).
- **Fix:** Harden Firebase/Next.js guides, remove/rewrite the Sermonator token-caching memo, replace scraped MDX provider mirrors with `ai-sdk.dev` links, extract and fix `@ai-sdk-image-generation` in its own repo, fix `12-SEO-GEO-checklist` `jq` queries & IndexNow path, and reconcile `01a`/`01b`.

### WS-38 · S2 · P2 · Medium × Possible — `00-project/` Self-Compliance Gaps Against Workflow-Scripts' Own Rules

- **Evidence:** `00-project/KIV/` is documented in 4 files (`00-project/README.md:17`, `plans/README.md:7`, `repository-map.md:65`, `file-map.md:46`) but missing on disk; `00-project/troubleshooting/{build,runtime,data}/` required by H10 are missing on disk; two 2026-09-27 entries sit in undocumented `00-project/changelog/plan/` (singular) while `changelog/plans/` sits empty; `00-project/learnings/README.md:10,79,92` tells agents to promote verified facts to `PROJECT.md` (which does not exist in `Workflow-Scripts`); `00-project/AGENTS.md` is 63 lines (exceeding H08's 40-line cap) and duplicates root `AGENTS.md`.
- **Fix:** Add `.gitkeep` to `00-project/KIV/` (or remove from docs) and `troubleshooting/{build,runtime,data}/`, merge `changelog/plan/` into `changelog/plans/`, align `learnings/README.md` with `00-project/docs/agents/repository-map.md` (or add a slim `PROJECT.md`), and trim `00-project/AGENTS.md` below 40 lines.

### WS-39 · S2 · P2 · Medium × Possible — Shadow `00-Meta-Workflow/` Meta Hierarchy & Stale/Misfiled `00-project/plans/` & `TODO.md`

- **Evidence:**
  - `00-Meta-Workflow/00-plans-completed/index.md` lacks a retired banner, omits its 3rd file (`2026-02-28-implementation-plan-workflow-scripts-remediation.md`), `00-docs/README.md:30-31` and root `README.md:897-900` still treat `00-Meta-Workflow/00-plans*` as active while omitting `00-project/`, and `00-docs/gpt-5.6-prompting-guide.md` is unindexed with a duplicate H1.
  - `00-project/plans/` contains non-plan files: `workflow-enhancements/robot-crawlers.md` (54-line Cloudflare WAF clip), `pstack-multi.md` (research note), and 3 `Drag-Free-v2/*-survey-*.md` reports (belong in `research/`). `agents-patches/agent-learnings-proposal.md` (adopted 2026-10-13) was never archived; `claude-cache.md` lacks a date prefix and `TODO.md` entry.
  - `00-project/plans/TODO.md` lists two already-completed `[✅]` plans under `## Active` (`lines 18, 42`), duplicates `Flash-UI` (`27`/`33`) and `Standalone ADRs` (`26`/`34`), omits `Drag-Free-v2/` and `deep-review-plans/` path prefixes (`37, 40`), and proposes `05-review/05-deep-review.md` colliding with existing `05-review/05-comprehensive-audit.md`.
- **Fix:** Retire `00-Meta-Workflow/00-plans-completed/index.md` (or migrate its 3 plans per `TODO.md:39`), point `00-docs/README.md` & `README.md` to `00-project/`, move non-plans to `research/`/`KIV/`, archive `agent-learnings-proposal.md`, and clean up `TODO.md` (changing `05-deep-review.md` to `06-deep-review.md`).

### WS-40 · S2 · P2 · Medium × Possible — Sync Model Gaps, Leftover `GEMINI.md` Rules, Broken Anchors & Truncated/Orphaned Templates

- **Evidence:**
  - `SHARING_AND_SYNC.md:117-122` warns that symlinked `Workflow-Scripts` checkouts require `.gitignore` without a trailing slash (`Workflow-Scripts`, not `Workflow-Scripts/`), but `README.md:15`, `User-Manual/README.md:39,550`, and `00-project/docs/` omit this trap.
  - Commit `5e020d0` removed `GEMINI.md`, yet `00-project-setup/README.md:57` and `00-project-setup/skills/README.md:53` still instruct `"thin CLAUDE.md/GEMINI.md that import both"` (also breaking subfolder loading per ACTIVE learning `2026-10-13-facts-imports-outside-cwd-need-approval.md`).
  - `00-project/docs/testing/README.md:43,46` & `code/modules.md:66` cite nonexistent `@ai-sdk/image-generation` (slash) instead of `@ai-sdk-image-generation` (hyphen); `06-security/README.md:70` cites `09-nextjs-react-update.md` as an RCE patch guide (no RCE content).
  - Broken internal links/anchors: `00-project-setup/01-setup-project.md:1407` (`#45-migrating-...`), `07-migrate-project-structure.md:291` (`#284-...`), `01-setup-project.md:1303` (points plan review to `05-review/01-code-review.md`, which excludes `plans/`), `00-project-setup/08-kaparthy-template.md:46-60` (truncated mid-fence, misspelled, unindexed), and `08-kaparthy-template.md` / `fable-token-savings.md` / `12-SEO-GEO-checklist/02..03` orphaned from `pasta-*`.
- **Fix:** Document the symlink `.gitignore` rule in `User-Manual/README.md`, remove leftover `GEMINI.md`/`@`-import text, fix `@ai-sdk-image-generation` and `06-security/README.md:70`, repair the anchors and `:1303` route, complete or remove `08-kaparthy-template.md`, and wire orphaned guides into `pasta-*`.

### WS-41 · S2 · P2 · Medium × Possible — Hardcoded Personal Paths, App-Specific Skill Leakage & Non-Portable Model/Subagent Assumptions

- **Evidence:** Personal workstation/project references embedded in shared workflows: `09-seo-skill-setup.md:3,5,43,69,77,83,114-115` (`/Users/jesse/.local/bin/seo`, `Jesse's Mac`, `Core-Knowledge/Tech-notes/...`, `Hyper-Pasta-Dev/...`, `~/.hermes/node/bin/node`); `03-sync-workflow-scripts.md:257-259,301` & `10-claude-cache-statusline.md:200,340` (`/Volumes/Skynet/...`); `06-skills-setup.md:118,592` (`Info-Visualizer`); `04-documentation/03-mark-completed.md:213` (`The Sermonator`); `01-planning-and-organizing/00-research-and-plan.md:85` (internal `05-run-astra-instruction-evaluation.md:15`); `11-Skills/2026-05-24-...scan.md:4,160,269` (`/Users/jessesng/.../Flash-UI-Idea-Generator` + broken paths); 6 of 14 `11-Skills/*` bundles are app-specific bot/provider skills; `00-Meta-Workflow/00-token-efficiency/fable-token-savings.md` hardcodes `~/.claude/skills/`, `Fable 5`/`GLM 5.2`, unshipped `reviewer`/`implementer` subagents, and a "Caveman Mode" conflicting with mandatory rationale output; `pasta-*` lacks `agents/openai.yaml` (`allow_implicit_invocation: false` for `pasta-help`).
- **Fix:** Replace personal paths/project names with generic placeholders, prune/relocate the 6 app-specific `11-Skills/` bundles, mark `fable-token-savings.md` as a user-local profile subordinate to workflow evidence contracts, and add `agents/openai.yaml` to `pasta-*` if Codex CLI is supported.

### WS-42 · S2 · P2 · Medium × Possible — Entrypoint Context-Window Bloat, DRY Violations & Map Staleness

- **Evidence:** `00-project-setup/01-setup-project.md` is **1,492 lines / 101 KB (~25.3k tokens)** repeating directory/archival instructions 5+ times; `06-skills-setup.md` is **805 lines / 65 KB (~16.3k tokens)** with unmaintained `"Ranks 179–250: fill from..."` stubs and `beta` branch references (`line 659`); `README.md` is **994 lines / 37.8 KB (~9.4k tokens)** with a directory tree (`870-963`) omitting `AGENTS.md`, `CLAUDE.md`, `User-Manual/`, `00-project/`, `.github/`, `00-project-setup/10..14` + `skills/`, `02-code-build/05`, and `00-token-efficiency/`; `User-Manual/README.md` is **565 lines / 31.9 KB (~8.0k tokens)** duplicating `README.md`; `00-project/docs/architecture/file-map.md:50` claims `00-project-setup/` has 7 workflows instead of 14 + `skills/`. Directly contradicts `engineering-standards.md §2` and `gpt-5.6-prompting-guide.md:9`.
- **Fix:** Slim root `README.md` to ~150 lines linking `User-Manual/README.md` and stage READMEs; extract `01-setup-project.md` verbatim templates into referenced files; prune stale Top-250 stubs in `06-skills-setup.md`; sync `file-map.md`.

---

## P3 Findings — Backlog (`WS-43` through `WS-46`)

### WS-43 · S3 · P3 · Low × Possible — Committed Backups, Duplicate Incident Notes, UUID Cursor Plans & Embedded Lockfile Bloat

- **Evidence:** Tracked artifacts that dilute `Workflow-Scripts` and belong in Git history or dedicated repos: `08-API-Integration/backups/2026-01-21/01-genkit/` (24 KB deleted docs); duplicate `08-API-Integration/2026-06-03-higgsfield-mcp-connect-auth-reconnect-technical-note.md` (violating `03-higgsfield-mcp:179` and citing nonexistent Podcast Studio changelog rows); `07-deployment/07-seo-..._1cca3e93.plan.md` (UUID Cursor plan); `07-deployment/08b-DEPLOYMENT_OPTIMIZATION_REPORT.md` & `08-API-Integration/OPTIMIZATION_HISTORY.md` (stale one-off 2026-01 reports citing nonexistent files); `08-API-Integration/02-AI-SDK/src-core/@ai-sdk-image-generation/` (32 files + 96 KB `package-lock.json` squatting `@ai-sdk/image-generation`).
- **Fix:** Delete historical backups/reports/UUID plans (retained in Git history), extract `@ai-sdk-image-generation` to its own repo, and keep `03-higgsfield-mcp/` concise and host-agnostic.

### WS-44 · S3 · P3 · Low × Possible — `.gitignore` Gaps, `.DS_Store` Pollution, Index Status Drift & Missing Local Stage READMEs

- **Evidence:** `.gitignore` omits `*.reviews/` (created by `orchestrator-review.sh`) and `.claude/settings.local.json`; 10 untracked `.DS_Store` files sit in the working tree including `00-project-setup/skills/.DS_Store` (copy-mode leakage risk); `00-project/troubleshooting/index.md` uses non-standard `FIXED` (`line 8`), lowercase `resolved` (`lines 11-27`), and stale `pending` status (`line 16`); `00-project/learnings/facts/2026-10-13-facts-imports-outside-cwd-need-approval.md:26` still calls its superseded sibling `ACTIVE`; `README.md:965` claims every directory has a `README.md` (and has a double `---` at `967-969`), whereas `00-Meta-Workflow/`, `10-technical-docs/`, and `12-SEO-GEO-checklist/` lack `README.md` locally (fixed upstream in `675b71a`).
- **Fix:** Add `*.reviews/` and `.claude/settings.local.json` to `.gitignore`, clean `.DS_Store` files (and exclude them in copy installers), normalize `troubleshooting/index.md` statuses to `RESOLVED`, update the stale note in `2026-10-13-facts-imports-outside-cwd-need-approval.md:26`, and pull `origin/v1.82`.

### WS-45 · S3 · P3 · Low × Possible — Setup Index & `scripts/README.md` Documentation Drift

- **Evidence:** `00-project-setup/README.md:11-12` duplicates the `12-health-check.md` row, omits `07-migrate-project-structure.md` and `08-kaparthy-template.md`, and `line 126` describes Mode A/B/C for `14-pasta-skills-setup.md` (which has only Mode A/B); `scripts/README.md:28-48` lists only 8 of 21 validation scripts, omits the `python3` requirement introduced by `check-completion-chain-policy-selftest.sh:11`, and states `pre-commit` runs only `check-meta-logs.sh --staged` (it runs 6 validators).
- **Fix:** Deduplicate/update `00-project-setup/README.md` and update `scripts/README.md` to reflect all validators, hooks, and prerequisites.

### WS-46 · S3 · P3 · Low × Possible — Policy Validator Defense-in-Depth & Minor Workflow Formatting Polish

- **Evidence:** `check-artifact-lifecycle-policy.sh:43,55,93,295-298` falls back to `DEFAULT_ROOT` on `--root ""`, toggles `in_fence` without matching fence char, and checks lowercase `"record"` in `bad_order`; `check-completion-chain-policy.sh`, `check-review-workflow-policy.sh`, and `check-planning-build-policy.sh` let negative `grep` checks pass silently if target files/dirs are missing; `05-review/briefs/identify-refactor-candidates.md:289-366` retains a 78-line 2026-07-20 addendum; `04-documentation/README.md:112`, `06-security/README.md:45-53`, `00-meta/{workflow-applicability.md:40-41,glossary.md:112}`, `02-code-build/README.md:17-53`, and `12-SEO-GEO-checklist/03-manual-human-tasks.md:194,261,273,319` have minor formatting/nav drift.
- **Fix:** Fail closed on `--root ""` and missing policy files; prune historical addendum and fix minor navigation/Markdown table polish.

---

## Prioritized Remediation Roadmap (Dependency-Ordered Waves)

1. **Wave 0 — Immediate Containment (`WS-01`, `WS-02`, `WS-05`, `WS-11`) — ✅ RESOLVED (2026-12-18):**
   - Removed all 60 premature global `pasta-*` installs (`WS-01`) while preserving `mark-completed` and `.system/`.
   - Withdrew inline write/uninstall Bash blocks from `00-project-setup/14-pasta-skills-setup.md` and marked it `DRAFT / INSPECTION-ONLY` (`WS-05`).
   - Removed `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/` client PII and scrubbed clinic specifics (`WS-02`). *(Human-gated: rewrite Git history if pushing to a public or shared remote.)*
   - Enabled `git config core.hooksPath scripts/hooks` and fast-forwarded `v1.82` cleanly to `origin/v1.82` (`f0c0347`) while preserving all local `2026-12-18` drafts (`WS-11`).
2. **Wave 1 — Critical Tooling, Security & Core Template Fixes (`WS-03`, `WS-04`, `WS-06`–`WS-10`, `WS-12`–`WS-14`) — ✅ RESOLVED (2026-12-18):**
   - Fixed `health-check.sh` H06 `AGENTS.md` doubling (`WS-06`), Linux `stat`/`script` portability, and selftest fixtures + `.gitkeep` (`WS-09`).
   - Fixed `orchestrator-review.sh` `--timeout` RCE (`WS-04`) and `--focus` traversal (`WS-07`) with negative regression tests.
   - Fixed `pull-workflows.sh` & `update-workflows.sh` physical Git-root guard and detached-HEAD guard (`WS-08`) with regression tests.
   - Fixed Electron `01a` `app://` path traversal + `sandbox: true`/navigation guards (`WS-03`) and `01b` fork bomb / `0.0.0.0` / `app.asar` `cwd` (`WS-10`).
   - Fixed `01-setup-project.md` (`ACTIVE` approval, `agent-spawning-policy.md` cap, obsolete `2.8` removal & `2.6.3` renumber) (`WS-12`), `03-sync-workflow-scripts.md` Bash crashes (`WS-13`), and the legacy-plan `--require-tier` deadlock (`WS-14`).
3. **Wave 2 — Validators, CI, Skills Architecture & Core Workflow Coherence (P1):**
   - Harden `sync-workflow-scripts.sh` (`WS-15`) and headless AI CLI sandboxing (`WS-16`).
   - Close `check-meta-logs.sh`, `check-learnings.sh`, `check-plan.sh`, and `pre-commit` bypasses (`WS-26`, `WS-27`), fix `00-project/plans-completed/README.md:37` + link-checker skip scope (`WS-22`), wire omitted validators into CI + `chmod +x` (`WS-28`).
   - Resolve skills fragmentation (`06-skills-setup.md` clash packs, `11-Skills/` disposition & CI guard migration, `pasta-*` T3 Phases 1–4 installer + `pasta-contract.md` + `check-workflow-skills.sh`) (`WS-19`, `WS-20`, `WS-21`).
   - Reconcile sub-agent concurrency/nesting (`WS-23`), logging/naming (`WS-24`), unsafe git/Step 0 grep (`WS-25`), sibling build/fix/review/migration gates (`WS-29`, `WS-30`, `WS-31`), and domain guide security/vaporware defects (`WS-17`, `WS-18`, `WS-32`).
4. **Wave 3 — Structural Hygiene & De-bloating (P2–P3):**
   - Execute `WS-33` through `WS-46`: pull `VERSION` and replace hardcoded `v1.81`/`v1.82` strings; fix remaining `health-check.sh`, `orchestrator-review.sh`, and selftest edge cases; harden Firebase/Next.js/AI SDK/SEO docs; fix `00-project/` and `00-Meta-Workflow/` structure + `TODO.md`; extract `@ai-sdk-image-generation` and delete committed backups/UUID plans; slim `README.md` and `01-setup-project.md`; clean `.DS_Store` and `.gitignore`.

---

## Verification & Evidence Ledger

### Repository & Hook State Observed (Read-Only)
- `git -C Shared-Links/Workflow-Scripts rev-parse HEAD` → `be4430a` (behind `origin/v1.82` `f0c0347` by 5 commits: `0ccc528`, `47cd99d`, `675b71a`, `622e3df`, `f0c0347`).
- `git config --get core.hooksPath` → unset (exit 1).
- Uncommitted working tree prior to filing this report: 10 modified tracked files, 20+ untracked files/dirs (`14-pasta-skills-setup.md`, 10 `pasta-*` skills, 6 changelog entries, 1 learning, 1 active T3 plan, 1 research doc, 1 archived review).

### Validation Commands Executed (Before Filing Report)
- `bash scripts/validation/check-active-markdown-links.sh` → Exit `0` (`Active markdown links OK` — masks `WS-22`).
- `bash scripts/validation/check-active-markdown-links.sh --scope 00-project/plans-completed/README.md` → **Exit `1`** (2 `(escapes repository root)` links at line 37).
- `bash scripts/validation/health-check-selftest.sh` → **Exit `1`** (`fatal: cannot change to '.../cases/healthy/Workflow-Scripts': No such file or directory`; `FAIL H02`, `FAIL H03`, `WARN H10`).
- `bash scripts/validation/check-agent-rules-load.sh` → **Exit `1`** (`✓ CLAUDE.md is a symlink to AGENTS.md`; `headless claude exited 1: Failed to authenticate`).
- `bash scripts/validation/check-learnings.sh` → Exit `0` (`25 rows, 25 entries` — masks missing tracked `code/` and `communication/` `.gitkeep`s on fresh clones).
- `check-learnings-selftest.sh`, `check-artifact-lifecycle-policy.sh`, `check-completion-chain-policy.sh`, `check-planning-build-policy.sh`, `check-review-workflow-policy.sh`, `check-orchestrator-review.sh`, `check-meta-logs-selftest.sh`, `check-plan-selftest.sh`, `check-sync-workflow-scripts.sh`, `check-update-workflows.sh`, `check-meta-logs.sh --range HEAD~10..HEAD`, `check-meta-logs.sh --range HEAD..origin/v1.82` → all exited `0`.

---

## P0 Remediation Ledger (2026-12-18)

All **14 P0 findings (`WS-01`–`WS-14`)** were remediated and verified on 2026-12-18; changes remain uncommitted in the `Workflow-Scripts` working tree for owner review (`git config core.hooksPath scripts/hooks` is enabled, and `HEAD` is synced to `origin/v1.82` @ `f0c0347`).

- **Paired logs:** [`../changelog/fixed/2026-12-18-fixed-p0-adversarial-review-remediation.md`](../changelog/fixed/2026-12-18-fixed-p0-adversarial-review-remediation.md) and [`../troubleshooting/workflow/2026-12-18-workflow-p0-adversarial-review-remediation.md`](../troubleshooting/workflow/2026-12-18-workflow-p0-adversarial-review-remediation.md).
- **New regression tests added:**
  - `scripts/validation/check-orchestrator-review.sh`: `run_invalid_timeout_cases` (`WS-04`) and `run_invalid_focus_cases` (`WS-07`) + global `TEMP_DIR` cleanup.
  - `scripts/validation/health-check-selftest.sh`: H06 `AGENTS.md` exact line-count (`+1`) and single-anchor/import assertions (`WS-06`) + portable `pty_run` (`WS-09`).
  - `scripts/validation/check-update-workflows.sh`: non-git subdirectory parent-repo refusal (`update-workflows.sh` & `pull-workflows.sh`) and detached-HEAD commit refusal (`WS-08`).
- **Remaining human-gated action from P0:** If `Workflow-Scripts` is ever pushed to a public or newly shared remote, rewrite Git history (e.g., `git filter-repo --path 12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard --invert-paths`) to purge `WS-02` historical commits.
- **Open scope:** P1 (`WS-15`–`WS-32`), P2 (`WS-33`–`WS-42`), and P3 (`WS-43`–`WS-46`) remain open and prioritized for Waves 2–3.
