"""Tests for `wf plan {init,lint,set-status,tasks,split}` (Design 3 & Design 7)."""
import json
import os
import subprocess
import sys
import unittest

from wf_tests import fixtures


class WfPlanTests(unittest.TestCase):
    def setUp(self):
        self.root, self.meta = fixtures.build_repo()
        self.plans_dir = os.path.join(self.meta, "plans")
        os.makedirs(self.plans_dir, exist_ok=True)
        self.todo = os.path.join(self.plans_dir, "TODO.md")
        with open(self.todo, "w", encoding="utf-8") as handle:
            handle.write("# Current Tasks\n\n## Active\n\n")
        with open(os.path.join(self.meta, "wf.conf"), "a", encoding="utf-8") as handle:
            handle.write("todo=plans/TODO.md\n")

    def tearDown(self):
        fixtures.cleanup(self.root)

    def _read(self, path):
        with open(path, encoding="utf-8") as handle:
            return handle.read()

    def _write(self, path, text):
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def _run(self, *args):
        return subprocess.run(
            [sys.executable, fixtures.WF, *args],
            capture_output=True,
            text=True,
        )

    def test_plan_init_all_tiers_emit_artifact_lifecycle_and_pass_draft_state(self):
        for tier in ("T1", "T2", "T3"):
            plan_path = os.path.join(self.plans_dir, f"2026-11-30-{tier.lower()}-sample.md")
            r = self._run("plan", "init", "--tier", tier, plan_path)
            self.assertEqual(r.returncode, 0, r.stderr)
            text = self._read(plan_path)
            self.assertIn(f"**Tier:** {tier}", text)
            self.assertIn("**Status:** DRAFT", text)
            self.assertIn("## Artifact lifecycle", text)
            self.assertIn("File the completed plan package through the terminal gate.", text)
            if tier in ("T2", "T3"):
                self.assertIn("**Chosen:** Option A.", text)
                self.assertNotIn("minimal", text.lower())
            # DRAFT passes --require-tier --state with unreasoned boxes (AC-3).
            lint = self._run("plan", "lint", "--require-tier", "--state", plan_path)
            self.assertEqual(lint.returncode, 0, lint.stderr)

    def test_set_status_approved_blocks_without_open_reasons_then_passes(self):
        plan_path = os.path.join(self.plans_dir, "2026-11-30-gate-test.md")
        self.assertEqual(self._run("plan", "init", "--tier", "T2", plan_path).returncode, 0)

        # Must fail APPROVED while task 1 or criterion 1 lacks Open:
        fail = self._run("plan", "set-status", plan_path, "APPROVED")
        self.assertNotEqual(fail.returncode, 0)
        self.assertIn("unticked task has no Open: reason", fail.stderr)
        self.assertIn("unticked criterion has no Open: reason", fail.stderr)
        self.assertIn("**Status:** DRAFT", self._read(plan_path))

        # Add Open: pending to task 1 and criterion 1
        txt = self._read(plan_path)
        txt = txt.replace(
            "- [ ] 1. <Describe the implementation step>",
            "- [ ] 1. <Describe the implementation step> — Open: pending",
        )
        txt = txt.replace(
            "- [ ] <Primary deliverable passes focused verification>",
            "- [ ] <Primary deliverable passes focused verification> — Open: pending",
        )
        txt = txt.replace(
            "- [ ] Plan status is `✅ COMPLETED`",
            "- [ ] Plan status is `✅ COMPLETED` — Open: pending — gate-owned.",
        )
        self._write(plan_path, txt)

        ok = self._run("plan", "set-status", plan_path, "APPROVED")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("**Status:** APPROVED", self._read(plan_path))

        # IN PROGRESS normalizes to IN_PROGRESS
        inp = self._run("plan", "set-status", plan_path, "IN PROGRESS")
        self.assertEqual(inp.returncode, 0, inp.stderr)
        self.assertIn("**Status:** IN_PROGRESS", self._read(plan_path))
        self.assertEqual(self._run("plan", "lint", "--require-tier", "--state", plan_path).returncode, 0)

        # COMPLETED writes ✅ COMPLETED
        comp = self._run("plan", "set-status", plan_path, "COMPLETED")
        self.assertEqual(comp.returncode, 0, comp.stderr)
        self.assertIn("**Status:** ✅ COMPLETED", self._read(plan_path))

    def test_lint_rules_no_minimal_chosen_required_outside_boxes_warning(self):
        plan_path = os.path.join(self.plans_dir, "2026-11-30-rules.md")
        content = """# Implementation Plan: Rules test
**Status:** IN PROGRESS
**Tier:** T2

## Goal
Test rules.

## Change Surface
- `a.py`

## Decision
- **Option A:** Direct module.
- **Option B:** Separate daemon.

**Chosen:** Option A.

## Design & Interfaces
- Clean API.

## Failure Modes & Recovery
- Rollback commit.

## Test Strategy
- Unit tests.

## Rollout & Rollback
- Single merge.

## Notes
- [ ] Stray box outside tasks and criteria.

## Tasks
1. [ ] First task — Open: pending
   - Files: `a.py`
   - Verify: pytest

## Success criteria
1. [ ] Lowercase criteria heading tracked — Open: pending
"""
        self._write(plan_path, content)

        res = self._run("plan", "lint", "--require-tier", "--state", plan_path)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("1 checkbox(es) outside ## Tasks and ## Success Criteria", res.stderr)

        # Removing Chosen on IN PROGRESS / APPROVED fails
        no_chosen = content.replace("**Chosen:** Option A.\n", "")
        self._write(plan_path, no_chosen)
        bad = self._run("plan", "lint", "--require-tier", "--state", plan_path)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("Chosen", bad.stderr)

    def test_tasks_json_matches_state_and_exports_structure(self):
        plan_path = os.path.join(self.plans_dir, "2026-11-30-tasks.md")
        self.assertEqual(self._run("plan", "init", "--tier", "T1", plan_path).returncode, 0)
        out = self._run("plan", "tasks", "--format", "json", plan_path)
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(data["tier"], "T1")
        self.assertEqual(data["status"]["normalized"], "DRAFT")
        self.assertTrue(data["state_ok"])
        self.assertEqual(len(data["tasks"]), 2)
        self.assertEqual(len(data["criteria"]), 2)

    def test_split_updates_parent_child_lifecycle_and_todo(self):
        parent = os.path.join(self.plans_dir, "2026-11-30-parent.md")
        child = os.path.join(self.plans_dir, "2026-11-30-child.md")
        content = """# Implementation Plan: Parent plan
**Status:** APPROVED
**Tier:** T1

## Goal
Split test.

## Change Surface
- `a.py`, `b.py`

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `project/plans/2026-11-30-parent.md` | repo | active plan | File at gate | lint |

## Tasks
- [ ] T1-A Keep in parent — Open: pending
  - Files: `a.py`
  - Verify: unit test A
- [ ] T1-B Move to child — Open: pending
  - Files: `b.py`
  - Verify: unit test B

## Success Criteria
- [ ] Parent complete — Open: pending
"""
        self._write(parent, content)
        self._write(self.todo, "# Current Tasks\n\n## Active\n\n- [ ] [Parent plan](2026-11-30-parent.md) — Open: pending\n")

        res = self._run("plan", "split", parent, "--tasks", "T1-B", "--to", child)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertTrue(os.path.isfile(child))

        parent_after = self._read(parent)
        child_after = self._read(child)
        todo_after = self._read(self.todo)

        self.assertIn("Open: deferred — split to [2026-11-30-child.md](2026-11-30-child.md)", parent_after)
        self.assertIn("2026-11-30-child.md", parent_after)
        self.assertIn("T1-B Move to child", child_after)
        self.assertIn("2026-11-30-parent.md", child_after)
        self.assertIn("(2026-11-30-child.md)", todo_after)
        self.assertEqual(self._run("plan", "lint", "--require-tier", "--state", parent).returncode, 0)
        self.assertEqual(self._run("plan", "lint", "--require-tier", "--state", child).returncode, 0)


if __name__ == "__main__":
    unittest.main()
