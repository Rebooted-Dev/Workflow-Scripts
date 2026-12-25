# Troubleshooting System

This directory contains organized troubleshooting entries for issues encountered during Workflow-Scripts development. It lives under `00-project/troubleshooting/`.

## Directory Structure

- `build/` - Build & test issues
- `runtime/` - In-browser/runtime UI or logic bugs
- `data/` - Data, prompts, migrations, persistence issues
- `environment/` - Local setup, Node, .env, permissions, OS quirks
- `security/` - Security advisories & patches
- `git/` - Git operations, dirty-tree safety, branch and sync issues
- `workflow/` - Workflow instruction defects (handoffs, gates, contradictory rules)
- `index.md` - Chronological index of all entries

## File Naming Convention

Each troubleshooting entry uses this pattern:

```
<yyyy-mm-dd>-<category>-<short-title>.md
```

Examples:
- `2026-01-19-build-css-unexpected-brace.md`
- `2026-01-18-runtime-image-generation-stuck.md`
- `2026-01-18-environment-gemini-api-key-not-configured.md`

## Entry Template

Each entry should include:

```markdown
# <Short Title>
**Date:** <YYYY-MM-DD>
**Category:** <build|runtime|data|environment|security|...>
**Status:** <RESOLVED|OPEN|WORKAROUND>

---

## Symptom
- What you observed: errors, logs, screenshots, failing commands.

## Root Cause
- What was actually wrong, in plain language.

## Fix
- Steps you took to resolve it (commands, code changes, config changes).

## Verification
- How you proved the fix worked (tests, builds, manual checks).

## Notes / Lessons
- Takeaways for "future you": patterns, gotchas, quick checks.
```

## Maintaining the Index

The `index.md` file is the single chronological index of all entries. **Newest entries are listed first.**

When adding a new entry:
1. Create the entry file in the appropriate category folder
2. Add a new row at the **top** of the table in `index.md` with: Date, Category, Title, File path, Status

## For AI Agents / Coding Assistants

When instructed to **"update the logs"** or **"update the log files"**, this refers to:
1. **Record changes** in the [changelog](../changelog/README.md). Routine additions and edits that fix no defect need only a changelog entry.
2. **Record fixes** — Pair every `fixed/` entry with a new troubleshooting entry and index row in the same commit. Include workflow and documentation defects. See the [logging rules](../docs/agents/changelog-and-troubleshooting.md) for the narrow typo and formatting exception.
3. **Update the relevant index** - When adding a changelog entry, update `changelog/index.md`; when adding a troubleshooting entry, update `troubleshooting/index.md`.
4. **File completed plans** only through the [terminal gate](../../04-documentation/03-mark-completed.md) after the plan and associated artifacts have been verified.

See `00-project/AGENTS.md` Change Management for full guidelines.
