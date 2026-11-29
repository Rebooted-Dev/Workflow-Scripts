"""Tests for wf log and wf trouble."""
import os
import time
import unittest

try:
    from . import fixtures
except ImportError:
    import fixtures


class TestLog(unittest.TestCase):
    def test_log_creates_entry_and_prepends_row(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "log", "added", "Add the widget", "--date", "2026-11-30", "--notes", "ships it")
        self.assertEqual(result.returncode, 0, result.stderr)
        rel = "added/2026-11-30-added-add-the-widget.md"
        path = os.path.join(meta, "changelog", rel)
        self.assertTrue(os.path.isfile(path))
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        self.assertIn("**Date:** 2026-11-30", text)
        self.assertIn("**Type:** added", text)
        rows = fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn("| 2026-11-30 | added | Add the widget | added/2026-11-30-added-add-the-widget.md | ships it |", rows[0])

    def test_log_is_idempotent_on_title(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        for _ in range(2):
            result = fixtures.run_wf(root, "log", "added", "Add the widget", "--date", "2026-11-30")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 1)

    def test_log_restores_missing_index_row_for_orphan_entry(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        rel = "added/2026-11-30-added-orphan-widget.md"
        path = os.path.join(meta, "changelog", rel)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("# Orphan widget\n\n**Date:** 2026-11-30\n**Type:** added\n\nOriginal text.\n")
        result = fixtures.run_wf(root, "log", "added", "Orphan widget", "--date", "2026-11-30")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("restored missing index row", result.stdout)
        with open(path, encoding="utf-8") as handle:
            self.assertIn("Original text.", handle.read())
        rows = fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn(rel, rows[0])

    def test_log_rejects_unknown_type_pipe_newlines_and_bad_dates(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        self.assertEqual(fixtures.run_wf(root, "log", "nonsense", "X").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "log", "added", "bad | title").returncode, 2)
        for bad_title in ("line1\nline2", "line1\rline2", "trailing\n"):
            res = fixtures.run_wf(root, "log", "added", bad_title)
            self.assertEqual(res.returncode, 2)
            self.assertIn("title must be a single line", res.stderr)
        for bad_notes in ("n1\nn2", "n1\rn2"):
            res = fixtures.run_wf(root, "log", "added", "Good title", "--notes", bad_notes)
            self.assertEqual(res.returncode, 2)
            self.assertIn("notes must be a single line", res.stderr)
        for bad_date in ("2026-99-99", "2026-02-30", "20261130"):
            res = fixtures.run_wf(root, "log", "added", "Date test", "--date", bad_date)
            self.assertEqual(res.returncode, 2)
            self.assertIn("invalid date", res.stderr)

    def test_log_lock_error_fallback_writes_entry_and_prints_manual_row(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        lock_dir = os.path.join(meta, ".wf")
        os.makedirs(lock_dir, exist_ok=True)
        lock_path = os.path.join(lock_dir, "lock")
        with open(lock_path, "w", encoding="utf-8") as handle:
            handle.write(f"99999 {int(time.time())} busy\n")
        result = fixtures.run_wf(root, "log", "added", "Busy lock change", "--date", "2026-11-30")
        self.assertEqual(result.returncode, 1)
        self.assertIn("index lock busy; add this row", result.stderr)
        self.assertIn("| 2026-11-30 | added | Busy lock change |", result.stderr)
        entry_path = os.path.join(meta, "changelog", "added", "2026-11-30-added-busy-lock-change.md")
        self.assertTrue(os.path.isfile(entry_path))
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 0)


class TestTrouble(unittest.TestCase):
    def test_trouble_creates_open_entry_with_all_sections(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "trouble", "environment", "Disk full spin",
                                 "--date", "2026-11-30", "--symptom", "loop repeats")
        self.assertEqual(result.returncode, 0, result.stderr)
        rel = "environment/2026-11-30-environment-disk-full-spin.md"
        path = os.path.join(meta, "troubleshooting", rel)
        self.assertTrue(os.path.isfile(path))
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        for section in ("## Symptom", "## Root Cause", "## Fix", "## Verification", "## Notes"):
            self.assertIn(section, text)
        self.assertIn("**Status:** OPEN", text)
        rows = fixtures.data_rows(os.path.join(meta, "troubleshooting", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn("| 2026-11-30 | environment | Disk full spin | environment/2026-11-30-environment-disk-full-spin.md | OPEN |", rows[0])

    def test_trouble_is_idempotent(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        for _ in range(2):
            result = fixtures.run_wf(root, "trouble", "build", "Flaky build", "--date", "2026-11-30")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "troubleshooting", "index.md"))), 1)

    def test_trouble_rejects_newlines_and_bad_dates(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        self.assertEqual(fixtures.run_wf(root, "trouble", "build", "Bad\ntitle").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "trouble", "build", "Good", "--symptom", "a\rb").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "trouble", "build", "Good", "--date", "2026-04-31").returncode, 2)


if __name__ == "__main__":
    unittest.main()
