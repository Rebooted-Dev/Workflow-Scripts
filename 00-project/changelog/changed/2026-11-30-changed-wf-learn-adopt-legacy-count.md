# Add wf learn adopt and a separate legacy count
**Date:** 2026-11-30
**Type:** changed

## Summary
- `wf learn adopt <category>/<file>.md` adds the missing index row for an existing entry file (reconciliation of orphans). It reads the row fields from the entry itself (`#` title, `**Date:**`/`**Category:**`/`**Status:**`, filename date as fallback), refuses non-`NOTED` statuses, wrong categories, missing fields and pipe characters, and never modifies the entry file. `wf learn add` now points at `adopt` when the derived entry file exists without a row.
- `check-learnings.sh` prints a separate legacy summary line: how many index rows are dated before the cutoff and reviewed under the lenient rules.

## Verification
- `bash scripts/validation/wf-selftest.sh` → 21 tests OK (two new adoption cases: row added with the entry byte-identical and idempotent; wrong category and ACTIVE status refused).
- `bash scripts/validation/check-learnings-selftest.sh` → OK, including the legacy-count line assertion.
- Host reconciliation (RadioMan): the orphan `tooling/2026-11-29-tooling-short-audio-baseline-failure.md` was adopted through `wf learn adopt`; `check-learnings.sh` and `wf learn check` agree at 27 problems, all on legacy entries, with `516 legacy entries dated before 2026-11-30` printed separately and zero problems among post-cutoff entries.
