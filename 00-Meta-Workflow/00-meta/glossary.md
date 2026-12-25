# Workflow Terminology Glossary

Common terms and conventions used across Workflow-Scripts documentation.

## Priority Levels (P0–P3)

| Term | Definition | When to Use |
|------|-----------|-------------|
| **P0 Blocker** | Critical path issue; must fix before merge | Security-critical, data loss, total outage, release-stoppers |
| **P1 Urgent** | High impact; fix before release | Major functionality broken, high user impact, likely failures |
| **P2 Soon** | Medium impact; fix next sprint | Important improvements, tech debt with near-term value |
| **P3 Backlog** | Low impact; track and defer | Nice-to-have, long-term refactors, cosmetic issues |

## Severity Levels (S0–S3)

| Term | Definition | Examples |
|------|-----------|----------|
| **S0 Critical** | Security breach, data loss, total outage | Auth bypass, data corruption, service down |
| **S1 High** | Major functionality broken, wide user impact | Core feature fails, widespread errors |
| **S2 Medium** | Partial failure, workaround exists | Edge case bugs, degraded performance |
| **S3 Low** | Minor UX, cosmetic, maintainability | Typos, inconsistent formatting, code style |

## Workflow Categories

| Directory | Purpose |
|-----------|---------|
| **00-Meta-Workflow/00-orchestrator/** | Launch non-interactive OpenCode processes to delegate workflows |
| **00-project/** | Workflow-Scripts' own metadata root for changelog, plans, research, troubleshooting, and docs |
| **00-project-setup/** | Set up new projects with dual repo management |
| **00-Meta-Workflow/00-meta/** | Templates, rubrics, analysis documents about workflows |
| **00-Meta-Workflow/00-docs/** | Generated reports, archived reviews, analysis documents |
| **01-planning-and-organizing/** | Create and review implementation plans |
| **02-code-build/** | Execute implementation with verification |
| **03-debugging/** | Systematically identify and fix bugs |
| **04-documentation/** | Keep documentation in sync with code |
| **05-review/** | Review code and plans for quality |
| **06-security/** | Security reviews and fixes |
| **07-deployment/** | Deployment guides and configuration |
| **08-API-Integration/** | API integration guides |
| **10-technical-docs/** | Offline technical references |
| **11-Skills/** | Removal notice only; not a skill-discovery root |
| **12-SEO-GEO-checklist/** | SEO/GEO checklists and dashboard artifacts |

## Task Marking Conventions

| Symbol | Meaning |
|--------|---------|
| `- [✅]` | **Verified task or criterion** — `01-execution` ticks it in the same step its Verification Bar evidence passes; `02-confirm-execution` and the gate correct it in both directions |
| `- [ ]` | Not complete. Once execution has started it carries an `Open:` reason (`pending`, `blocked`, `deferred`, or `retired`) |
| `**Status:** ✅ COMPLETED` | **Plan-level marker** — only [`03-mark-completed.md`](../../04-documentation/03-mark-completed.md) may apply after whole-plan verification |

Task ticks and plan-level completion are distinct artifacts. The full rule is the [Marking Contract](./plan-template.md#marking-contract). See [`01-execution.md`](../../02-code-build/01-execution.md) (Verification Bar) and [`03-mark-completed.md`](../../04-documentation/03-mark-completed.md) (terminal gate).

The `- [✅]` marker is intentional. Do not replace it with `- [x]`; the visual checkmark is easier to scan for users who have difficulty distinguishing red/green state markers.

## Agent Concepts

| Term | Definition |
|------|-----------|
| **Parallel agents** | Multiple AI agents working simultaneously on different aspects of a task |
| **Spawn additional agents** | Create more agents when discovering new concerns or complexity |
| **Parallel batch reading** | Reading multiple files concurrently rather than sequentially |

## Repository Management

| Term | Definition |
|------|-----------|
| **Multi-repo** | Project has multiple repositories (main app + Workflow-Scripts) |
| **Nested repo** | Workflow-Scripts cloned as separate git repo inside project directory |
| **Host project** | The main application project using these workflows |

## Documentation Structure

| Term | Definition |
|------|-----------|
| **Metadata root** | `project/` in host projects; `00-project/` in Workflow-Scripts itself |
| **Changelog** | Record of changes: `<metadata-root>/changelog/<type>/<YYYY-MM-DD>-<type>-<short-title>.md` |
| **Troubleshooting** | Issue records: `<metadata-root>/troubleshooting/<category>/<YYYY-MM-DD>-<category>-<short-title>.md` |
| **Plans** | Active plans in `<metadata-root>/plans/`; only the [completion gate](../../04-documentation/03-mark-completed.md) files verified packages under `<metadata-root>/plans-completed/<category>/` |
| **Research** | Reviews, audits, investigations, and findings in `<metadata-root>/research/` |

## Common Placeholders

When you see these in workflow files, replace with actual values:

| Placeholder | Replace With |
|-------------|--------------|
| `<PROJECT_NAME>` | Your project name (e.g., "my-app") |
| `<PROJECT_PATH>` | Full path to project (e.g., "/path/to/projects/my-app") |
| `<WORKFLOWS_DIR>` | Workflows directory name (e.g., "Workflow-Scripts") |
| `<GIT_REMOTE>` | Your project's git remote URL |
| `<WORKFLOWS_REMOTE>` | Workflows repo URL |

## Report & Document Naming Conventions

When workflows generate reports or analysis documents, follow the convention defined in [`naming-conventions.md`](./naming-conventions.md).

**Quick Reference:**
- **Format:** `{report-type}-YYMMDD-HHMM-{model}.md`
- **YYMMDD**: 2-digit year, month, day
- **HHMM**: 24-hour format time
- **{model}**: Active model identifier or slug (e.g., `model-a`, `model-b`)

**Examples:**
- `code-review-260404-1430-model-a.md`
- `security-audit-260403-0920-model-b.md`

---

**See also:**
- Severity & Priority Rubric: [`severity-priority-rubric.md`](./severity-priority-rubric.md)
- Main README: [`../README.md`](../../README.md)
