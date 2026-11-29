# Evict residue, make health-check cross-platform/harness-aware, and add symlink-safe wf sync (S3.4, S3.5)

**Date:** 2026-11-30
**Type:** changed

## Summary
- **S3.4 residue eviction (D-6):**
  - Preserved pre-eviction files on git branch `archive/v1.82-residue` (`dae7278`).
  - Removed pure app artifacts (`07-deployment/07-*.plan.md`, `07-deployment/08b-*`, `08-API-Integration/backups/**`, `08-API-Integration/02-AI-SDK/src-core/**`, `08-API-Integration/2026-06-03-*`, `08-API-Integration/OPTIMIZATION_HISTORY.md`) and held `11-Skills/` skill bundles + candidate scan, while keeping active generic/consumer guides (`cloud-deployment-evidence.md`, `08-port-relocation/`, `03-higgsfield-mcp/`, `09-*`/`10-*`/`11-*`).
  - Replaced `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/*.md` and `11-Skills/README.md` with one-release redirect stubs and recorded the full per-file classification and 4-consumer inbound-link census in `MOVED.md`.
- **S3.5 health-check portability/harness awareness and symlink-safe sync:**
  - Replaced macOS-only `stat -f '%Lp'` in `scripts/validation/health-check.sh` with a portable `file_mode()` helper (`stat -f`, `stat -c`, Python fallback).
  - Updated `check_h03` so non-git wrapper roots (such as the RadioMan outer wrapper) pass `H03` without offering `.gitignore` creation, while inner consumer git repos continue running `H03`.
  - Added `check_h17` for `GEMINI.md` and `.agents/skills/` adapter validation and added selftest cases in `scripts/validation/health-check-selftest.sh`.
  - Implemented `wf sync` (`scripts/wflib/synccmd.py`, `scripts/wf_tests/test_wf_sync.py`) and updated `scripts/pull-workflows.sh`, `scripts/update-workflows.sh`, and `scripts/sync-workflow-scripts.sh` to resolve symlinks via `realpath`/`pwd -P` and deduplicate repeated targets to one physical checkout update.

## Verification
- `python3 scripts/wf validate`: `wf validate: OK`
- `bash scripts/validation/wf-selftest.sh`: `Ran 59 tests ... OK`
- `bash scripts/validation/health-check-selftest.sh`: `health-check-selftest: OK`
- `bash scripts/validation/health-check.sh` on both RadioMan outer wrapper and inner `RadioMan-Podcaster`: `0 FAIL` (`15 PASS, 1 WARN` H11 only)
- `bash scripts/validation/check-sync-workflow-scripts.sh` and `check-update-workflows.sh`: passed.
- **Troubleshooting:** not needed — planned S3.4 residue eviction and S3.5 tooling portability/sync work.
