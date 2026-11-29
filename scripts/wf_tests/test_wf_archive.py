"""Tests for `wf archive` (Design 4 & AC-5 fault-injection recovery)."""
import os
import subprocess
import sys
import unittest

from wf_tests import fixtures


COMPLETED_INDEX = "# Completed Plans Index\n\n| Date | Category | Title | File | Notes |\n|---|---|---|---|---|\n"


class WfArchiveTests(unittest.TestCase):
    def setUp(self):
        self.root, self.meta = fixtures.build_repo()
        self.plans_dir = os.path.join(self.meta, "plans")
        self.completed_dir = os.path.join(self.meta, "plans-completed")
        os.makedirs(self.plans_dir, exist_ok=True)
        os.makedirs(self.completed_dir, exist_ok=True)
        self.completed_index = os.path.join(self.completed_dir, "index.md")
        self._write(self.completed_index, COMPLETED_INDEX)
        self.todo = os.path.join(self.plans_dir, "TODO.md")
        self._write(self.todo, "# Current Tasks\n\n## Active\n\n")
        with open(os.path.join(self.meta, "wf.conf"), "a", encoding="utf-8") as handle:
            handle.write("todo=plans/TODO.md\n")

    def tearDown(self):
        fixtures.cleanup(self.root)

    def _read(self, path):
        with open(path, encoding="utf-8") as handle:
            return handle.read()

    def _write(self, path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def _run(self, *args, env_extra=None):
        env = os.environ.copy()
        if env_extra:
            env.update(env_extra)
        return subprocess.run(
            [sys.executable, fixtures.WF, "--root", self.root, *args],
            capture_output=True,
            text=True,
            env=env,
        )

    def _make_flat_plan(self, name="2026-11-30-flat-plan.md"):
        p = os.path.join(self.plans_dir, name)
        doc_path = os.path.join(self.root, "docs", "overview.md")
        self._write(doc_path, "# Overview\n\nSee [flat plan](../project/plans/" + name + ").\n")
        self._write(
            p,
            """# Implementation Plan: Flat sample
**Status:** APPROVED
**Tier:** T1

## Goal
Ship flat feature.

## Change Surface
- `docs/overview.md`

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `project/plans/""" + name + """` | repo | active plan | File to `project/plans-completed/implementation/""" + name + """` | wf archive |

## Tasks
- [✅] 1. Ship feature
  - Files: [overview](../../docs/overview.md)
  - Verify: pass
- [ ] 2. Terminal gate: file the completed plan package — Open: pending — gate-owned.
  - Files: `project/plans-completed/index.md`
  - Verify: wf archive

## Success Criteria
- [✅] Feature verified
- [ ] Plan status is `✅ COMPLETED` and archived — Open: pending — gate-owned.
""",
        )
        self._write(self.todo, f"# Current Tasks\n\n## Active\n\n- [ ] [Flat sample]({name}) — Open: pending\n")
        return p, doc_path

    def _make_bundle_plan(self):
        hub = os.path.join(self.plans_dir, "demo-hub")
        plan = os.path.join(hub, "2026-11-30-hub-plan.md")
        sub = os.path.join(hub, "README.md")
        notes = os.path.join(self.meta, "build", "notes.md")
        self._write(notes, "# Build Notes\n\nTracked in [hub plan](../plans/demo-hub/2026-11-30-hub-plan.md) and [hub readme](../plans/demo-hub/README.md).\n")
        self._write(sub, "# Demo Hub\n\nMain plan: [plan](2026-11-30-hub-plan.md). Notes: [build](../../build/notes.md).\n")
        self._write(
            plan,
            """# Implementation Plan: Hub bundle sample
**Status:** IN_PROGRESS
**Tier:** T2

## Goal
Ship hub bundle.

## Change Surface
- `project/build/notes.md`

## Decision
- **Option A:** Bundle move.
- **Option B:** Single file.

**Chosen:** Option A.

## Design & Interfaces
- [Hub README](README.md)

## Failure Modes & Recovery
- Journaled resume.

## Test Strategy
- Fault injection across steps.

## Rollout & Rollback
- Archive bundle atomically.

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `project/plans/demo-hub/` | repo | active bundle | Move hub bundle to `project/plans-completed/implementation/demo-hub/` | wf archive |

## Tasks
- [✅] 1. Complete work against [notes](../../build/notes.md)
  - Files: `project/build/notes.md`
  - Verify: ok
- [ ] 2. Terminal gate: file the completed plan package — Open: pending — gate-owned.
  - Files: `project/plans-completed/index.md`
  - Verify: wf archive

## Success Criteria
- [✅] Work complete
- [ ] Plan status is `✅ COMPLETED` and filed to `plans-completed` — Open: pending — gate-owned.
""",
        )
        self._write(
            self.todo,
            "# Current Tasks\n\n## Active\n\n- [ ] [Hub bundle sample](demo-hub/2026-11-30-hub-plan.md) — Open: pending\n",
        )
        return plan, sub, notes

    def test_flat_archive_updates_indexes_todo_links_and_blocks_non_filing_open(self):
        plan, doc_path = self._make_flat_plan()
        # Refuses if a non-filing box is still unticked
        bad_plan = os.path.join(self.plans_dir, "2026-11-30-incomplete.md")
        self._write(bad_plan, self._read(plan).replace("- [✅] 1. Ship feature", "- [ ] 1. Ship feature — Open: pending"))
        bad = self._run("archive", bad_plan)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("non-filing boxes remain unticked", bad.stderr)

        res = self._run("archive", plan, "--category", "implementation")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("Package filing: VERIFIED", res.stdout)

        dst = os.path.join(self.completed_dir, "implementation", "2026-11-30-flat-plan.md")
        self.assertFalse(os.path.exists(plan))
        self.assertTrue(os.path.isfile(dst))
        dst_text = self._read(dst)
        self.assertIn("**Status:** ✅ COMPLETED", dst_text)
        self.assertIn("**Package filing:** VERIFIED", dst_text)
        self.assertNotIn("- [ ]", dst_text)
        self.assertIn("../../../docs/overview.md", dst_text)

        self.assertIn("../project/plans-completed/implementation/2026-11-30-flat-plan.md", self._read(doc_path))
        self.assertIn("- [✅] [Flat sample](../plans-completed/implementation/2026-11-30-flat-plan.md)", self._read(self.todo))
        self.assertEqual(len(fixtures.data_rows(self.completed_index)), 1)
        self.assertEqual(len(fixtures.data_rows(os.path.join(self.meta, "changelog", "index.md"))), 1)

        # Journal removed and repo links validate cleanly
        wf_dir = os.path.join(self.meta, ".wf")
        leftover = [f for f in os.listdir(wf_dir) if f.startswith("archive-")] if os.path.isdir(wf_dir) else []
        self.assertEqual(leftover, [])
        val = self._run("validate", "--links-only")
        self.assertEqual(val.returncode, 0, val.stderr)

    def test_ac5_fault_injection_recovery_flat_and_bundle(self):
        for fail_step in (2, 3, 4, 5, 6, 7):
            with self.subTest(mode="flat", fail_step=fail_step):
                root, meta = fixtures.build_repo()
                try:
                    self.root_tmp = root
                    t_old_root, t_old_meta = self.root, self.meta
                    self.root, self.meta = root, meta
                    self.plans_dir = os.path.join(meta, "plans")
                    self.completed_dir = os.path.join(meta, "plans-completed")
                    self.completed_index = os.path.join(self.completed_dir, "index.md")
                    self._write(self.completed_index, COMPLETED_INDEX)
                    self.todo = os.path.join(self.plans_dir, "TODO.md")
                    with open(os.path.join(meta, "wf.conf"), "a", encoding="utf-8") as h:
                        h.write("todo=plans/TODO.md\n")

                    plan, _ = self._make_flat_plan()
                    fail = self._run("archive", plan, env_extra={"WF_ARCHIVE_FAIL_AFTER_STEP": str(fail_step)})
                    self.assertEqual(fail.returncode, 9)

                    # Resume with original plan path (even after step 3 moved it!)
                    resume = self._run("archive", plan)
                    self.assertEqual(resume.returncode, 0, resume.stderr)
                    self.assertIn("Package filing: VERIFIED", resume.stdout)
                    self.assertEqual(len(fixtures.data_rows(self.completed_index)), 1)
                    self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 1)
                    self.assertEqual(self._run("validate", "--links-only").returncode, 0)
                finally:
                    self.root, self.meta = t_old_root, t_old_meta
                    fixtures.cleanup(root)

        for fail_step in (2, 3, 4, 5, 6, 7):
            with self.subTest(mode="bundle", fail_step=fail_step):
                root, meta = fixtures.build_repo()
                try:
                    t_old_root, t_old_meta = self.root, self.meta
                    self.root, self.meta = root, meta
                    self.plans_dir = os.path.join(meta, "plans")
                    self.completed_dir = os.path.join(meta, "plans-completed")
                    self.completed_index = os.path.join(self.completed_dir, "index.md")
                    self._write(self.completed_index, COMPLETED_INDEX)
                    self.todo = os.path.join(self.plans_dir, "TODO.md")
                    with open(os.path.join(meta, "wf.conf"), "a", encoding="utf-8") as h:
                        h.write("todo=plans/TODO.md\n")

                    plan, sub, notes = self._make_bundle_plan()
                    fail = self._run("archive", plan, env_extra={"WF_ARCHIVE_FAIL_AFTER_STEP": str(fail_step)})
                    self.assertEqual(fail.returncode, 9)

                    resume = self._run("archive", plan)
                    self.assertEqual(resume.returncode, 0, resume.stderr)
                    self.assertIn("Package filing: VERIFIED", resume.stdout)
                    dst_hub = os.path.join(self.completed_dir, "implementation", "demo-hub")
                    self.assertFalse(os.path.exists(os.path.dirname(plan)))
                    self.assertTrue(os.path.isfile(os.path.join(dst_hub, "2026-11-30-hub-plan.md")))
                    self.assertTrue(os.path.isfile(os.path.join(dst_hub, "README.md")))
                    self.assertIn("../../../build/notes.md", self._read(os.path.join(dst_hub, "README.md")))
                    self.assertIn("../plans-completed/implementation/demo-hub/2026-11-30-hub-plan.md", self._read(notes))
                    self.assertEqual(len(fixtures.data_rows(self.completed_index)), 1)
                    self.assertEqual(len(fixtures.data_rows(os.path.join(meta, "changelog", "index.md"))), 1)
                    self.assertEqual(self._run("validate", "--links-only").returncode, 0)
                finally:
                    self.root, self.meta = t_old_root, t_old_meta
                    fixtures.cleanup(root)


if __name__ == "__main__":
    unittest.main()
