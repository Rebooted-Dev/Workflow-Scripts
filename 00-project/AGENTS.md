# Workflow-Scripts Meta Guidelines

Agent instructions for work scoped to the Workflow-Scripts repository and its `00-project/` meta directory.

## Execution

- Use parallel agents only for independent scopes where doing so materially reduces latency or improves confidence. Keep dependent work sequential. Verify returned findings before changing code. Handle small localized work directly. See [`00-Meta-Workflow/00-meta/workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md).
- Only the primary executor delegates. No nested agents. For independent work follow the host limit (default six, or fewer if the runtime requires it); combine roles or work serially when at capacity. Give each file one writer and verify results before integration.
- Parallel agents can be used for scanning workflows, reviewing documentation, testing hypotheses during debugging, and validating changes across multiple files concurrently.
- Always verify findings from parallel agents before acting on them.
- **Bugs:** add regression test when it fits.

## Repository Management

**This is a single repository.** Workflow-Scripts is one git repo; `00-project/` is a tracked subdirectory within it, not a separate repository.

- **Location**: `/Workflow-Scripts/` (repository root)
- **Purpose**: Reusable workflow instructions, templates, and Workflow-Scripts project meta under `00-project/`
- **Git Remote**: `https://github.com/Rebooted-Dev/Workflow-Scripts`

**Standard Git Operations:**

```bash
# From Workflow-Scripts repository root
git status
git diff
# Only after reviewing the intended changes and checking for secrets:
git add -- path/to/reviewed-file
git diff --cached
# Commit only the reviewed scope. Pull --ff-only or push only on explicit request.
```

**When working on Workflow-Scripts meta** (`00-project/`):

- Changelog, plans, troubleshooting, and docs live directly under `00-project/`.
- Workflow instruction files remain in their topical directories at repo root (e.g. `00-project-setup/`, `04-documentation/`).

## Agent Learnings
- The rule applies to every Workflow-Scripts change and lives in the root [`AGENTS.md`](../AGENTS.md#agent-learnings). This directory holds the log: `00-project/learnings/`.

## Change Management

- Unless instructed by the developer, do not make code changes to consumer-project application code from this repo.
- **After changes to Workflow-Scripts or `00-project/`:** Log them in `00-project/changelog/` and `00-project/troubleshooting/` (one file per entry, update the relevant index). This applies even when the session started in a host project that contains this repository.
  - **Changelog:** every change, including metadata. The automated gate requires a record for changes outside `00-project/`; that minimum does not replace the manual rule.
  - **Troubleshooting:** every fix. Workflows are this repo's product, so a workflow defect is a bug: a contradiction, a broken handoff, a rule agents follow wrongly, a script failure, or a wrong or broken reference. Every `changelog/fixed/` entry needs a matching troubleshooting entry.
  - **Waiver:** skip troubleshooting only for a typo or formatting fix that involved no investigation. Record the skip with the line `**Troubleshooting:** not needed — <reason>` in the `fixed/` entry.
  - **Changelog only:** new content, rewording, or restructuring that fixes no defect.
  - See **[Changelog & Troubleshooting](docs/agents/changelog-and-troubleshooting.md)** for the full policy; `scripts/validation/check-meta-logs.sh` checks commit-level coverage.

## Tracked Repositories

The Workflow-Scripts development environment tracks **1 repository**:

1. **Workflow-Scripts** (Primary, repository root) — active line declared in the root [`VERSION`](../VERSION) file (single source of truth; verify with `scripts/validation/check-version.sh`; `main` and older `v1.x` lines remain available)

See **[Repository Map](docs/agents/repository-map.md)** for paths, remotes, and sync instructions.

## Detailed Documentation

- **[Changelog & Troubleshooting](docs/agents/changelog-and-troubleshooting.md)** — Full conventions for `changelog/`, `troubleshooting/`, and `plans-completed/`
- **[Repository Map](docs/agents/repository-map.md)** — Repo path, remote, and sync instructions
- **`plans/README.md`** — Map to project directory; active plans
- **`plans/TODO.md`** — Current tasks and filing reference
