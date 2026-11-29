# Run the new v1.83 selftests in CI
**Date:** 2026-11-30
**Type:** changed

## Summary
- `validation.yml` now runs `check-version-selftest.sh`, `check-learnings-selftest.sh` and `wf-selftest.sh`. The first v1.83 CI run was green without them, which proved the pipeline but not the new tooling on `ubuntu-latest`; this closes that gap (AC-1/AC-2 CI legs and the version checker's own cases now execute on GitHub runners).

## Verification
- Local: the three selftests pass on macOS (wf suite 23 tests). Pushed to `v1.83`; the GitHub Actions `Validation` run for this commit is the ubuntu proof.
