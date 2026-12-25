"""Plan parser regressions and the actual hook in disposable Git repositories."""
import contextlib
import io
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from wf_tests import fixtures
from wflib import plancmd


SCRIPTS = Path(fixtures.SCRIPTS)
PLAN = """# Implementation plan
**Tier:** T1
## Goal
Test
## Change Surface
Files
## Tasks
1. [✅] Test
   - Files: example
   - Verify: run
"""


class PlanParserTests(unittest.TestCase):
    def test_unknown_boxes_and_fences(self):
        for tick in ("done", "v", "*", "", "  "):
            for fence in ("````", "~~~~"):
                with self.subTest(tick=tick, fence=fence):
                    example = f"{fence}md\n{fence[:3]}\n{fence}text\n**Tier:** T4\n- [x] Example\n{fence}\n"
                    text = PLAN.replace("[✅] Test", "[ ] Test — Open: pending") + example + f"   - [{tick}] Child\n"
                    errors = plancmd.analyze_plan_text(text, state=True)["errors"]
                    self.assertTrue(any("non-canonical tick" in e for e in errors), errors)
                    with tempfile.TemporaryDirectory() as root:
                        path = Path(root, "plan.md")
                        path.write_text(text)
                        with contextlib.redirect_stderr(io.StringIO()):
                            self.assertEqual(plancmd.fix_plan_ticks(str(path)), 1)
                        self.assertIn(example, path.read_text())
                        self.assertFalse(plancmd.analyze_plan_text(path.read_text(), state=True)["errors"])

    def test_prose_fields_and_h1_boundary(self):
        for text in (PLAN.replace("Files:", "Discuss Files:"),
                     PLAN.replace("Verify:", "Discuss Verify:"),
                     PLAN.replace("## Tasks\n", "## Tasks\n# Other\n"),
                     PLAN.replace("✅", " ") + "Discuss Open: pending\n",
                     PLAN.replace("[✅] Test", "[ ] ReOpen: pending Open: invalid")):
            self.assertTrue(plancmd.analyze_plan_text(text, state=True)["errors"], text)


class PlanHookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = {k: v for k, v in os.environ.items()
                    if k not in ("GIT_INDEX_FILE", "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR")}
        self.git("init", "-q")
        validation = self.root / "scripts/validation"
        validation.mkdir(parents=True)
        shutil.copy(SCRIPTS / "validation/check-plan.sh", validation)
        shutil.copytree(SCRIPTS / "wflib", self.root / "scripts/wflib")
        for gate in ("check-version", "check-meta-logs", "check-learnings"):
            (validation / f"{gate}.sh").write_text(f'echo "{gate} $*" >> gates\n')
        (self.root / "scripts/wf").write_text(
            'import sys\nassert sys.argv[-2:] == ["validate", "--policy-only"]\n'
            'with open("gates","a") as f: print("policy", file=f)\n')

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, env=self.env, check=True)

    def stage(self, path, text):
        file = self.root / path
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(text)
        self.git("--literal-pathspecs", "add", "--", path)
        return file

    def hook(self, failure=None):
        run = subprocess.run(["bash", SCRIPTS / "hooks/pre-commit"], cwd=self.root,
                             env=self.env, capture_output=True, text=True)
        self.assertEqual(run.returncode == 0, failure is None, run.stderr)
        if failure:
            self.assertIn(failure, run.stderr)

    def test_active_and_archive(self):
        path = "00-project/plans/-odd\n[abc]=.md"
        legacy = PLAN.replace("**Tier:** T1\n", "")
        self.stage(path, legacy)
        self.hook("no **Tier:**")
        self.stage(path, PLAN.replace("T1", "T4"))
        self.hook("Tier")
        self.stage(path, PLAN)
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "--no-verify", "-qm", "fixture")
        self.stage(path, legacy)
        self.hook("no **Tier:**")
        self.stage(path, PLAN)
        for name in ("README.md", "TODO.md"):
            self.stage("00-project/plans/" + name, legacy)
        self.stage("00-project/plans/report.md", "Notes\n````\n" + PLAN + "````\n")
        self.stage("00-project/plans-completed/legacy.md", legacy)
        self.hook("no **Tier:**")
        self.stage("00-project/plans-completed/legacy.md", PLAN)
        self.stage("00-project/learnings/index.md", "index")
        self.hook()
        gates = (self.root / "gates").read_text()
        for gate in ("policy", "check-version", "check-meta-logs --staged", "check-learnings"):
            self.assertIn(gate, gates)
        self.stage("00-project/plans-completed/closed.md", PLAN.replace("✅", " "))
        self.hook("unticked task")

    def test_archived_tier_removal(self):
        path = "00-project/plans-completed/implementation/closed.md"
        completed = PLAN.replace("## Goal", "**Status:** COMPLETED\n## Goal")
        self.stage(path, "# Plan\n\n## Tasks\n- [ ] open\n")
        self.hook("no **Tier:**")
        self.stage(path, completed)
        self.stage("00-project/plans-completed/index.md", "# Plans completed – index\n")
        self.stage("00-project/plans-completed/report.md", "# Report\n```\n" + PLAN + "```\n")
        self.stage("00-project/plans-completed/notes.md", "# Notes\nSee the implementation plan.\n")
        self.hook()
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "--no-verify", "-qm", "completed fixture")
        self.stage(path, completed.replace("**Tier:** T1\n", ""))
        self.hook("no **Tier:**")

    def test_partial_staging(self):
        for path in ("scripts/validation/policy.sh", "00-project/learnings/index.md",
                     "00-project/plans/[literal].md"):
            file = self.stage(path, "bad")
            file.write_text(PLAN)
            self.hook("unstaged edits")
            self.stage(path, PLAN)
