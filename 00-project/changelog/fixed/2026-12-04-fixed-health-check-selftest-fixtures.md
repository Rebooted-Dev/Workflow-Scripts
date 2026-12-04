# Restore health-check selftest fixture directories

The health-check selftest now creates its empty nested workflow checkout and build-log category in each disposable fixture copy, including the H09 and H10 repair cases. This makes the fixture independent of untracked directories left in a developer checkout. See the matching [troubleshooting record](../../troubleshooting/workflow/2026-12-04-workflow-health-check-selftest-fixtures.md).

Track placeholders for the repository's empty learnings categories so its learnings checker also works after a clean clone.
