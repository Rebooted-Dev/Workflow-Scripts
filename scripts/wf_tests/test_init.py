"""Tests for wf init."""
import os
import unittest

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

    def test_init_fails_on_missing_structure(self):
        import tempfile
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
