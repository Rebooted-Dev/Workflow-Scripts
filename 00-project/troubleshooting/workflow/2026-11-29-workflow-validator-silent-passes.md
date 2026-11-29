# Validators silently passed plans and misdated learnings entries

**Date:** 2026-11-29
**Category:** workflow
**Status:** fixed

## Symptom
- A plan whose criteria section was spelled `## Success criteria` (lowercase c) passed `check-plan.sh --state` even when its criteria boxes were unticked without an `Open:` reason.
- Pre-cutoff learnings entries were flagged for missing `## Notes` even though the legacy gate should tolerate them.

## Root Cause
- `check-plan.sh` compared the heading text exactly (`heading == "Success Criteria"`), so any other casing fell out of the criteria tracking scope and `--state` never saw those boxes.
- `check-learnings.sh` extracted `**Date:**` with `sed` without trimming, and markdown line-break trailing spaces made the date regex fail, sending the entry down the fail-closed branch.
- Neither defect was visible from the scripts' own outputs; both surfaced only by cross-checking the two validators against each other and against the host learnings log (they disagreed by one problem on `facts/2026-11-17-facts-phase6-live-resumed.md`).

## Fix
- Match criteria headings case-insensitively in `check-plan.sh`.
- Trim whitespace from the extracted `**Date:**` value in `check-learnings.sh`.

## Verification
- New selftest fixture `criteria-lowercase.md` fails `--state` with the unreasoned-criterion error and passes without `--state`.
- `check-learnings-selftest.sh` and `check-plan-selftest.sh` both pass; the two validators now report identical per-class problem counts (61) on the RadioMan host log.

## Notes
- Recorded during revamp v2 plan slice S1.3; the workflow defect class is "a rule agents follow wrongly" (a silently passing state check).
