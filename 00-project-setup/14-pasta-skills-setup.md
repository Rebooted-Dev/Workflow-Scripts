# Workflow: Set Up Pasta Workflow Skills in the Current Coding Harness

**Status:** DRAFT / INSPECTION-ONLY — Write, refresh, and uninstall paths are **blocked** pending the tested installer (`scripts/install-workflow-skills.sh`) in the active T3 execution plan.  
**Pre-rendered draft source:** [`00-project-setup/skills/pasta-*/SKILL.md`](./skills/README.md#pre-rendered-pasta--workflow-skills) (10 local skill bundles under active T3 review — **do not install globally or run mutation blocks until T3 Phases 1–4 complete**).  
**Companion design plan:** [`2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md) (T3).

## How to Invoke

Attach or point your agent in the **current host coding harness** to this file for **read-only Step 1 inspection only**:

```text
Follow Workflow-Scripts/00-project-setup/14-pasta-skills-setup.md Step 1
(read-only inspection only) to inspect the Workflow-Scripts checkout,
skills/pasta-* source count, and existing harness skill directories.

Workflow-Scripts checkout: <path to Workflow-Scripts>

Do NOT pull, install, refresh, or uninstall any skill files (mutation paths are blocked).
```

---

## Purpose & Operating Modes

This document defines inspection and upcoming installer wiring for the **10 `pasta-*` skills** (`pasta-setup`, `pasta-plan`, `pasta-build`, `pasta-debug`, `pasta-review`, `pasta-secure`, `pasta-docs`, `pasta-done`, `pasta-ship`, and user-invoked `pasta-help`) from `<WORKFLOWS_DIR>/00-project-setup/skills/pasta-*`.

| Mode | When it applies | Status |
|---|---|---|
| **Inspect only (Step 1)** | Check `<WORKFLOWS_DIR>`, `10/10` source files, and existing harness directories without writing | **Available (read-only)** |
| **Mode A — Fresh install** | Canonical `00-project-setup/skills/pasta-*` + tested installer exist; target lacks them | **BLOCKED** pending `scripts/install-workflow-skills.sh` (T3 Phases 1–4) |
| **Mode B — Refresh / verify / uninstall** | Harness already has `pasta-*` skills needing verification, refresh, or rollback | **BLOCKED** pending `scripts/install-workflow-skills.sh` (T3 Phases 1–4) |

> If `<WORKFLOWS_DIR>/00-project-setup/skills/pasta-*/SKILL.md` is missing or incomplete, **stop and report the missing source** to the user. Never auto-pull during inspection and never regenerate skill bundles ad-hoc.

---

## Permission Gate (Mandatory)

- **Only Step 1 is read-only.** Do not write into any `~/.` global harness directory, any `<PROJECT_PATH>` project-local skills directory, or remove standalone `~/.gemini/config/skills/mark-completed` without showing the exact target path(s) and receiving an explicit **yes** from the user.
- **Never touch protected or foreign directories:** never modify `~/.codex/skills/.system/` or any non-`pasta-*` skill (`code-review`, `seo`, `tdd`, `mark-completed` unless separately approved, etc.).
- **Do not touch `11-Skills/` during harness setup:** CI guards (`scripts/validation/check-completion-chain-policy.sh` and `scripts/validation/check-planning-build-policy.sh`) reference `11-Skills/` paths until migrated separately.

---

## Step 1: Detect Current Host Coding Harness & Inspect (Read-Only)

### 1A. Identify the current host coding harness

Determine which coding harness is running this session from your runtime/environment context (or ask if unclear), and look up its **user-global** and **project-local** skill directories below:

| Host coding harness | Current-harness user-global dir | Current-harness project-local dir | Default mode | Notes |
|---|---|---|---|---|
| **Antigravity** | `~/.gemini/config/skills/` | `<PROJECT_PATH>/.agents/skills/` | `link` | Check standalone `mark-completed` overlap |
| **Claude Code** | `~/.claude/skills/` | `<PROJECT_PATH>/.claude/skills/` | `link` | Start a new session to refresh skill index |
| **Codex** | `~/.codex/skills/` | `<PROJECT_PATH>/.agents/skills/` | `link` (verify) or `copy` | **Never touch `.system/`**; verify symlink discovery in Step 5 |
| **Cursor** | `~/.cursor/skills/` | `<PROJECT_PATH>/.cursor/skills/` | `link` | Start a new Agent session to refresh |
| **OpenCode** | `~/.config/opencode/skills/` | `<PROJECT_PATH>/.opencode/skills/` | `link` | Coexists with `/review-work`, `/debugging`, `/commit` |
| **Shared / unknown harness** | `~/.agents/skills/` | `<PROJECT_PATH>/.agents/skills/` | `link` | Universal cross-tool hub |

### 1B. Inspect checkout, pre-rendered source, and target directories (read-only)

```bash
# 1. Locate physical Workflow-Scripts checkout (pwd -P avoids symlink-alias split ownership)
for cand in "." "Workflow-Scripts" "Shared-Links/Workflow-Scripts" "workflows"; do
  if [ -d "$cand/00-project-setup/skills" ] && [ -d "$cand/01-planning-and-organizing" ]; then
    WORKFLOWS_DIR="$(cd "$cand" && pwd -P)"
    break
  fi
done
echo "WORKFLOWS_DIR=${WORKFLOWS_DIR:-NOT_FOUND}"

# 2. Verify all 10 pre-rendered skills exist in 00-project-setup/skills/
SRC_ROOT="$WORKFLOWS_DIR/00-project-setup/skills"
ls -1 "$SRC_ROOT"/pasta-*/SKILL.md 2>/dev/null | sort

# 3. Check current host harness target(s) + shared ~/.agents/skills (read-only)
for dir in \
  "<PROJECT_PATH>/.agents/skills" \
  "$HOME/.agents/skills" \
  "$HOME/.gemini/config/skills" \
  "$HOME/.claude/skills" \
  "$HOME/.codex/skills" \
  "$HOME/.cursor/skills" \
  "$HOME/.config/opencode/skills"; do
  if [ -d "$dir" ]; then
    echo "=== $dir ==="
    ls -1A "$dir" | grep -E '^(pasta-.*|mark-completed|\.system)$' || echo "(none of pasta-*, mark-completed, .system)"
  else
    echo "=== $dir === (not present)"
  fi
done
```

---

## Step 2: Scope & Gate Status (Blocked Pending Installer)

After reporting the read-only Step 1 findings (`WORKFLOWS_DIR`, `10/10` source count, and target directory inventory), **stop**. Do **not** proceed to installation, refresh, or uninstall until `scripts/install-workflow-skills.sh` and its A–L regression suite are implemented and verified per [`2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md).

---

## Step 3: Install / Refresh `pasta-*` Skills (BLOCKED)

> **BLOCKED (`WS-05` / `F01–F04`):** Inline Bash install/refresh blocks have been withdrawn because they lacked physical-path ownership receipts, overwrote foreign symlinks, deleted existing copies before checking `cp` errors, and could follow symlinks outside the approved target.
>
> Only the forthcoming manifest- and receipt-backed installer (`scripts/install-workflow-skills.sh` with `--dry-run`, `pwd -P` physical containment, staged atomic swap, and journaled rollback) may perform writes once T3 Phases 1–4 are complete.

---

## Step 4: Reconcile Coexistence & Precedence

When T3 Phases 1–4 are complete, `pasta-*` must coexist cleanly with the curated global stack documented in [`skills/precedence.md`](./skills/precedence.md):

| Domain / Pack | Owner & Handoff Rule |
|---|---|
| **Workflow-Scripts process & metadata** | `pasta-*` owns `project/` vs `00-project/` resolution, T1–T3 plan contracts, `check-plan.sh`, verification bars, and changelog/troubleshooting/TODO filing. |
| **Matt Pocock** (`grill-me`, `to-spec`, `to-tickets`, `tdd`, `code-review`, `diagnosing-bugs`, `research`, `perfect-docs`) | Pocock owns alignment/spec/ticket/TDD craft; `pasta-plan`, `pasta-build`, `pasta-review`, `pasta-debug`, and `pasta-docs` own the Workflow-Scripts process shell and artifact filing. |
| **pstack** (`/poteto-mode`, `unslop`) | `pstack` owns execution discipline after spec/plan handoff; `pasta-build` owns plan phases, `--state` checks, and handoff to `pasta-done`. |
| **UI / SEO / Cost packs** (`Impeccable`, `shadcn`, `React Doctor`, `seo`, `token-efficiency`) | Untouched by `pasta-*`. `pasta-ship` defers live SEO/Search Console checks to `seo` when installed. |
| **Standalone `~/.gemini/config/skills/mark-completed`** | Direct 1:1 overlap with `pasta-done`. Leave untouched unless the user explicitly approves backing it up and retiring it after a verified pilot. |

---

## Step 5: Verify & Smoke Test (BLOCKED — Pending Tested Verifier & Disposable Pilot)

> **BLOCKED (`F07` / `F09`):** A presence-only `-f` file count (`10/10`) does not verify content, physical ownership, frontmatter validity, or runtime harness discovery, and running smoke prompts in a real workspace risks mutating real project records. Verification will run through the forthcoming verifier (`scripts/install-workflow-skills.sh --verify`) and a disposable single-project pilot fixture per [`2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md).

---

## Step 6: Refreshing & Safe Uninstall (BLOCKED)

> **BLOCKED (`WS-05` / `F03`):** The legacy inline uninstall block was withdrawn because a missing/moved source directory caused `SRC_ROOT` to expand to `/*`, matching unrelated absolute `pasta-*` symlinks, and logical-path `pwd` mismatches caused split-path lock-outs (`WS-01`).
>
> Uninstall and refresh will be handled exclusively by `scripts/install-workflow-skills.sh` using recorded installation receipts and physical (`realpath` / `pwd -P`) ownership verification. For emergency manual cleanup of an existing install, verify each entry individually against the exact 10-name allowlist and resolved physical checkout path — **never** use wildcard globs (`pasta-*`).

---

## Completion Checklist

- [ ] Step 1 read-only inspection completed; physical `WORKFLOWS_DIR` (`pwd -P`), `10/10` source files, and target inventory reported without writing
- [ ] Mutation paths (`Step 3` / `Step 5` / `Step 6`) kept blocked until `scripts/install-workflow-skills.sh` and T3 Phases 1–4 are verified complete

## Related Workflows

- [`01-setup-project.md`](./01-setup-project.md) — Project setup front door (directory structure, `PROJECT.md`, `AGENTS.md`, Step 2.12 skills stack)
- [`06-skills-setup.md`](./06-skills-setup.md) — Curated skills discovery catalog and storage paths
- [`skills/README.md`](./skills/README.md) — Skills folder index (curated stack + pre-rendered `pasta-*` workflow skills)
- [`skills/precedence.md`](./skills/precedence.md) — Clash rules and Pocock ↔ pstack handoff
- [`09-seo-skill-setup.md`](./09-seo-skill-setup.md) — Install and wire `iannuttall/seo` CLI, skill, and MCP
- [`10-claude-cache-statusline.md`](./10-claude-cache-statusline.md) — Per-machine Claude Code prompt-cache status line setup
- [`../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md) — Full T3 architecture, CI guard migration, and rollout plan
