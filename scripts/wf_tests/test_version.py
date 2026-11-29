"""wf --version reads this checkout's VERSION declaration."""
import re
import subprocess
import sys
import unittest

try:
    from . import fixtures
except ImportError:
    import fixtures


class TestVersion(unittest.TestCase):
    def test_version_flag_prints_declared_version(self):
        result = subprocess.run([sys.executable, fixtures.WF, "--version"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Workflow-Scripts", result.stdout)
        sys.path.insert(0, fixtures.SCRIPTS)
        from wflib import common
        expected = common.declared_version()
        self.assertIn(expected, result.stdout)
        self.assertTrue(expected.startswith("v"), expected)
        self.assertNotEqual(expected, "unknown")

    def test_declared_version_matches_the_branch(self):
        sys.path.insert(0, fixtures.SCRIPTS)
        from wflib import common
        branch = subprocess.run(
            ["git", "-C", fixtures.SCRIPTS, "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True).stdout.strip()
        if branch and branch != "HEAD" and re.fullmatch(r"v[0-9]+\.[0-9]+", branch):
            self.assertEqual(common.declared_version(), branch)


if __name__ == "__main__":
    unittest.main()
