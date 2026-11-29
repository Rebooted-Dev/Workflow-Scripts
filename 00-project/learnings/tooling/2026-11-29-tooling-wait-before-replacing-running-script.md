# Wait before replacing a running script
**Date:** 2026-11-29
**Category:** tooling
**Status:** NOTED
**Source:** command: `bash scripts/validation/health-check-selftest.sh` during deployment-guidance changes

---

## Situation
- A running shell selftest was replaced to add a ShellCheck suppression; that run then reported a shell syntax error.

## Pattern to avoid
- Replacing a script while its interpreter is still reading it, and treating the interrupted run as a valid test result.

## Better approach
- Wait for the run to finish before changing the script, then rerun the complete check on the final file.

## Verification
- The same selftest passed on the prepared copy before replacement; a run against the final installed file is required and reported separately.

## Notes
- The change was a literal-Markdown ShellCheck suppression, not a behavior change.
