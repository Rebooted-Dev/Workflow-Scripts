# Codex deployment canary false failure
**Date:** 2026-11-29
**Category:** workflow
**Status:** fixed

## Symptom
- A live canary failed although Codex read the guide.

## Root Cause
- The guide read shared a shell command with a missing file; the overall exit status was 1.

## Fix
- Recognize marker output from the guide command even when a later operation fails; keep trace outside the disposable project.

## Verification
- The stub regression covers a mixed command; see task report for live checks.

## Notes/Lessons
- Output evidence and whole-command exit status describe different operations.
