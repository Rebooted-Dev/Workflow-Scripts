"""Tests for wf learn add / adopt / check / digest / approve."""
import argparse
import os
import re
import shutil
import time
import unittest
from unittest import mock

try:
    from . import fixtures
except ImportError:
    import fixtures


def _read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def _write(path, content):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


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
        text = _read(path)
        self.assertIn("**Status:** NOTED", text)
        self.assertIn("**Source:** command: pytest -q", text)
        for section in ("## Situation", "## Pattern to avoid", "## Better approach",
                        "## Verification", "## Notes"):
            self.assertIn(section, text)
        rows = fixtures.data_rows(os.path.join(meta, "learnings", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn("| NOTED |", rows[0])

    def test_add_creates_missing_category_directory(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        shutil.rmtree(os.path.join(meta, "learnings", "code"))
        result = fixtures.run_wf(root, "learn", "add", "code", "Recreate dir",
                                 "--date", "2026-11-30", "--source", "command: test")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(os.path.isfile(os.path.join(meta, "learnings", "code", "2026-11-30-code-recreate-dir.md")))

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
        text = _read(os.path.join(meta, "learnings", "tooling", "2026-11-30-tooling-default-source.md"))
        self.assertRegex(text, r"\*\*Source:\*\* unverified")

    def test_add_rejects_newlines_and_invalid_dates(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        self.assertEqual(fixtures.run_wf(root, "learn", "add", "code", "Bad\ntitle").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "learn", "add", "code", "Bad\rtitle").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "learn", "add", "code", "Good", "--source", "a\nb").returncode, 2)
        self.assertEqual(fixtures.run_wf(root, "learn", "add", "code", "Good", "--date", "2026-02-30").returncode, 2)


class TestLearnCheck(unittest.TestCase):
    def test_fix_does_not_follow_traversal_or_symlink(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Safe", "--date", "2026-11-30")
        rel = "code/2026-11-30-code-safe.md"
        path = os.path.join(meta, "learnings", rel)
        index = os.path.join(meta, "learnings", "index.md")
        original = _read(index)
        outside = os.path.join(meta, os.path.basename(path))
        os.rename(path, outside)
        _write(outside, _read(outside).split("## Notes")[0])
        before = _read(outside)
        _write(index, original.replace(rel, "code/../../" + os.path.basename(path)))
        self.assertEqual(fixtures.run_wf(root, "learn", "check", "--fix").returncode, 1)
        self.assertEqual(_read(outside), before)
        _write(index, original)
        os.symlink(outside, path)
        self.assertEqual(fixtures.run_wf(root, "learn", "check", "--fix").returncode, 1)
        self.assertEqual(_read(outside), before)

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
        _write(path, _read(path).replace("**Status:** NOTED", "**Status:** ACTIVE"))
        index = os.path.join(meta, "learnings", "index.md")
        _write(index, _read(index).replace("| NOTED |", "| ACTIVE; |"))
        result = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(result.returncode, 1)
        joined = result.stderr
        self.assertIn("ACTIVE needs an **Approved:**", joined)
        self.assertIn("no rule text after 'ACTIVE;'", joined)
        _write(index, _read(index).replace("ACTIVE;", "ACTIVE; valid rule"))
        _write(path, _read(path).replace("**Status:** ACTIVE", "**Status:** ACTIVE\n**Approved:** 2026-02-30"))
        self.assertIn("ACTIVE needs an **Approved:**", fixtures.run_wf(root, "learn", "check").stderr)

    def test_check_allows_missing_notes_before_cutoff_and_prints_legacy_summary(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Legacy entry", "--date", "2026-11-01")
        path = os.path.join(meta, "learnings", "code", "2026-11-01-code-legacy-entry.md")
        text = re.sub(r"## Notes\n- None\.\n", "", _read(path))
        _write(path, text)
        result = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 legacy entries dated before 2026-11-29", result.stdout)

    def test_check_fix_repairs_post_cutoff_and_exits_zero(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Needs fix", "--date", "2026-11-30")
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-needs-fix.md")
        text = re.sub(r"## Verification\n- None\.\n\n## Notes\n- None\.\n", "", _read(path))
        # Also test heading regex vs substring: prose containing "## Notes" must not satisfy heading check
        text += "\nSee ## Notes in template.\n"
        _write(path, text)
        before = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(before.returncode, 1)
        self.assertIn("missing section '## Verification'", before.stderr)
        self.assertIn("missing section '## Notes'", before.stderr)

        fixed = fixtures.run_wf(root, "learn", "check", "--fix")
        self.assertEqual(fixed.returncode, 0, fixed.stderr)
        self.assertIn("fixed by appending Verification, Notes", fixed.stdout)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)

    def test_check_fix_respects_include_legacy(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Old broken", "--date", "2026-11-01")
        path = os.path.join(meta, "learnings", "code", "2026-11-01-code-old-broken.md")
        text = re.sub(r"## Situation\n[^\n]+\n\n", "", _read(path))
        text = re.sub(r"## Notes\n- None\.\n", "", text)
        _write(path, text)

        without_legacy = fixtures.run_wf(root, "learn", "check", "--fix")
        self.assertEqual(without_legacy.returncode, 1)
        self.assertIn("missing section '## Situation'", without_legacy.stderr)

        with_legacy = fixtures.run_wf(root, "learn", "check", "--fix", "--include-legacy")
        self.assertEqual(with_legacy.returncode, 0, with_legacy.stderr)
        self.assertIn("fixed by appending Situation, Notes", with_legacy.stdout)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)

    def test_check_flags_malformed_and_non_20xx_rows(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        index = os.path.join(meta, "learnings", "index.md")
        _write(index, _read(index) + "| 1999-01-01 | code | Old |\n")
        res = fixtures.run_wf(root, "learn", "check")
        self.assertEqual(res.returncode, 1)
        self.assertIn("malformed row", res.stderr)


class TestLearnAdopt(unittest.TestCase):
    ENTRY = ("# Preexisting orphan\n\n"
             "**Date:** 2026-11-29\n"
             "**Category:** code\n"
             "**Status:** NOTED\n"
             "**Source:** command: earlier session\n\n"
             "## Situation\n- x\n\n"
             "## Pattern to avoid\n- None.\n\n"
             "## Better approach\n- None.\n\n"
             "## Verification\n- None.\n\n"
             "## Notes\n- None.\n")

    def test_adopt_adds_row_without_touching_entry(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        rel = "code/2026-11-29-code-preexisting-orphan.md"
        path = os.path.join(meta, "learnings", rel)
        _write(path, self.ENTRY)
        before = _read(path)
        result = fixtures.run_wf(root, "learn", "adopt", rel)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(_read(path), before)
        rows = fixtures.data_rows(os.path.join(meta, "learnings", "index.md"))
        self.assertEqual(len(rows), 1)
        self.assertIn("| 2026-11-29 | code | Preexisting orphan | code/2026-11-29-code-preexisting-orphan.md | NOTED |", rows[0])
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)
        again = fixtures.run_wf(root, "learn", "adopt", rel)
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "learnings", "index.md"))), 1)

    def test_adopt_refuses_wrong_category_and_non_noted_status(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        bad_cat = "code/2026-11-29-code-bad-category.md"
        _write(os.path.join(meta, "learnings", bad_cat), self.ENTRY.replace("**Category:** code", "**Category:** ui"))
        result = fixtures.run_wf(root, "learn", "adopt", bad_cat)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not in the conf", result.stderr)
        active = "code/2026-11-29-code-active-orphan.md"
        _write(os.path.join(meta, "learnings", active), self.ENTRY.replace("**Status:** NOTED", "**Status:** ACTIVE"))
        result = fixtures.run_wf(root, "learn", "adopt", active)
        self.assertEqual(result.returncode, 1)
        self.assertIn("needs its index suffix", result.stderr)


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

    def test_digest_since_filters_and_rejects_bad_date(self):
        root, _meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Recent", "--date", "2026-11-30")
        fixtures.run_wf(root, "learn", "add", "tooling", "Older", "--date", "2026-11-20")
        filtered = fixtures.run_wf(root, "learn", "digest", "--since", "2026-11-25")
        self.assertEqual(filtered.returncode, 0)
        self.assertIn("1 NOTED entries", filtered.stdout)
        self.assertIn("Recent", filtered.stdout)
        self.assertNotIn("Older", filtered.stdout)
        bad = fixtures.run_wf(root, "learn", "digest", "--since", "2026-99-99")
        self.assertEqual(bad.returncode, 2)

    def test_approve_promotes_with_rule_and_approved_line(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Approvable",
                        "--date", "2026-11-30", "--source", "command: pytest")
        result = fixtures.run_wf(root, "learn", "approve", "code/2026-11-30-code-approvable.md",
                                 "--approved", "2026-12-01", "--rule", "Close handles before exit")
        self.assertEqual(result.returncode, 0, result.stderr)
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-approvable.md")
        text = _read(path)
        self.assertIn("**Status:** ACTIVE", text)
        self.assertIn("**Approved:** 2026-12-01", text)
        index = _read(os.path.join(meta, "learnings", "index.md"))
        self.assertIn("| ACTIVE; Close handles before exit |", index)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)

    def test_approve_handles_trailing_whitespace_on_noted_row(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Whitespace row",
                        "--date", "2026-11-30", "--source", "command: pytest")
        index_path = os.path.join(meta, "learnings", "index.md")
        _write(index_path, _read(index_path).replace("| NOTED |\n", "| NOTED |   \n"))
        result = fixtures.run_wf(root, "learn", "approve", "code/2026-11-30-code-whitespace-row.md",
                                 "--approved", "2026-12-01", "--rule", "Trim trailing space")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| ACTIVE; Trim trailing space |", _read(index_path))

    def test_approve_rolls_back_entry_if_index_update_fails(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Rollback case",
                        "--date", "2026-11-30", "--source", "command: pytest")
        rel = "code/2026-11-30-code-rollback-case.md"
        path = os.path.join(meta, "learnings", rel)
        index_path = os.path.join(meta, "learnings", "index.md")
        from wflib import common, learncmd

        conf = common.Conf(root)
        real_atomic = common._atomic_write

        def _fail_on_index(target, content):
            if os.path.abspath(target) == os.path.abspath(index_path):
                raise OSError("simulated disk full on index")
            return real_atomic(target, content)

        args = argparse.Namespace(files=[rel], approved="2026-12-01", rule="Should rollback")
        with mock.patch.object(common, "_atomic_write", side_effect=_fail_on_index):
            with self.assertRaises(OSError):
                learncmd.cmd_approve(conf, args)
        self.assertIn("**Status:** NOTED", _read(path))
        self.assertNotIn("**Approved:**", _read(path))
        self.assertIn("| NOTED |", _read(index_path))

    def test_approve_lock_error_leaves_entry_and_index_unchanged(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Locked approve",
                        "--date", "2026-11-30", "--source", "command: pytest")
        rel = "code/2026-11-30-code-locked-approve.md"
        path = os.path.join(meta, "learnings", rel)
        index_path = os.path.join(meta, "learnings", "index.md")
        lock_dir = os.path.join(meta, ".wf")
        os.makedirs(lock_dir, exist_ok=True)
        with open(os.path.join(lock_dir, "lock"), "w", encoding="utf-8") as handle:
            handle.write(f"99999 {int(time.time())} busy\n")
        res = fixtures.run_wf(root, "learn", "approve", rel, "--approved", "2026-12-01", "--rule", "Rule")
        self.assertEqual(res.returncode, 1)
        self.assertIn("index lock busy", res.stderr)
        self.assertIn("**Status:** NOTED", _read(path))
        self.assertIn("| NOTED |", _read(index_path))

    def test_approve_rejects_bad_rule_and_missing_index_row(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Rule check",
                        "--date", "2026-11-30", "--source", "command: pytest")
        rel = "code/2026-11-30-code-rule-check.md"
        res_nl = fixtures.run_wf(root, "learn", "approve", rel, "--approved", "2026-12-01", "--rule", "bad\nrule")
        self.assertEqual(res_nl.returncode, 2)
        self.assertIn("rule must be a single line", res_nl.stderr)
        res_long = fixtures.run_wf(root, "learn", "approve", rel, "--approved", "2026-12-01", "--rule", "x" * 121)
        self.assertEqual(res_long.returncode, 2)
        self.assertIn("rule longer than 120", res_long.stderr)
        self.assertEqual(fixtures.run_wf(root, "learn", "approve", rel, "--approved", "2026-02-30", "--rule", "ok").returncode, 2)

        # Missing index row must not flip entry file to ACTIVE
        index_path = os.path.join(meta, "learnings", "index.md")
        _write(index_path, fixtures.LEARN_INDEX)
        res_missing = fixtures.run_wf(root, "learn", "approve", rel, "--approved", "2026-12-01", "--rule", "ok")
        self.assertEqual(res_missing.returncode, 1)
        self.assertIn("no index row", res_missing.stderr)
        self.assertIn("**Status:** NOTED", _read(os.path.join(meta, "learnings", rel)))

    def test_approve_refuses_unverified_source(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "code", "Unverified", "--date", "2026-11-30")
        result = fixtures.run_wf(root, "learn", "approve", "code/2026-11-30-code-unverified.md",
                                 "--approved", "2026-12-01", "--rule", "Rule")
        self.assertEqual(result.returncode, 1)
        self.assertIn("verified Source", result.stderr)
        path = os.path.join(meta, "learnings", "code", "2026-11-30-code-unverified.md")
        self.assertIn("**Status:** NOTED", _read(path))

    def test_markdown_link_file_cell_accepted_across_learn_verbs(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        fixtures.run_wf(root, "learn", "add", "facts", "Linked row",
                        "--date", "2026-11-30", "--source", "command: test")
        rel = "facts/2026-11-30-facts-linked-row.md"
        index_path = os.path.join(meta, "learnings", "index.md")
        _write(index_path, _read(index_path).replace(f"| {rel} |", f"| [{rel}]({rel}) |"))
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)
        adopt_res = fixtures.run_wf(root, "learn", "adopt", rel)
        self.assertEqual(adopt_res.returncode, 0, adopt_res.stderr)
        self.assertIn("already has an index row", adopt_res.stdout)
        digest_res = fixtures.run_wf(root, "learn", "digest", "--top", "5")
        self.assertIn(f"({rel})", digest_res.stdout)
        approve_res = fixtures.run_wf(root, "learn", "approve", rel,
                                      "--approved", "2026-12-01", "--rule", "Accept linked rows")
        self.assertEqual(approve_res.returncode, 0, approve_res.stderr)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)


if __name__ == "__main__":
    unittest.main()
