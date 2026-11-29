"""Tests for wf init and Conf defaults/discovery."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

try:
    from . import fixtures
except ImportError:
    import fixtures


class TestInit(unittest.TestCase):
    def test_init_writes_conf_and_conf_loads(self):
        root, _meta = fixtures.build_repo(with_conf=False)
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "init", root)
        self.assertEqual(result.returncode, 0, result.stderr)
        conf_path = os.path.join(root, "project", "wf.conf")
        self.assertTrue(os.path.isfile(conf_path))
        from wflib import common
        conf = common.Conf(root)
        self.assertEqual(sorted(conf.changelog_types), sorted(fixtures.CHANGELOG_TYPES))
        self.assertEqual(sorted(conf.trouble_categories), sorted(fixtures.TROUBLE_CATS))
        self.assertEqual(sorted(conf.learn_categories), sorted(fixtures.LEARN_CATS))
        self.assertEqual(conf.completed_dir, os.path.join(root, "project", "plans-completed"))
        self.assertEqual(conf.completed_index, os.path.join(root, "project", "plans-completed", "index.md"))
        self.assertEqual(conf.troubleshooting_index, conf.trouble_index)

    def test_conf_backward_compatible_defaults(self):
        root, meta = fixtures.build_repo(with_conf=True)
        self.addCleanup(fixtures.cleanup, root)
        from wflib import common
        conf = common.Conf(root)
        self.assertEqual(conf.completed_dir, os.path.join(meta, "plans-completed"))
        self.assertEqual(conf.completed_index, os.path.join(meta, "plans-completed", "index.md"))
        self.assertEqual(conf.changelog_index, os.path.join(meta, "changelog", "index.md"))
        self.assertEqual(conf.troubleshooting_index, os.path.join(meta, "troubleshooting", "index.md"))
        self.assertEqual(conf.learnings_index, os.path.join(meta, "learnings", "index.md"))

    def test_init_refuses_overwrite_without_force_and_supports_upgrade_and_force(self):
        root, meta = fixtures.build_repo(with_conf=True)
        self.addCleanup(fixtures.cleanup, root)
        conf_path = os.path.join(meta, "wf.conf")
        with open(conf_path, "w", encoding="utf-8") as handle:
            handle.write(
                "changelog_types=added fixed\n"
                "troubleshooting_categories=build\n"
                "learnings_categories=code\n"
                "legacy_notes_cutoff=2026-11-30\n"
            )
        refused = fixtures.run_wf(root, "init", root)
        self.assertEqual(refused.returncode, 2)
        self.assertIn("--upgrade", refused.stderr)

        upgraded = fixtures.run_wf(root, "init", root, "--upgrade")
        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        with open(conf_path, encoding="utf-8") as handle:
            upgraded_text = handle.read()
        self.assertIn("changelog_types=added fixed", upgraded_text)
        self.assertIn("legacy_notes_cutoff=2026-11-30", upgraded_text)
        self.assertIn("completed_dir=plans-completed", upgraded_text)
        self.assertIn("completed_index=plans-completed/index.md", upgraded_text)
        self.assertIn("changelog_index=changelog/index.md", upgraded_text)

        forced = fixtures.run_wf(root, "init", root, "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        from wflib import common
        conf = common.Conf(root)
        self.assertEqual(sorted(conf.changelog_types), sorted(fixtures.CHANGELOG_TYPES))

    def test_init_fails_on_empty_discovered_categories(self):
        root, meta = fixtures.build_repo(with_conf=False)
        self.addCleanup(fixtures.cleanup, root)
        for type_name in fixtures.CHANGELOG_TYPES:
            shutil.rmtree(os.path.join(meta, "changelog", type_name))
        result = fixtures.run_wf(root, "init", root)
        self.assertEqual(result.returncode, 2)
        self.assertIn("changelog_types", result.stderr)

    def test_init_and_upward_find_root_on_00_project(self):
        root, meta = fixtures.build_repo(with_conf=False)
        self.addCleanup(fixtures.cleanup, root)
        meta_00 = os.path.join(root, "00-project")
        os.rename(meta, meta_00)
        init_res = fixtures.run_wf(root, "init", root)
        self.assertEqual(init_res.returncode, 0, init_res.stderr)
        self.assertTrue(os.path.isfile(os.path.join(meta_00, "wf.conf")))
        nested = os.path.join(meta_00, "learnings", "code")
        upward = subprocess.run(
            [sys.executable, fixtures.WF, "log", "added", "Upward test", "--date", "2026-11-30"],
            cwd=nested, capture_output=True, text=True,
        )
        self.assertEqual(upward.returncode, 0, upward.stderr)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta_00, "changelog", "index.md"))), 1)

    def test_init_fails_on_missing_structure(self):
        root = tempfile.mkdtemp(prefix="wf-test-empty-")
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "init", root)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("no project/", result.stderr)

    def test_missing_conf_fails_closed(self):
        root, _meta = fixtures.build_repo(with_conf=False)
        self.addCleanup(fixtures.cleanup, root)
        result = fixtures.run_wf(root, "log", "added", "Nothing")
        self.assertEqual(result.returncode, 2, result.stderr)


if __name__ == "__main__":
    unittest.main()
