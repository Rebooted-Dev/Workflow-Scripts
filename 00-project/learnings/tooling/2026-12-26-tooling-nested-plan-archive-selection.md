# Check archive selection for independent plans in one folder
**Date:** 2026-12-26
**Category:** tooling
**Status:** NOTED
**Source:** file: `scripts/wflib/archivecmd.py:75–93,329–343` at `a7acbee`; read-only `_detect_bundle_mode` comparison on the nested unified draft.

---

## Situation
- The artifact table names the plan's own subfolder. That alone can select the parent directory for archival.

## Pattern to avoid
- Assuming naming one plan always moves only that file.

## Better approach
- Distinguish independent siblings from a package. For a single plan, require an explicit `--flat` preview and verify the source set before any authorized terminal operation.

## Verification
- The mode detector returned `True` with default options and `False` with `force_flat=True` on the same text and path. No files were archived.

## Notes
- [Source comparison](../../research/autonomy-reconciliation-261226-1227-gpt-6-3-astra.md).
