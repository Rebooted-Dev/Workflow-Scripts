"""Tests for wf learn add / check / digest / approve."""
import os
import re
import unittest

import fixtures


class TestLearnAdd(unittest.TestCase):
    def test_add_creates_noted_entry_with_five_sections(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "learn", "add", "code", "Close the sqlite handle",
                                 "--date", "2026-11-30", "--source", "command: pytest -q")
        self.assertEqual(result.returncode, 0, result.stderr)
        rel = "code/2026-11-30-code-close-the-sqlite-handle.md"
        path = os.path.join(meta, "learnings", rel)
        self.assertTrue(os.path.isfile(path))
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        self.assertIn("**Status:** NOTED", text)
        self.assertIn("**Source:** command: pytest -q", text)
        for section in ("## Situation", "## Pattern to avoid", "## Better approach",
                        "## Verification", "## Notes"):
            self.assertIn(section, text)
        rows = fixtures.data_rows(os.path.join(meta, "learnings", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn("| NOTED |", rows[0])

    def test_add_refuses_to_duplicate_changelog_or_trouble_title(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "log", "fixed", "Close the sqlite handle", "--date", "2026-11-30")
        result = fixtures.run_wf(root, "learn", "add", "code", "Close the sqlite handle", "--date", "2026-11-30")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("already recorded", result.stdout)
        self.assertFalse(os.path.exists(os.path.join(meta, "learnings", "code", "2026-11-30-code-close-the-sqlite-handle.md")))
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "learnings", "index.md"))), 0)

    def test_add_default_source_is_unverified_placeholder(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "tooling", "Default source", "--date", "2026-11-30")
        with open(os.path.join(meta, "learnings", "tooling", "2026-11-30-tooling-default-source.md"),
                  encoding="utf-8") as handle:
            text = handle.read()
        self.assertRegex(text, r"\*\*Source:\*\* unverified")


class TestLearnCheck(unittest.TestCase):
    def test_check_passes_on_clean_fixture(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Clean entry", "--date", "2026-11-30")
        result = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_check_flags_active_without_approval(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Rogue active",
                        "--date", "2026-11-30", "--source", "command: x")
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-rogue-active.md")
        text = open(path, encoding="utf-8").read().replace("**Status:** NOTED", "**Status:** ACTIVE")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        index = os.path.join(meta, "learnings", "index.md")
        rows = open(index, encoding="utf-8").read().replace("| NOTED |", "| ACTIVE; |")
        with open(index, "w", encoding="utf-8") as handle:
            handle.write(rows)
        result = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(result.returncode, 1)
        joined = result.stderr
        self.assertIn("ACTIVE needs an **Approved:**", joined)
        self.assertIn("no rule text after 'ACTIVE;'", joined)

    def test_check_allows_missing_notes_before_cutoff(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Legacy entry", "--date", "2026-11-01")
        path = os.path.join(meta, "learnings", "code", "2026-11-01-code-legacy-entry.md")
        text = open(path, encoding="utf-8").read()
        text = re.sub(r"## Notes\n- None\.\n", "", text)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        result = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(result.returncode, 0, result.stderr)


class TestLearnDigestApprove(unittest.TestCase):
    def test_digest_is_read_only_and_lists_noted(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "First", "--date", "2026-11-30")
        fixtures.run_wf(root, "learn", "add", "tooling", "Second", "--date", "2026-11-29")
        result = fixtures.run_wf(root, "learn", "digest", "--top", "1")
        self.assertEqual(result.returncode, 0)
        self.assertIn("2 NOTED entries", result.stdout)
        self.assertIn("First", result.stdout)
        self.assertNotIn("Second", result.stdout)
        self.assertIn("propose: wf learn approve", result.stdout)

    def test_approve_promotes_with_rule_and_approved_line(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Approvable",
                        "--date", "2026-11-30", "--source", "command: pytest")
        result = fixtures.run_wf(root, "learn", "approve", "code/2026-11-30-code-approvable.md",
                                 "--approved", "2026-12-01", "--rule", "Close handles before exit")
        self.assertEqual(result.returncode, 0, result.stderr)
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-approvable.md")
        text = open(path, encoding="utf-8").read()
        self.assertIn("**Status:** ACTIVE", text)
        self.assertIn("**Approved:** 2026-12-01", text)
        index = open(os.path.join(meta, "learnings", "index.md"), encoding="utf-8").read()
        self.assertIn("| ACTIVE; Close handles before exit |", index)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)

    def test_approve_refuses_unverified_source(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Unverified", "--date", "2026-11-30")
        result = fixtures.run_wf(root, "learn", "approve", "code/2026-11-30-code-unverified.md",
                                 "--approved", "2026-12-01", "--rule", "Rule")
        self.assertEqual(result.returncode, 1)
        self.assertIn("verified Source", result.stderr)
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-unverified.md")
        self.assertIn("**Status:** NOTED", open(path, encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
