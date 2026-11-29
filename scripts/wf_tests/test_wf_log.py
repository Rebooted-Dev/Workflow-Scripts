"""Tests for wf log and wf trouble."""
import os
import unittest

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

    def test_log_rejects_unknown_type_and_pipe_title(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        self.assertEqual(fixtures.run_wf(root, "log", "nonsense", "X").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "log", "added", "bad | title").returncode, 2)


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


if __name__ == "__main__":
    unittest.main()
