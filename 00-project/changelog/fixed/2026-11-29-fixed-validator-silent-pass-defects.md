# Fix validator silent passes in check-plan and check-learnings
**Date:** 2026-11-29
**Type:** fixed

## Summary
- `check-plan.sh` tracked only the exact heading `## Success Criteria`; a plan using `## Success criteria` had its criteria boxes silently ignored by `--state`, so an unreasoned open criterion passed. Criteria headings are now matched case-insensitively.
- `check-learnings.sh` read the entry `**Date:**` field without stripping trailing whitespace, so a markdown line-break (`**Date:** 2026-11-17␠␠`) defeated the legacy-cutoff gate and pre-cutoff entries were wrongly flagged for missing `## Notes`. The field is now whitespace-trimmed.

## Verification
- `check-plan-selftest.sh`: new fixture `criteria-lowercase.md` fails `--state` with "unticked criterion has no Open: reason" and passes without it.
- `check-learnings-selftest.sh`: still green after the trim.
- Cross-check on the RadioMan host log: both `check-learnings.sh` and `wf learn check` now report the same 61 problems with identical per-class counts; before the trim they disagreed by one on `facts/2026-11-17-facts-phase6-live-resumed.md`.
