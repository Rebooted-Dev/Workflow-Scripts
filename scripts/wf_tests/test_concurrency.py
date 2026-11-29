"""AC-2: concurrent writers never lose an index row, and locking handles stale/race/CAS cleanly."""
import os
import subprocess
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest import mock

try:
    from . import fixtures
except ImportError:
    import fixtures


def _run(args):
    return subprocess.run(args, capture_output=True, text=True)


class TestConcurrency(unittest.TestCase):
    def test_20_parallel_learn_adds_lose_nothing(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        commands = [
            [fixtures.WF_PY, fixtures.WF, "--root", root, "learn", "add", "code",
             f"concurrent finding {i}", "--date", "2026-11-30", "--source", "command: fixture"]
            for i in range(20)
        ]
        with ThreadPoolExecutor(max_workers=20) as pool:
            results = list(pool.map(_run, commands))
        failures = [(r.returncode, r.stderr) for r in results if r.returncode != 0]
        self.assertEqual(failures, [], failures)
        entries = os.listdir(os.path.join(meta, "learnings", "code"))
        self.assertEqual(len([e for e in entries if e.endswith(".md")]), 20)
        index_path = os.path.join(meta, "learnings", "index.md")
        self.assertEqual(len(fixtures.data_rows(index_path)), 20)
        self.assertEqual(fixtures.run_wf(root, "learn", "check").returncode, 0)
        legacy = _run(["bash", fixtures.CHECK_LEARNINGS, os.path.join(meta, "learnings")])
        self.assertEqual(legacy.returncode, 0, legacy.stderr)

    def test_10_parallel_log_adds_lose_nothing(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        commands = [
            [fixtures.WF_PY, fixtures.WF, "--root", root, "log", "added",
             f"parallel change {i}", "--date", "2026-11-30"]
            for i in range(10)
        ]
        with ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(_run, commands))
        failures = [(r.returncode, r.stderr) for r in results if r.returncode != 0]
        self.assertEqual(failures, [], failures)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 10)

    def test_concurrent_identical_log_is_idempotent(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        commands = [
            [fixtures.WF_PY, fixtures.WF, "--root", root, "log", "added",
             "Same concurrent title", "--date", "2026-11-30"]
            for _ in range(10)
        ]
        with ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(_run, commands))
        failures = [(r.returncode, r.stderr) for r in results if r.returncode != 0]
        self.assertEqual(failures, [], failures)
        self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 1)
        added_files = [f for f in os.listdir(os.path.join(meta, "changelog", "added")) if f.endswith(".md")]
        self.assertEqual(len(added_files), 1)

    def test_stale_lock_recovery_does_not_burn_attempts_and_verifies_ownership(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        from wflib import common

        lock_dir = os.path.join(meta, ".wf")
        os.makedirs(lock_dir, exist_ok=True)
        lock_path = os.path.join(lock_dir, "lock")
        with open(lock_path, "w", encoding="utf-8") as handle:
            handle.write("99999 1000 oldtoken\n")
        old = time.time() - (common.LOCK_STALE_SECONDS + 30)
        os.utime(lock_path, (old, old))

        with mock.patch.object(common, "LOCK_ATTEMPTS", 1):
            with common.Lock(meta) as lk:
                content = common.read_text(lock_path).strip().split()
                self.assertEqual(len(content), 3)
                self.assertEqual(content[0], str(os.getpid()))
                self.assertEqual(content[2], lk.token)
                # Simulate another process stealing/replacing the lock with a different token
                with open(lock_path, "w", encoding="utf-8") as handle:
                    handle.write("88888 9999 othertoken\n")
            # __exit__ must NOT unlink a lock owned by another token
            self.assertTrue(os.path.isfile(lock_path))
            self.assertIn("othertoken", common.read_text(lock_path))
            os.unlink(lock_path)

    def test_concurrent_stale_lock_recovery_keeps_winner_lock(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        from wflib import common

        lock_dir = os.path.join(meta, ".wf")
        os.makedirs(lock_dir, exist_ok=True)
        lock_path = os.path.join(lock_dir, "lock")
        with open(lock_path, "w", encoding="utf-8") as handle:
            handle.write("99999 1000 stale\n")
        old = time.time() - (common.LOCK_STALE_SECONDS + 30)
        os.utime(lock_path, (old, old))

        def _acquire_and_hold(idx):
            with common.Lock(meta) as lk:
                # Winner's lock must stay present with its own token throughout hold
                token_now = common.read_text(lock_path).strip().split()[2]
                self.assertEqual(token_now, lk.token)
                time.sleep(0.05)
                return idx

        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(_acquire_and_hold, range(4)))
        self.assertEqual(sorted(results), [0, 1, 2, 3])
        self.assertFalse(os.path.exists(lock_path))

    def test_prepend_row_detects_external_write_with_expected_hash(self):
        root, meta = fixtures.build_repo()
        self.addCleanup(fixtures.cleanup, root)
        from wflib import common

        index_path = os.path.join(meta, "changelog", "index.md")
        pre_text = common.read_text(index_path)
        pre_hash = common.content_hash(pre_text)
        # External write happens between pre-read and prepend_row
        with open(index_path, "a", encoding="utf-8") as handle:
            handle.write("| 2026-11-30 | added | External | added/ext.md | ext |\n")
        with self.assertRaises(common.WfError) as ctx:
            common.prepend_row(
                meta, index_path,
                "| 2026-11-30 | added | Mine | added/mine.md | mine |",
                expected_hash=pre_hash,
            )
        self.assertIn("changed externally", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
