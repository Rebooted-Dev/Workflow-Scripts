# Workflow: Bug Fix

## Purpose
Systematically identify, diagnose, and fix bugs using a structured debugging process that prioritizes root cause analysis, verification, and documentation.

## Inputs
- Bug report or issue description (user-supplied).
- Repository root.
- Additional context: error logs, stack traces, screenshots, reproduction steps, affected users/systems.

## Prioritization Rule
- Address bugs in priority order: P0 → P1 → P2 → P3.
- Critical bugs (P0/S0) that cause data loss, security issues, or service outages must be fixed immediately.
- Use the shared rubric: `../00-Meta-Workflow/00-meta/severity-priority-rubric.md`.

## Steps

### 1. Intake and Analysis
- Read the bug report or issue description thoroughly.
- Understand the observed behavior, expected behavior, and reproduction steps.
- Identify affected components, features, and user impact.
- If information is vague or incomplete, ask for clarifying details:
  - Reproduction steps
  - Error messages or logs
  - Screenshots or screen recordings
  - Environment details (browser, OS, version)
  - Frequency of occurrence
- Formulate initial hypotheses about potential root causes.

### 2. Investigation
Size investigation to the bug scope and independent evidence needs:
- **Localized bugs:** work directly with no fan-out.
- **Bounded bugs:** use 2–3 focused, non-overlapping roles when independent work justifies it.
- **Broad/high-risk bugs:** use evidence-justified parallel roles under the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md).

Suggested investigation responsibilities; assign only roles justified by evidence, and allow one investigator to cover several responsibilities:
- Trace the bug through the codebase (read affected files, entry points, and related code in parallel batches)
- Analyze error logs and stack traces (read logging files, error handlers, and exception handling code in parallel batches)
- Check for similar bugs or related issues in the codebase (read similar patterns/files in parallel batches)
- Review recent changes that might have introduced the bug (read git history, recent commits, and related files in parallel batches)
  - Review `plans-completed/` directory for similar past issues and their resolutions
- Examine data flow and state management around the bug (read data processing, state files, and API handlers in parallel batches)


**Evidence that may justify a focused role:**
- A performance-focused role may be justified if the bug causes slow operations, memory leaks, or resource exhaustion.
- A security-focused role may be justified if the bug exposes sensitive data, bypasses authentication, or creates vulnerabilities.
- A pattern-analysis role may be justified if similar code patterns are found in 5+ files that may have the same bug.
- An integration-focused role may be justified per external service/API affected by the bug (database, third-party services).
- A test-coverage role may be justified if the bug reveals untested critical paths or missing edge case tests.

Follow the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md) for bounded role selection and session limits.

### 3. Root Cause Identification
- Determine the exact cause of the bug.
- Identify why the bug occurs (logic error, race condition, data issue, etc.).
- Document the reproduction path and conditions that trigger the bug.
- Assess the full scope of impact (affected users, data, features, systems).
- Classify the bug using severity (S0–S3) and priority (P0–P3) per the rubric.

### 4. Fix Planning
Create a detailed fix plan:
- Root cause explanation
- Proposed fix approach with rationale
- Testing strategy to verify the fix
- Regression testing to ensure no new bugs are introduced
- Rollback plan if the fix causes issues
- Consider edge cases and similar code that might need updates

### 5. Implementation
Size implementation work to the bug scope and independent evidence needs:
- **Localized bugs:** work directly with no fan-out.
- **Bounded bugs:** use 2–3 focused, non-overlapping roles when independent work justifies it.
- **Broad/high-risk bugs:** use evidence-justified parallel roles under the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md).

Suggested implementation responsibilities; assign only roles justified by evidence, and allow one implementer to cover several responsibilities:
- Implement the primary bug fix
- **Add a regression test when it fits** – Add or update tests to verify the fix and prevent regression
- Review for unintended side effects or new bugs introduced
- Check for similar issues in related code that should be fixed
- Update related documentation if the fix changes behavior


**Evidence that may justify a focused role:**
- An optimization-focused role may be justified if the bug fix reveals performance issues or inefficient algorithms.
- A test-focused role may be justified if the fix requires 5+ new test cases or complex test scenarios.
- A documentation-focused role may be justified if the bug fix changes API behavior or user-facing functionality.
- A cleanup-focused role may be justified if fixing the bug requires refactoring 3+ related files or removing dead code.
- A security-focused role may be justified if the bug fix involves authentication, authorization, or data validation.

