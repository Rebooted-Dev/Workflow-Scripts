# Add wf CLI bookkeeping verbs (init, log, trouble, learn)
**Date:** 2026-11-29
**Type:** added

## Summary
- Added `scripts/wf`, a Python 3 standard-library-only CLI, plus `scripts/wflib/` modules: `wf init` writes `<metadata-root>/wf.conf` from the existing log structure (fail-closed, never guesses); `wf log` and `wf trouble` create changelog/troubleshooting entries and prepend one index row each; `wf learn add/check/digest/approve` create `NOTED` learning entries, check the log under the relaxed `Source` rules (`unverified` still blocks `ACTIVE`), list a batch for owner approval, and promote `NOTED` to `ACTIVE` only with an approval date and rule text.
- Index writes take one `O_EXCL` lock file per metadata root (stale after 60 s), hash-compare before replace, and on a final lock failure write the entry, print the exact row and exit non-zero; entry files are created exclusively so nothing is silently overwritten.
- Added `scripts/wf_tests/` (19 unittest cases, including 20 concurrent `wf learn add` and 10 concurrent `wf log` processes asserting no lost index row, and the legacy `check-learnings.sh` passing on the fixture) and `scripts/validation/wf-selftest.sh` to run the suite.

## Verification
- `bash scripts/validation/wf-selftest.sh` — 19 tests, OK (macOS, Python 3.15.2).
- Concurrency leg re-run verbosely: `Ran 2 tests ... OK`.
- The `ubuntu-latest` CI leg is pending push authorization (decision D-7 in the host plan).
