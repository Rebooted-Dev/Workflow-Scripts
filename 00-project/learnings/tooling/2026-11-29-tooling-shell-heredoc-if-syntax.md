# Check shell conditional and heredoc boundaries
**Date:** 2026-11-29
**Category:** tooling
**Status:** NOTED
**Source:** command: `shellcheck` on the Codex deployment canary

---

## Situation
- An edit wrapping a Python heredoc in a shell conditional omitted the closing `then` and `fi`; ShellCheck caught the syntax error before installation.

## Pattern to avoid
- Assuming a text replacement matched the intended heredoc boundary without checking the resulting file.

## Better approach
- Inspect the edited boundary and run ShellCheck and the selftest on the final script before installing it.

## Verification
- After fixing the boundary, ShellCheck and the canary stub selftest passed.

## Notes
- None.
