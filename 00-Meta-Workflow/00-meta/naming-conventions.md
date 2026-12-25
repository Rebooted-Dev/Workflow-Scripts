# Naming Conventions

Central reference for file naming conventions across all Workflow-Scripts.

## Generated Reports & Documents

When workflows generate reports or analysis documents, use this standardized naming format.

### Filename Format

```
{report-type}-YYMMDD-HHMM-{model}.md
```

### Components

| Component | Description | Examples |
|-----------|-------------|----------|
| **{report-type}** | Descriptive type of report | `code-review`, `security-audit`, `performance-analysis`, `implementation-plan` |
| **YYMMDD** | Date stamp (2-digit year, month, day) | `260404` = April 4, 2026 |
| **HHMM** | Time stamp (24-hour format, hours and minutes) | `1430` = 2:30 PM, `0920` = 9:20 AM |
| **{model}** | Active model identifier or slug from the host runtime | `model-a`, `model-b`, `model-c` |

### Examples

- `code-review-260404-1430-model-a.md`
- `security-audit-260403-0920-model-b.md`
- `performance-analysis-260402-1630-model-c.md`
- `implementation-plan-auth-260118-1430-model-a.md`

### Report Header Template

All generated reports should include this header:

```markdown
# [Report Title]

**Date:** YYMMDD HHMM (24-hour format)  
**Model:** {AI model name}  
**Scope:** [directories/files analyzed]  
**Status:** [Draft/Complete]
```

### Metadata Root Resolution

Workflows should infer the metadata root instead of requiring the user to name output directories in every prompt.

**Owning repository first.** Resolve the metadata root for the git repository that **owns the changed files**, not the project the session started in. A session in a host project that edits its local Workflow-Scripts clone (e.g. `Workflow-Scripts/`, `workflows/`, or `Shared-Links/Workflow-Scripts/`) logs those changes in **Workflow-Scripts' `00-project/`**, never in the host's `project/`. When one task changes both repositories, each repository gets its own entries in its own metadata root. Cross-link them.

Then resolve in this order:

1. If the user gives an explicit output directory, use it.
2. If an explicit host policy names the metadata root — check the host repository's root `AGENTS.md`, root `README.md`, `User-Manual/`, root `plans/README.md`, or equivalent project documentation — use that documented location.
3. If the repository is Workflow-Scripts itself and contains `00-project/`, use `00-project/`.
4. Otherwise, if the repository contains `project/`, use `project/`.
5. If no metadata root exists, suggest running `00-project-setup/01-setup-project.md` before filing generated artifacts. Do not create ad hoc root-level `plans/`, `research/`, `changelog/`, or `troubleshooting/` directories as a substitute for setup.

A root-level host location (for example a repository-root `plans/` directory) may be used **only** when the host policy explicitly designates it. Do not infer a root-level `plans/` or `research/` directory merely because such a folder exists on disk.

### Storage Location

- Review, audit, research, and findings reports: `<metadata-root>/research/{report-type}-YYMMDD-HHMM-{model}.md`
- Active implementation plans: `<metadata-root>/plans/YYYY-MM-DD-{plan-name}.md` (or the host's explicit filename convention when documented)
- Optional active-plan location: `<metadata-root>/build/` — only when the host's policy or `plans/README.md` explicitly permits it; never the universal default
- Completed/filed plans: `<metadata-root>/plans-completed/<category>/YYYY-MM-DD-{plan-name}.md`
- Changelog entries: `<metadata-root>/changelog/<type>/<YYYY-MM-DD>-<type>-<short-title>.md`
- Troubleshooting entries: `<metadata-root>/troubleshooting/<category>/<YYYY-MM-DD>-<category>-<short-title>.md`

Authoritative policy for this section: this file. Planning and review workflows must link here rather than invent competing destinations.

### Workflow-Scripts checkout

`<workflow-scripts>` in a command means the Workflow-Scripts checkout that holds the workflow file you are following: the repository root when working in Workflow-Scripts itself, otherwise the host's clone or symlink (for example `Workflow-Scripts/`, `workflows/`, or `Shared-Links/Workflow-Scripts/`). Run plan commands from the host repository root, e.g. `bash <workflow-scripts>/scripts/validation/check-plan.sh --require-tier <plan>`. If the checkout cannot be found, record the check as blocked and apply the same rules by reading the plan against the [Marking Contract](./plan-template.md#marking-contract).

---

## Workflow Files

### Numbered Prefixes

Used when files have a clear sequence or workflow order:
- Example: `01-plan-review.md` → `02-finalise-plan.md`
- Example: `01-execution.md` → `02-confirm-execution.md`

### Descriptive Names

Used when files are standalone or don't have a clear sequence:
- Example: `02-sync-documentation.md`, `02-bug-fix-workflow.md`

---

## Documentation Files

- Use kebab-case: `user-manual.md`, `data-models.md`
- Use descriptive names indicating content
- For split documents: `api-01-authentication.md`, `api-02-endpoints.md`

---

## Changelog & Troubleshooting

Single naming rule per artifact (authoritative across all workflows and `wf` verbs):

### Changelog Entries
- Format: `changelog/<type>/<YYYY-MM-DD>-<type>-<short-title>.md`
- Example: `changelog/added/2026-04-04-added-report-naming-conventions.md`

### Troubleshooting Entries
- Format: `troubleshooting/<category>/<YYYY-MM-DD>-<category>-<short-title>.md`
- Example: `troubleshooting/build/2026-04-04-build-fix-build-errors.md`

### Learnings Entries
- Format: `learnings/<category>/<YYYY-MM-DD>-<category>-<short-title>.md`
- Example: `learnings/tooling/2026-10-13-tooling-verify-line-counts.md`

---

**See also:**
- Glossary: [`glossary.md`](./glossary.md) — Common workflow terminology
- Severity & Priority Rubric: [`severity-priority-rubric.md`](./severity-priority-rubric.md)
