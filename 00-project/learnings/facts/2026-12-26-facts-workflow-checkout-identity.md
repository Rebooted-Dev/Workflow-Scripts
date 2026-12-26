# Distinguish a local workflow checkout from a shared link
**Date:** 2026-12-26
**Category:** facts
**Status:** NOTED
**Source:** command: `git rev-parse --short HEAD` at the two resolved Workflow-Scripts roots returned `e735726` and `a7acbee`; `git diff HEAD origin/v1.84 -- 02-code-build/05-sustained-autonomous-execution.md` showed different stop rules.

---

## Situation
- The Live-Feedback workspace has both a real local Workflow-Scripts directory and a separate checkout reached by Shared-Links. Matching filenames did not mean matching instructions.

## Pattern to avoid
- Assuming a change to the local proposal is immediately visible through the umbrella link, or combining approval rules from different revisions.

## Better approach
- Resolve the requested path, identify its repository and revision, and use one selected workflow source per task. Treat a change of source as a separate decision.

## Verification
- At `a7acbee`, sustained execution specifies a default handoff after one turn or two consecutive failures, whichever comes first. The corresponding file at `e735726` does not specify that fallback.

## Notes
- [Sharing and sync](../../../SHARING_AND_SYNC.md#symlinks) distinguishes the two supported layouts.