Follow the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md) for bounded role selection and session limits.

### 6. Verification
Size verification to the bug scope and independent evidence needs:
- **Localized bugs:** work directly with no fan-out.
- **Bounded bugs:** use 2–3 focused, non-overlapping roles when independent work justifies it.
- **Broad/high-risk bugs:** use evidence-justified parallel roles under the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md).

Suggested verification responsibilities; assign only roles justified by evidence, and allow one verifier to cover several responsibilities:
- Run the reproduction steps to confirm the bug is fixed
- Run existing tests and check for regressions
- Test edge cases and similar scenarios
- Verify the fix doesn't break other functionality
- Review code changes for quality and adherence to project conventions


**Evidence that may justify a focused role:**
- A performance-testing role may be justified if the bug fix may impact latency, throughput, or resource usage.
- A security-validation role may be justified if the bug involved authentication, data exposure, or input handling.
- An integration-testing role may be justified per external system affected (database, API, third-party service).
- A documentation-review role may be justified if the bug fix changes documented behavior or requires user communication.

**Agent Spawning Policy:** Follow the [shared agent-spawning policy](../00-Meta-Workflow/00-meta/agent-spawning-policy.md); it is authoritative for the total-session cap and evidence-based role selection.
Run the project verification command from `AGENTS.md`, package scripts, Makefile, or local test docs plus relevant tests. If no command exists, state that explicitly. If failures occur, fix and re-run.

### 7. Documentation
**Every bug fix gets BOTH a changelog entry and a troubleshooting entry.** This holds whatever the fix touches: code, config, prompts, scripts, or workflow/Markdown instructions. It also holds when the fix is only partly done: log the landed work and mark the troubleshooting status `OPEN` or `WORKAROUND`.

