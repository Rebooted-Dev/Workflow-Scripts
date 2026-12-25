"""Unit tests for wf sync symlink resolution and single physical checkout updates."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from wf_tests import fixtures


def _git(cwd, *args):
    return subprocess.run(["git", "-C", cwd, *args], text=True, capture_output=True, check=True)


class WfSyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.bare = os.path.join(self.root, "upstream.git")
        subprocess.run(["git", "init", "--bare", self.bare], text=True, capture_output=True, check=True)

        self.seed = os.path.join(self.root, "seed")
        subprocess.run(["git", "clone", self.bare, self.seed], text=True, capture_output=True, check=True)
        _git(self.seed, "config", "user.email", "test@example.com")
        _git(self.seed, "config", "user.name", "Test User")
        _git(self.seed, "checkout", "-b", "main")
        with open(os.path.join(self.seed, "README.md"), "w", encoding="utf-8") as f:
            f.write("v1\n")
        _git(self.seed, "add", "README.md")
        _git(self.seed, "commit", "-m", "init")
        _git(self.seed, "push", "-u", "origin", "main")

        self.master = os.path.join(self.root, "Shared-Common-Library", "Workflow-Scripts")
        os.makedirs(os.path.dirname(self.master))
        subprocess.run(["git", "clone", "-b", "main", self.bare, self.master], text=True, capture_output=True, check=True)

        # Advance upstream by 1 commit so master is behind.
        with open(os.path.join(self.seed, "README.md"), "w", encoding="utf-8") as f:
            f.write("v2\n")
        _git(self.seed, "add", "README.md")
        _git(self.seed, "commit", "-m", "v2")
        _git(self.seed, "push", "origin", "main")

        # Two consumer projects symlinking to the same physical master checkout.
        self.proj_a = os.path.join(self.root, "consumers", "ProjA")
        self.proj_b = os.path.join(self.root, "consumers", "ProjB")
        os.makedirs(self.proj_a)
        os.makedirs(self.proj_b)
        os.symlink(self.master, os.path.join(self.proj_a, "Workflow-Scripts"))
        os.symlink(self.master, os.path.join(self.proj_b, "Workflow-Scripts"))

        self._orig_allow = os.environ.get("WF_SYNC_ALLOW_ANY_REMOTE")
        os.environ["WF_SYNC_ALLOW_ANY_REMOTE"] = "1"

    def tearDown(self):
        if self._orig_allow is None:
            os.environ.pop("WF_SYNC_ALLOW_ANY_REMOTE", None)
        else:
            os.environ["WF_SYNC_ALLOW_ANY_REMOTE"] = self._orig_allow
        self.tmp.cleanup()

    def test_auto_discovers_symlinks_and_updates_physical_master_once(self):
        res = fixtures.run_wf(
            self.root,
            "sync", "--auto", "--base-dir", os.path.join(self.root, "consumers"),
            "--branch", "main", "--status",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.count("BEHIND"), 1, res.stdout)
        self.assertIn("ProjA", res.stdout)
        self.assertIn("ProjB", res.stdout)
        self.assertIn(os.path.realpath(self.master), res.stdout)

        res2 = fixtures.run_wf(
            self.root,
            "sync", "--target", self.proj_a, "--target", self.proj_b,
            "--branch", "main",
        )
        self.assertEqual(res2.returncode, 0, res2.stderr)
        self.assertEqual(res2.stdout.count("UPDATED"), 1, res2.stdout)
        self.assertIn("ProjA, ProjB", res2.stdout)
        with open(os.path.join(self.master, "README.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "v2\n")

    def test_nested_copy_cannot_fetch_or_update_parent(self):
        parent = Path(self.master)
        (parent / "Workflow-Scripts").mkdir()

        def snapshot():
            return (_git(self.master, "show-ref", "--head").stdout,
                    _git(self.master, "ls-files", "--stage").stdout,
                    (parent / "README.md").read_bytes(),
                    (parent / ".git/FETCH_HEAD").exists())

        before = snapshot()
        res = fixtures.run_wf(self.root, "sync", "--projects", self.master, "--branch", "main")
        self.assertEqual(snapshot(), before)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("not its own git repository root", res.stderr)

    def test_broken_alias_fails(self):
        os.symlink(self.root + "/missing", self.root + "/Workflow-Scripts")
        res = fixtures.run_wf(self.root, "sync", "--target", self.root, "--branch", "main")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("broken Workflow-Scripts symlink", res.stderr)

    def test_dry_run_does_not_mutate_behind_checkout(self):
        before = _git(self.master, "rev-parse", "HEAD").stdout.strip()
        res = fixtures.run_wf(self.root, "sync", "--target", self.proj_a, "--branch", "main", "--dry-run")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("DRY-RUN", res.stdout)
        self.assertEqual(_git(self.master, "rev-parse", "HEAD").stdout.strip(), before)


if __name__ == "__main__":
    unittest.main()
