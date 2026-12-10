# Improved: Strengthen `AGENTS.md` Logging Completion Gate and Container-Workspace Guidance in `01-setup-project.md`

**Date:** 2026-12-11  
**Scope:** Shared workflows (`00-project-setup/01-setup-project.md`)

## Summary

Updated `00-project-setup/01-setup-project.md` to close compliance gaps around changelog and troubleshooting updates:

- **Container workspaces (§1):** Documented that host runtimes auto-load only the workspace root `AGENTS.md`, so nested-checkout `AGENTS.md` triggers and the logging completion gate should be lifted into the workspace root `AGENTS.md` (or `@`-imported).
- **`AGENTS.md` template (`## Change Management`):** Reframed logging as a **Completion gate** (explicitly covering quick follow-up fixes) and required citing the created/updated log file(s) in the final reply (or `Logs: N/A` for read-only turns).
- **Verification (§3):** Added a recommendation for a diff-time pre-commit/PR check ensuring code or config changes include a `project/changelog/` entry.