**Where:** resolve `<metadata-root>` per [Metadata Root Resolution](../00-Meta-Workflow/00-meta/naming-conventions.md#metadata-root-resolution) for the **repository that owns the changed files**. A host project usually uses `project/`; Workflow-Scripts uses `00-project/`, even when the session started in a host project. If the fix changed files in two repositories, each one gets its own entries.

**Waiver:** skip troubleshooting only for a typo or formatting fix that involved no investigation. Write the line `**Troubleshooting:** not needed — <reason>` in the changelog entry so the skip is recorded rather than silent. "Small diff" or "only a doc change" is not a waiver.

- **Changelog** (required):
  - Create `<metadata-root>/changelog/fixed/YYYY-MM-DD-fixed-<short-title>.md` (see the host's `changelog/README.md` for the template).
  - Add a row at the top of `<metadata-root>/changelog/index.md` with Date, Type, Title, File.
  - If the host documents a single-file changelog instead of `changelog/`, use that: e.g. `docs/CHANGELOG.md` or `CHANGELOG.md` with a dated line `- YYYY-MM-DD: Bug fix: [bug description]`.
  - Link the troubleshooting entry, and any related completed plan.
- **Troubleshooting** (required unless waived as above):
  - Create `<metadata-root>/troubleshooting/<category>/YYYY-MM-DD-<category>-<short-title>.md`, using an existing category folder where one fits.
  - Add a row at the top of `<metadata-root>/troubleshooting/index.md`.
  - Include: Date, Category, Status, Symptom, Root Cause, Fix, Verification, Notes/Lessons (see the host's `troubleshooting/README.md`). The Root Cause is the one found in Step 3.
  - Reference related completed plans or earlier troubleshooting entries if applicable.
- **Agent learnings (when applicable):** If `<metadata-root>/learnings/` exists and debugging surfaced a mistake, user correction, or verified non-obvious pitfall worth carrying into future sessions, add a `NOTED` entry under `<metadata-root>/learnings/<category>/` with cited `**Source:**` and a row at the top of `learnings/index.md` (link to the troubleshooting entry rather than duplicating the bug write-up; see [`11-agent-learnings.md`](../00-project-setup/11-agent-learnings.md)), and run `bash <workflow-scripts>/scripts/validation/check-learnings.sh <metadata-root>/learnings` when present.
- **Update the implementation plan (if applicable):** For task marking, completion markers, and archiving completed plans, follow the single source of truth: **[`../04-documentation/03-mark-completed.md`](../04-documentation/03-mark-completed.md)**. Tick each task `[✅]` when its fix is verified and give anything left open an `Open:` reason ([Marking Contract](../00-Meta-Workflow/00-meta/plan-template.md#marking-contract)); after editing a tiered plan, run `check-plan.sh --state <plan>`.

### 8. Final Verification
- Run the final project verification command from `AGENTS.md`, package scripts, Makefile, or local test docs to confirm the repo is shippable; if none exists, state that explicitly.
- Perform a smoke test to ensure the fix works in the actual environment.
- Sanity-check for secrets/unintended files before committing (do not commit `.env*` or credentials).
- Verify the fix addresses the root cause and doesn't introduce new issues.
- **Log gate (blocking):** before reporting the fix as done or committing, list both log files and their index rows by path (or the changelog's waiver line). If either is missing, go back to Step 7. A bug fix without its troubleshooting entry is not finished.

## Bug Fix Best Practices

### Root Cause Analysis
- Don't just fix symptoms; identify and fix the underlying cause
- Trace the bug through the entire execution path
- Consider edge cases and boundary conditions
- Look for similar patterns that might have the same issue

### Testing
- **Regression evidence before the fix:** Add and run a failing automated regression test that reproduces the bug before fixing it when feasible. If automation is infeasible, document the concrete reason and reproducible manual regression steps/evidence. Apply [Engineering Standards §4](../00-Meta-Workflow/00-meta/engineering-standards.md).
- **Add a regression test when it fits** – Add regression tests to prevent the bug from recurring
- Test edge cases and similar scenarios
- Verify the fix doesn't break existing functionality
- **Agent file instruction:** Ensure the project's `AGENTS.md` includes the line **Bugs: add regression test when it fits.** so that all coding agents (Codex, Cursor, Claude, etc.) add regression tests when fixing bugs. If the line is missing, add it to AGENTS.md only (CLAUDE.md, a symlink to AGENTS.md, receives it from there) as part of the fix or in a follow-up. See [00-project-setup/01-setup-project.md](../00-project-setup/01-setup-project.md) Step 1.3 for setup instructions.

### Code Quality
- Make minimal, focused changes that address the root cause
- Follow existing code patterns and conventions
- Add comments explaining why the fix is necessary if it's not obvious
- Consider if the fix should be applied to similar code

### Communication
- If the bug is critical, communicate the fix plan before implementation
- Document the fix clearly for future reference
- Update relevant documentation if behavior changes

## Output Requirements
- Fixed code with bug resolved
- Tests added or updated to verify the fix and prevent regression
- `<metadata-root>/changelog/fixed/` entry and `<metadata-root>/troubleshooting/<category>/` entry, both with index rows, in the repository that owns the changed files (or a recorded waiver line)
- Verification that fix doesn't introduce new bugs
- Confirmation that functionality works correctly

## Acceptance Criteria
- Bug is completely fixed and verified
- Root cause is identified and addressed
- Tests verify the fix and prevent regression
- No new bugs introduced
- Code builds and passes all tests
- Changelog and troubleshooting entries exist in the owning repository's metadata root, and both indexes are updated (Step 8 log gate passed)
- Fix is ready for review and deployment

## Related Workflows

- **[`01-bug-description.md`](./01-bug-description.md)** - Create comprehensive bug reports for complex or persistent bugs
- **[`../02-code-build/01-execution.md`](../02-code-build/01-execution.md)** - Implement bug fixes using execution workflow
- **[`../05-review/01-code-review.md`](../05-review/01-code-review.md)** - Review bug fixes before merging
- **[`../01-planning-and-organizing/02-finalise-plan.md`](../01-planning-and-organizing/02-finalise-plan.md)** - Create implementation plan for complex bug fixes
- **[`../06-security/02-security-fix.md`](../06-security/02-security-fix.md)** - Fix security-related bugs

## Notes
- Critical bugs (P0/S0) should be fixed immediately; consider temporary mitigation if full fix requires more time.
- When reading files, batch reads are useful for speed, but concurrency is not mandatory; the primary verifier remains responsible for direct verification, and the shared agent-spawning policy is authoritative for role selection and session limits.
- If a bug cannot be reproduced, document the investigation steps and ask for more information.
- For intermittent bugs, add logging or monitoring to help diagnose when they occur.
- Consider if the bug indicates a broader architectural issue that should be addressed separately.
- If the fix is complex, break it into smaller, verifiable steps.
