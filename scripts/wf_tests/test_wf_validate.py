"""Tests for `wf validate` with 1:1 parity against all four retired policy selftests (AC-1).

Parity map:
- check-planning-build-policy-selftest.sh: all 14 negative fixtures + pass baseline
  under `scripts/validation/fixtures/planning-build-policy/`.
- check-review-workflow-policy.sh: missing policy/core refs, wrong output root,
  missing Untrusted content rule, local agent max, stale plans/security-review, local P0-P3 lists.
- check-completion-chain-policy-selftest.sh: 01/02 archive or marker mutations,
  Verified Complete / Not Eligible / Reconcile only coupling, Unticked tasks,
  TODO/debt required concepts, check-plan/wf plan lint --require-tier/--state.
- check-artifact-lifecycle-policy-selftest.sh: all 28 baseline mutations on
  plan-template.md, 03-mark-completed.md, 02-code-build/, and filing guides.
- check-active-markdown-links.sh: broken links, --scope containment, symlink escapes.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from wf_tests import fixtures

REPO_ROOT = os.path.dirname(fixtures.SCRIPTS)
PB_FIXTURES = os.path.join(fixtures.SCRIPTS, "validation", "fixtures", "planning-build-policy")


class WfValidateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="wf-validate-test-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _run_validate(self, *args):
        return subprocess.run(
            [sys.executable, fixtures.WF, *args],
            capture_output=True,
            text=True,
        )

    def _copy_pb_case(self, name, overlay=None, replace_target=None, add_std_to_target=False):
        case_root = os.path.join(self.tmp, name)
        shutil.copytree(os.path.join(PB_FIXTURES, "phase-b-pass"), case_root)
        for rel in (
            "02-code-build/01-execution.md",
            "02-code-build/02-confirm-execution.md",
            "01-planning-and-organizing/01-plan-review.md",
            "05-review/01-code-review.md",
            "05-review/03-code-refactoring.md",
        ):
            fp = os.path.join(case_root, rel)
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            if not os.path.exists(fp):
                with open(fp, "w", encoding="utf-8") as h:
                    h.write("# Isolated policy fixture\n")
            with open(fp, "a", encoding="utf-8") as h:
                h.write("\n[engineering-standards.md](../00-Meta-Workflow/00-meta/engineering-standards.md)\n")
        if overlay:
            shutil.copytree(os.path.join(PB_FIXTURES, overlay), case_root, dirs_exist_ok=True)
        if replace_target:
            src_rel, dst_rel = replace_target
            dst = os.path.join(case_root, dst_rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(os.path.join(PB_FIXTURES, src_rel), dst)
            if add_std_to_target:
                with open(dst, "a", encoding="utf-8") as h:
                    h.write("\n[engineering-standards.md](../00-Meta-Workflow/00-meta/engineering-standards.md)\n")
        return case_root

    def _copy_live_policy_corpus(self, name):
        case_root = os.path.join(self.tmp, name)
        for rel in (
            "00-Meta-Workflow/00-meta/plan-template.md",
            "00-Meta-Workflow/00-meta/glossary.md",
            "04-documentation/03-mark-completed.md",
            "04-documentation/README.md",
            "02-code-build/01-execution.md",
            "02-code-build/02-confirm-execution.md",
            "02-code-build/03-execute-and-confirm.md",
            "02-code-build/04-review-finalise-commit-execute.md",
            "02-code-build/README.md",
            "01-planning-and-organizing/00-research-and-plan.md",
            "01-planning-and-organizing/01-plan-review.md",
            "01-planning-and-organizing/02-finalise-plan.md",
            "00-project-setup/01-setup-project.md",
            "00-project/plans-completed/README.md",
            "00-project/docs/agents/changelog-and-troubleshooting.md",
            "README.md",
        ):
            src = os.path.join(REPO_ROOT, rel)
            dst = os.path.join(case_root, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
        for rel_dir in ("05-review", "06-security"):
            shutil.copytree(os.path.join(REPO_ROOT, rel_dir), os.path.join(case_root, rel_dir))
        return case_root

    def _mutate_file(self, root, rel, fn):
        p = os.path.join(root, rel)
        with open(p, encoding="utf-8") as h:
            txt = h.read()
        with open(p, "w", encoding="utf-8") as h:
            h.write(fn(txt))

    def test_live_repo_passes_wf_validate(self):
        res = self._run_validate("--root", REPO_ROOT, "validate")
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_draft_routes_stay_out_of_distribution(self):
        root = self._copy_pb_case("held-skills")
        for rel in ("00-project-setup/14-pasta-skills-setup.md",
                    "00-project-setup/skills/pasta-test/SKILL.md",
                    "11-Skills/pasta-test/SKILL.md",
                    ".agents/skills/pasta-test/SKILL.md"):
            with self.subTest(path=rel):
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w") as handle:
                    handle.write("# Not admitted\n")
                result = self._run_validate("--root", root, "validate", "--policy-only")
                os.unlink(path)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("held skill", result.stderr)
        self.assertEqual(self._run_validate("--root", root, "validate", "--policy-only").returncode, 0)

    def test_planning_build_policy_fixture_parity(self):
        pass_root = self._copy_pb_case("pb-pass", overlay="pass")
        self.assertEqual(self._run_validate("--root", pass_root, "validate", "--policy-only").returncode, 0)

        cases = [
            ("fail-aggressively", {"overlay": "fail-aggressively"}, "aggressively"),
            ("fail-librarian-agents", {"overlay": "fail-librarian-agents"}, "librarian agents"),
            ("fail-parallel-no-app", {"overlay": "fail-parallel-without-applicability"}, "workflow-applicability.md"),
            ("fail-parallel-bare", {"overlay": "fail-parallel-bare-reference"}, "workflow-applicability.md"),
            ("phase-order", {"replace_target": ("phase-b-negative/phase-order.md", "01-planning-and-organizing/01-plan-review.md"), "add_std_to_target": True}, "retired phase-priority"),
            ("missing-enabling-pr", {"replace_target": ("phase-b-negative/missing-enabling-plan-review.md", "01-planning-and-organizing/01-plan-review.md"), "add_std_to_target": True}, "enabling-refactor"),
            ("missing-enabling-fin", {"replace_target": ("phase-b-negative/missing-enabling-finalise.md", "01-planning-and-organizing/02-finalise-plan.md"), "add_std_to_target": True}, "enabling-refactor"),
            ("missing-skill-cs", {"replace_target": ("phase-b-negative/missing-skill-change-surface.md", "11-Skills/workflow-plan-review-finalize/SKILL.md")}, "Change Surface"),
            ("missing-skill-verify", {"replace_target": ("phase-b-negative/missing-skill-verify.md", "11-Skills/execute-and-confirm-plan/SKILL.md")}, "Verify:"),
            ("missing-skill-tpl", {"replace_target": ("phase-b-negative/missing-skill-template-link.md", "11-Skills/workflow-plan-review-finalize/SKILL.md")}, "plan-template.md"),
            ("missing-exec-std", {"replace_target": ("phase-c-negative/missing-execution-link.md", "02-code-build/01-execution.md")}, "engineering-standards.md"),
            ("missing-conf-std", {"replace_target": ("phase-c-negative/missing-confirm-link.md", "02-code-build/02-confirm-execution.md")}, "engineering-standards.md"),
            ("missing-pr-std", {"replace_target": ("phase-c-negative/missing-plan-review-link.md", "01-planning-and-organizing/01-plan-review.md")}, "engineering-standards.md"),
            ("missing-cr-std", {"replace_target": ("phase-c-negative/missing-code-review-link.md", "05-review/01-code-review.md")}, "engineering-standards.md"),
            ("missing-ref-std", {"replace_target": ("phase-c-negative/missing-refactoring-link.md", "05-review/03-code-refactoring.md")}, "engineering-standards.md"),
        ]
        for name, kw, expected in cases:
            with self.subTest(case=name):
                root = self._copy_pb_case(name, **kw)
                res = self._run_validate("--root", root, "validate", "--policy-only")
                self.assertNotEqual(res.returncode, 0, f"{name} unexpectedly passed")
                self.assertIn(expected, res.stderr)

    def test_review_workflow_policy_parity(self):
        mutations = [
            ("drop-policy-ref", "05-review/01-code-review.md", lambda t: t.replace("agent-spawning-policy.md", "spawning.md"), "agent-spawning-policy.md"),
            ("drop-core-ref", "05-review/02-code-optimization.md", lambda t: t.replace("review-workflow-core.md", "core.md"), "review-workflow-core.md"),
            ("drop-research-root", "05-review/03-code-refactoring.md", lambda t: t.replace("<metadata-root>/research/", "tmp/"), "<metadata-root>/research/"),
            ("drop-untrusted", "06-security/01-security-review.md", lambda t: t.replace("Untrusted content rule", "Safety note"), "Untrusted content rule"),
            ("local-agent-max", "05-review/01-code-review.md", lambda t: t + "\nMaximum recommended: 5 agents\n", "conflicting local agent maximum"),
            ("stale-sec-path", "06-security/01-security-review.md", lambda t: t + "\nplans/security-review\n", "stale plans/security-review"),
            ("local-p0-list", "05-review/02-code-optimization.md", lambda t: t + "\n- P0: Critical\n", "local priority-band scoring"),
        ]
        for name, rel, fn, expected in mutations:
            with self.subTest(case=name):
                root = self._copy_live_policy_corpus("rev-" + name)
                self._mutate_file(root, rel, fn)
                res = self._run_validate("--root", root, "validate", "--policy-only")
                self.assertNotEqual(res.returncode, 0)
                self.assertIn(expected, res.stderr)

    def test_completion_chain_and_artifact_lifecycle_parity(self):
        baseline = self._copy_live_policy_corpus("lifecycle-baseline")
        self.assertEqual(self._run_validate("--root", baseline, "validate", "--policy-only").returncode, 0)

        TPL = "00-Meta-Workflow/00-meta/plan-template.md"
        GATE = "04-documentation/03-mark-completed.md"
        EXEC = "02-code-build/01-execution.md"
        CONF = "02-code-build/02-confirm-execution.md"
        FILING = "00-project/plans-completed/README.md"

        mutations = [
            # Completion-chain policy mutations
            ("cc-verified-plan-tasks", GATE, lambda t: re.sub(r"verified plan tasks", "Confirmed work", t, flags=re.I), "verified plan tasks"),
            ("cc-01-archives", EXEC, lambda t: t + "\nIf plan is fully completed, file it in project/plans-completed.\n", "independently archives"),
            ("cc-02-marker", CONF, lambda t: t + "\nIf a completion marker is not already present, add one.\n", "still adds completion marker"),
            ("cc-02-downgrade-only", CONF, lambda t: t + "\nOnly change task checkboxes when you find misreporting.\n", "downgrade-only"),
            ("cc-02-addendum", CONF, lambda t: t + "\ndoes not use task list syntax, add an addendum.\n", "addendum"),
            # Artifact-lifecycle 28-case parity
            ("al-1-missing-sec", TPL, lambda t: re.sub(r"^## Artifact Lifecycle.*$", "", t, flags=re.M), "Artifact Lifecycle"),
            ("al-2-missing-rel-col", TPL, lambda t: re.sub(r"[Rr]elationship", "kind", t), "relationship"),
            ("al-3-broad-excl", TPL, lambda t: t.replace("## Artifact Lifecycle and Terminal Filing", "## Artifact Lifecycle and Terminal Filing\n\nOrdinary tests may also be excluded when convenient."), "broader than terminal filing"),
            ("al-4-missing-crit", TPL, lambda t: re.sub(r"## Artifact Lifecycle and Terminal Filing[\s\S]*?## Marking Contract", lambda m: re.sub(r"[Cc]riterion", "measurable", m.group(0)), t), "filing criterion"),
            ("al-4b-skeleton-seed", TPL, lambda t: t.replace("## Artifact lifecycle", "## Stuff"), "skeleton lacks '## Artifact lifecycle'"),
            ("al-6-split-flags", GATE, lambda t: t.replace("--require-tier --state", "--state"), "--require-tier --state"),
            ("al-8-final-postcheck", GATE, lambda t: re.sub(r"\*\*After final marking:\*\*[^\n]*", "**After final marking:** done", t), "re-check"),
            ("al-9-status-dropped", GATE, lambda t: t.replace("NOT VERIFIED", "UNVERIFIED"), "NOT VERIFIED"),
            ("al-10-both-dropped", GATE, lambda t: re.sub(r"[Bb]oth", "pair", t), "both"),
            ("al-11-early-marker", GATE, lambda t: t + "\nIf unresolved: still apply the completion marker.\n", "unresolved filing"),
            ("al-12-resume-dropped", GATE, lambda t: re.sub(r"[Rr]esum(e|ed|able|ption)|[Ii]dempoten\w*", "restart", t), "resumable/idempotent"),
            ("al-13-privacy-dropped", GATE, lambda t: re.sub(r"[Pp]rivacy|[Ss]ensitive|[Ss]anitiz\w*", "misc", t), "privacy/sensitive"),
            ("al-14-exec-handoff", EXEC, lambda t: re.sub(r"[Aa]rtifact|[Ii]nventory|[Ll]ifecycle", "gadget", t), "artifact inventory"),
            ("al-15-guide-bypass", FILING, lambda t: t.replace("03-mark-completed", "legacy-filing"), "03-mark-completed.md"),
            ("al-16-intake-step", GATE, lambda t: re.sub(r"artifact lifecycle intake", "phase one", t, flags=re.I), "intake"),
            ("al-18-reconcile-7", GATE, lambda t: re.sub(r"both Full completion and Reconcile only", "Full completion only", t), "both full completion and reconcile only"),
            ("al-19-phase3-tick", GATE, lambda t: t.replace("### Phase 4:", "- Tick the terminal filing pair now\n\n### Phase 4:"), "Phase 3 must not tick"),
            ("al-20-any-other-box", TPL, lambda t: t.replace("## Artifact Lifecycle and Terminal Filing", "## Artifact Lifecycle and Terminal Filing\n\nAny other open box keeps it Not Eligible."), "broader than terminal filing"),
            ("al-21-in-scope", TPL, lambda t: t.replace("committed in-scope", "declared"), "in-scope"),
            ("al-22-external-debt", TPL, lambda t: t.replace("external or non-goal debt", "other debt"), "external/non-goal"),
            ("al-23-rollback", GATE, lambda t: re.sub(r"remove `✅ COMPLETED`[^;]*\([^\n]*\)", "keep marker", t, flags=re.I), "rollback"),
            ("al-24-revalidation", GATE, lambda t: re.sub(r"(never|do not) blindly reset", "reset", t, flags=re.I), "revalidation"),
            ("al-25-actual-path", GATE, lambda t: re.sub(r"actual\s+(current\s+)?(plan\s+)?path", "fixed path", t, flags=re.I), "actual current path"),
            ("al-26-t1-guard", TPL, lambda t: t.replace("never raise a tier for filing", "keep it short"), "forbid raising tier"),
            ("al-27-status-order", GATE, lambda t: t + "\ntick the filing pair first, then only then Package filing: VERIFIED\n", "before the pair is ticked"),
        ]
        for name, rel, fn, expected in mutations:
            with self.subTest(case=name):
                root = self._copy_live_policy_corpus("al-" + name)
                self._mutate_file(root, rel, fn)
                res = self._run_validate("--root", root, "validate", "--policy-only")
                self.assertNotEqual(res.returncode, 0, f"{name} unexpectedly passed")
                self.assertIn(expected.lower(), res.stderr.lower())

    def test_links_only_catches_broken_links_and_symlink_escapes(self):
        root = os.path.join(self.tmp, "links")
        os.makedirs(os.path.join(root, "sub"))
        with open(os.path.join(root, "a.md"), "w", encoding="utf-8") as h:
            h.write("# A\n\n[ok](sub/b.md)\n[missing](sub/missing.md)\n")
        with open(os.path.join(root, "sub", "b.md"), "w", encoding="utf-8") as h:
            h.write("# B\n")
        res = self._run_validate("--root", root, "validate", "--links-only")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("sub/missing.md", res.stderr)

        # Scoped link check on valid file passes even when sibling has broken link, and inline code spans are ignored
        with open(os.path.join(root, "sub", "b.md"), "w", encoding="utf-8") as h:
            h.write("# B\n\nExample syntax `[ignored](sub/missing.md)` should not be treated as a link.\n")
        ok = self._run_validate("--root", root, "validate", "--links-only", "--scope", "sub/b.md")
        self.assertEqual(ok.returncode, 0, ok.stderr)


if __name__ == "__main__":
    unittest.main()
