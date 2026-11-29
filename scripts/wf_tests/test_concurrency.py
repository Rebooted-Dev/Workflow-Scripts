"""AC-2: concurrent writers never lose an index row (the lock + hash-compare write)."""
import os
import subprocess
import unittest
from concurrent.futures import ThreadPoolExecutor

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


if __name__ == "__main__":
    unittest.main()
