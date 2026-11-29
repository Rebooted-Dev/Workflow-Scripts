# Change learnings rules and plan tick normalization per revamp v2 S1.3
**Date:** 2026-11-29
**Type:** changed

## Summary
- `check-learnings.sh` now applies the D-2 rules from the revamp v2 plan: a `NOTED` entry needs a non-empty free-text `**Source:**` (the old developer-message/command/file/unverified prefix requirement is removed); `ACTIVE` still requires a Source that is not `unverified` plus an `**Approved:**` date; `## Notes` is optional for entries dated before a legacy cutoff; categories and the cutoff are read from `<metadata-root>/wf.conf` when present (keys `learnings_categories`, `legacy_notes_cutoff`), falling back to the shared defaults.
- `check-plan.sh` gains `--fix`: non-canonical ticks (`[x]`, `[X]`, `[✓]`, `[✔]`, `[☑]`) inside the Tasks and Success Criteria sections are demoted in place to `[ ]` plus an `Open: pending — normalized from a non-canonical tick; re-verify` line. It never writes the canonical verified tick `[✅]`; verification stays manual.
- Both selftests were extended: lowercase-criteria fixture, `--fix` demotion assertions (no `[✅]`, `--state` passes after fixing), legacy Notes tolerance, post-cutoff Notes requirement, free-text Source, and categories from `wf.conf`.

## Verification
- `bash scripts/validation/check-learnings-selftest.sh` → `check-learnings-selftest: OK`.
- `bash scripts/validation/check-plan-selftest.sh` → `check-plan self-test OK` (includes the new `--fix` and case-insensitivity cases).
- On the RadioMan host log the false-positive count fell from 562 to 61 genuine problems, and `wf learn check` reports the same 61 with identical class counts.
