# Health-check selftest fails in a clean clone

**Status:** Resolved locally.

The selftest's healthy fixture expected an empty `Workflow-Scripts/` directory and a troubleshooting `build/` category. Git does not track empty directories, and the repository ignore rule excludes the build directory. In a fresh clone, the healthy case failed H02 and H03 and warned at H10; additional repair cases also attempted to initialize the absent checkout.

The selftest now materializes both directories in every copied healthy fixture before case-specific mutations. Verify with `bash scripts/validation/health-check-selftest.sh` in a fresh clone. This fix affects only test fixture setup, not consumer repair behavior.

The same clean clone also lacked the repository's empty `00-project/learnings/code/` and `communication/` categories, causing `check-learnings.sh` to fail. Tracked `.gitkeep` files retain those categories; the checker passed after adding them.
