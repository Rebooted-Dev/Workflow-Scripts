# Materialize ignored empty fixture directories
**Date:** 2026-12-04
**Category:** tooling
**Status:** NOTED
**Source:** command: clean clone and `bash scripts/validation/health-check-selftest.sh`; `git check-ignore -v scripts/validation/fixtures/health-check/healthy/project/troubleshooting/build/.keep`

---

## Situation
- A fresh clone lacked an empty nested workflow checkout and an ignored build-log fixture directory; the healthy selftest case failed.

## Pattern to avoid
- Assume empty or ignored directories present in one working tree are present in a clean clone.

## Better approach
- Materialize required empty fixture directories in disposable setup and exercise the test from a fresh clone.

## Verification
- The clean-clone selftest reproduced missing H02/H03 paths and H10 build category; `git check-ignore` identified the build ignore rule.

## Notes
- See the health-check selftest fixture troubleshooting record.
