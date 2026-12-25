"""Repository and policy validation (`wf validate`, Design 2/4/AC-1)."""
import os
import re
import subprocess
import sys
import urllib.parse

from . import common, plancmd

_LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_SKIP_PARTS_DEFAULT = {".git", "node_modules", "backups", "old-reviews", "fixtures"}
_SKIP_PARTS_SCOPED = {".git", "node_modules"}
_SKIP_PATH_PATTERNS = (
    re.compile(r"(^|/)00-Meta-Workflow/00-plans-completed(/|$)"),
    re.compile(r"(^|/)00-project/plans/Drag-Free-v2(/|$)"),
    re.compile(r"(^|/)00-project/plans-completed(/|$)"),
)


def _strip_fences(markdown_text):
    in_fence = False
    fence_char = ""
    out = []
    for line in markdown_text.splitlines():
        m = re.match(r"^\s*(```|~~~)", line)
        if m:
            ch = m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
            out.append("")
        elif in_fence:
            out.append("")
        else:
            out.append(re.sub(r"(`+)[^\n]*?\1", lambda m: " " * len(m.group(0)), line))
    return "\n".join(out)


def check_markdown_links(root_arg, scopes=None):
    """Check active Markdown relative links under `root_arg` (or scoped paths). Returns list of problem strings."""
    root_lex = os.path.abspath(root_arg)
    if not os.path.isdir(root_lex):
        raise common.WfError(f"root is missing or not a directory: {root_arg}", 2)
    root_real = os.path.realpath(root_lex)

    def inside(p):
        return (
            p == root_lex
            or p == root_real
            or p.startswith(root_lex + os.sep)
            or p.startswith(root_real + os.sep)
        )

    scan_files = []
    seen_real = set()
    seen_dirs = set()

    def add_file(path):
        real = os.path.realpath(path)
        if real not in seen_real:
            seen_real.add(real)
            scan_files.append(real)

    def walk_default(dir_path):
        for entry in sorted(os.listdir(dir_path)):
            if entry in _SKIP_PARTS_DEFAULT:
                continue
            full = os.path.join(dir_path, entry)
            rel = os.path.relpath(full, root_lex).replace(os.sep, "/")
            if any(pat.search(rel) for pat in _SKIP_PATH_PATTERNS):
                continue
            if os.path.isdir(full) and not os.path.islink(full):
                walk_default(full)
            elif os.path.isfile(full) and entry.endswith(".md"):
                add_file(full)

    def walk_scoped(dir_path):
        real_dir = os.path.realpath(dir_path)
        if real_dir in seen_dirs:
            return
        seen_dirs.add(real_dir)
        for entry in sorted(os.listdir(dir_path)):
            if entry in _SKIP_PARTS_SCOPED:
                continue
            full = os.path.join(dir_path, entry)
            if os.path.islink(full):
                real = os.path.realpath(full)
                if not inside(real):
                    problems.append(f"{os.path.relpath(full, root_lex)} -> {entry} (symlink escapes selected root)")
                    continue
                if os.path.isdir(real):
                    walk_scoped(real)
                elif real.endswith(".md"):
                    add_file(real)
            elif os.path.isdir(full):
                walk_scoped(full)
            elif os.path.isfile(full) and entry.endswith(".md"):
                add_file(full)

    problems = []
    if scopes:
        for s in scopes:
            abs_s = os.path.abspath(s) if os.path.isabs(s) else os.path.abspath(os.path.join(root_lex, s))
            if not inside(abs_s) or not os.path.exists(abs_s):
                raise common.WfError(f"scope is missing or escapes selected root: {s}", 2)
            real_s = os.path.realpath(abs_s)
            if not inside(real_s):
                raise common.WfError(f"scope symlink escapes selected root: {s}", 2)
            if os.path.isdir(real_s):
                walk_scoped(real_s)
            else:
                add_file(real_s)
    else:
        walk_default(root_lex)

    for fpath in scan_files:
        rel_file = os.path.relpath(fpath, root_real)
        if rel_file.startswith(".."):
            rel_file = os.path.relpath(fpath, root_lex)
        raw_text = common.read_text(fpath)
        text = _strip_fences(raw_text)
        for match in _LINK_PATTERN.finditer(text):
            raw = match.group(1).strip()
            if not raw or raw.startswith("#"):
                continue
            if re.match(r"^[a-z][a-z0-9+.-]*:", raw, re.I) or raw.startswith("mailto:"):
                continue
            target_no_anchor = raw.split("#", 1)[0]
            if target_no_anchor.startswith("/") and not target_no_anchor.startswith("//"):
                continue
            if not target_no_anchor:
                continue
            line_no = text[:match.start()].count("\n") + 1
            try:
                decoded = urllib.parse.unquote(target_no_anchor)
            except Exception:
                problems.append(f"{rel_file}:{line_no} -> {raw} (malformed percent-encoding)")
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(fpath), decoded))
            if not inside(target):
                problems.append(f"{rel_file}:{line_no} -> {raw} (escapes repository root)")
                continue
            if os.path.exists(target):
                target_real = os.path.realpath(target)
                if not inside(target_real):
                    problems.append(f"{rel_file}:{line_no} -> {raw} (escapes repository root via symlink)")
            else:
                problems.append(f"{rel_file}:{line_no} -> {raw}")
    return problems


def _extract_h2_section(text, heading_regex):
    in_fence = False
    fence_char = ""
    capturing = False
    out = []
    pat = re.compile(heading_regex, re.IGNORECASE)
    for line in text.splitlines():
        fm = re.match(r"^\s*(```|~~~)", line)
        if fm:
            ch = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
            continue
        if in_fence:
            continue
        if re.match(r"^#{2,3}\s+", line) and not capturing and pat.match(line):
            capturing = True
            continue
        if capturing and re.match(r"^##\s+", line):
            break
        if capturing:
            out.append(line)
    return "\n".join(out)


def _extract_h3_section(text, heading_regex):
    capturing = False
    out = []
    pat = re.compile(heading_regex, re.IGNORECASE)
    for line in text.splitlines():
        if not capturing and pat.match(line):
            capturing = True
            continue
        if capturing and re.match(r"^###\s+", line):
            break
        if capturing:
            out.append(line)
    return "\n".join(out)


def _extract_fenced_blocks(text):
    in_fence = False
    fence_char = ""
    out = []
    for line in text.splitlines():
        fm = re.match(r"^\s*(```|~~~)", line)
        if fm:
            ch = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
            continue
        if in_fence:
            out.append(line)
    return "\n".join(out)


def check_workflow_policies(root_dir):
    """Structural workflow-contract checks replacing the four check-*-policy.sh scripts.

    Checks structural links, headings, required commands/status tokens, and prohibited
    anti-patterns without locking exact multi-word English prose sentences.
    Returns list of error strings.
    """
    errors = []
    root = os.path.abspath(root_dir)
    if not os.path.isdir(root):
        return [f"not a directory: {root_dir}"]

    def r(rel):
        p = os.path.join(root, rel)
        return common.read_text(p) if os.path.isfile(p) else None

    def req_file(rel):
        p = os.path.join(root, rel)
        if not os.path.isfile(p):
            errors.append(f"{rel} is missing")
            return None
        return common.read_text(p)

    # 1. Planning & Build invariants (former check-planning-build-policy.sh)
    for d in ("01-planning-and-organizing", "02-code-build"):
        dpath = os.path.join(root, d)
        if not os.path.isdir(dpath):
            continue
        for dp, _, fns in os.walk(dpath):
            for fn in sorted(fns):
                if not fn.endswith(".md"):
                    continue
                fp = os.path.join(dp, fn)
                rel = os.path.relpath(fp, root)
                txt = common.read_text(fp)
                low = txt.lower()
                for forbidden in ("aggressively", "librarian agents"):
                    if forbidden in low:
                        errors.append(f"{rel}: planning/build workflows must not contain '{forbidden}'")
                if re.search(r"parallel agents?", txt, re.I):
                    if not re.search(r"\]\([^)]*workflow-applicability\.md[^)]*\)", txt, re.I):
                        errors.append(f"{rel}: parallel-agent instruction lacks workflow-applicability.md link")
                if re.search(r"Phase 1 = P0|phase numbering must follow priority", txt, re.I):
                    errors.append(f"{rel}: active planning/build material contains retired phase-priority wording")

    for rel in ("README.md", "00-Meta-Workflow/00-meta/severity-priority-rubric.md"):
        txt = r(rel)
        if txt and re.search(r"Phase 1 = P0|phase numbering must follow priority", txt, re.I):
            errors.append(f"{rel}: contains retired phase-priority wording")

    for rel in (
        "01-planning-and-organizing/01-plan-review.md",
        "01-planning-and-organizing/02-finalise-plan.md",
    ):
        txt = r(rel)
        if txt is not None and not re.search(r"enabling refactor", txt, re.I):
            errors.append(f"{rel}: missing required enabling-refactor rule")

    for rel in (
        "02-code-build/01-execution.md",
        "02-code-build/02-confirm-execution.md",
        "01-planning-and-organizing/01-plan-review.md",
        "05-review/01-code-review.md",
        "05-review/03-code-refactoring.md",
    ):
        txt = r(rel)
        if txt is not None and not re.search(r"\]\([^)]*engineering-standards\.md[^)]*\)", txt, re.I):
            errors.append(f"{rel}: does not reference engineering-standards.md")

    # The donor review covered different bytes. Admission requires a separate
    # change to this policy, not just copying a discoverable bundle or symlink.
    if os.path.lexists(os.path.join(root, "00-project-setup/14-pasta-skills-setup.md")):
        errors.append("held skill setup guide: separate admission review required")
    for folder in ("00-project-setup/skills", "11-Skills", ".agents/skills",
                   ".claude/skills", ".codex/skills", ".cursor/skills", ".opencode/skills"):
        base = os.path.join(root, folder)
        if not os.path.isdir(base):
            continue
        for name in os.listdir(base):
            if name.lower().startswith("pasta-") and os.path.lexists(os.path.join(base, name, "SKILL.md")):
                errors.append(f"held skill route: {folder}/{name} requires separate admission review")

    # Skills remain checked when present (until moved in S3.4 or stubbed).
    for rel in (
        "11-Skills/workflow-plan-review-finalize/SKILL.md",
        "11-Skills/execute-and-confirm-plan/SKILL.md",
    ):
        txt = r(rel)
        if txt is not None and "redirect stub" not in txt.lower() and "moved to" not in txt.lower():
            if "Change Surface" not in txt:
                errors.append(f"{rel}: missing Change Surface")
            if "Verify:" not in txt:
                errors.append(f"{rel}: missing Verify:")
            if not re.search(r"\]\([^)]*plan-template\.md[^)]*\)", txt, re.I):
                errors.append(f"{rel}: does not link plan-template.md")

    # 2. Review workflow invariants (former check-review-workflow-policy.sh)
    if r("05-review/00-dependencies.md") is not None:
        review_files = (
            "05-review/00-dependencies.md",
            "05-review/01-code-review.md",
            "05-review/02-code-optimization.md",
            "05-review/03-code-refactoring.md",
            "05-review/05-comprehensive-audit.md",
            "06-security/01-security-review.md",
        )
        for rel in review_files:
            txt = r(rel)
            if txt is None:
                continue
            if "agent-spawning-policy.md" not in txt:
                errors.append(f"{rel}: does not reference agent-spawning-policy.md")
            if "review-workflow-core.md" not in txt:
                errors.append(f"{rel}: does not reference review-workflow-core.md")
            if "<metadata-root>/research/" not in txt:
                errors.append(f"{rel}: does not route generated reports to <metadata-root>/research/")
            if "Untrusted content rule" not in txt:
                errors.append(f"{rel}: does not include Untrusted content rule")
            if re.search(r"Maximum recommended:|Maximum: [0-9]+ agents|3-5 additional agents", txt):
                errors.append(f"{rel}: conflicting local agent maximum")
            if re.search(r"^\s*-\s*P[0-3]:", txt, re.M) and rel in (
                "05-review/02-code-optimization.md",
                "05-review/03-code-refactoring.md",
                "06-security/01-security-review.md",
            ):
                errors.append(f"{rel}: local priority-band scoring list found")

        for d in ("05-review", "06-security"):
            dpath = os.path.join(root, d)
            if not os.path.isdir(dpath):
                continue
            for dp, _, fns in os.walk(dpath):
                for fn in sorted(fns):
                    if fn.endswith(".md"):
                        txt = common.read_text(os.path.join(dp, fn))
                        if "plans/security-review" in txt:
                            errors.append(f"{os.path.relpath(os.path.join(dp, fn), root)}: stale plans/security-review routing")

    # 3. Completion-chain & Artifact-lifecycle structural invariants
    # Only enforce full workflow-repo structural contract if core workflow files exist in `root`.
    tpl = r("00-Meta-Workflow/00-meta/plan-template.md")
    gate = r("04-documentation/03-mark-completed.md")
    exec_md = r("02-code-build/01-execution.md")
    confirm_md = r("02-code-build/02-confirm-execution.md")
    combo_md = r("02-code-build/03-execute-and-confirm.md")

    if tpl is not None and gate is not None:
        if "## Marking Contract" not in tpl:
            errors.append("00-Meta-Workflow/00-meta/plan-template.md: lacks ## Marking Contract")
        lifecycle_sec = _extract_h2_section(tpl, r"^#{2,3}\s+Artifact [Ll]ifecycle")
        if not lifecycle_sec:
            errors.append("00-Meta-Workflow/00-meta/plan-template.md: lacks canonical Artifact Lifecycle section")
        else:
            for col_re, name in (
                (r"relationship", "relationship"),
                (r"disposition", "disposition"),
                (r"owner|repositor", "owner/repository"),
                (r"verif", "verification"),
            ):
                if not re.search(col_re, lifecycle_sec, re.I):
                    errors.append(f"plan-template.md: Artifact lifecycle inventory lacks '{name}' column")
            marking_sec = _extract_h2_section(tpl, r"^##\s+Marking Contract")
            elig = lifecycle_sec + "\n" + marking_sec
            if not re.search(r"eligib|exclud|prerequis", elig, re.I):
                errors.append("plan-template.md: lacks terminal filing eligibility exception")
            if not re.search(r"filing task|terminal( filing)? task|gate-owned", elig, re.I):
                errors.append("plan-template.md: eligibility exception must name the gate-owned filing task")
            if not re.search(r"criterion", lifecycle_sec, re.I):
                errors.append("plan-template.md: eligibility exception must pair with filing criterion")
            if re.search(r"may also be excluded|all (open )?(tasks|boxes|criteria)|any task|obligations may|any (other )?open box", elig, re.I):
                errors.append("plan-template.md: eligibility exception is broader than terminal filing")
            if not re.search(r"committed\s+in-scope|in-scope\s+committed", lifecycle_sec, re.I):
                errors.append("plan-template.md: eligibility 'committed' must be qualified as in-scope")
            if not re.search(r"external.*non-goal|non-goal.*debt|external/non-goal", lifecycle_sec, re.I):
                errors.append("plan-template.md: external/non-goal debt carve-out missing")
            if not re.search(r"T1", lifecycle_sec) or not re.search(r"(never raise|no tier upgrade|must not raise).*tier|tier.*(never raise|no tier upgrade)", lifecycle_sec, re.I):
                errors.append("plan-template.md: T1 proportionality must forbid raising tier")

        skeleton = _extract_fenced_blocks(tpl)
        if not re.search(r"^\s*#+\s*Artifact [Ll]ifecycle", skeleton, re.M | re.I):
            errors.append("plan-template.md: skeleton lacks '## Artifact lifecycle' placeholder")
        if not re.search(r"terminal gate|gate-owned", skeleton, re.I):
            errors.append("plan-template.md: skeleton lacks gate-owned terminal filing task")
        if not re.search(r"filing criterion", skeleton, re.I):
            errors.append("plan-template.md: skeleton lacks paired filing criterion")

        # Gate invariants (structural: accepts wf archive / wf plan lint OR check-plan.sh)
        for token in ("Full completion", "Reconcile only", "Implementation verification:", "Package filing:",
                      "VERIFIED", "NOT VERIFIED", "PENDING", "BLOCKED", "PARTIAL",
                      "host repository", "policy unresolved", "Named target first",
                      "Unticked tasks"):
            if token not in gate:
                errors.append(f"04-documentation/03-mark-completed.md: missing '{token}'")
        for concept in ("verified plan tasks", "open deferred & debt", "acceptance criteria", "reassess", "retir", "both full completion and reconcile only"):
            if concept not in gate.lower():
                errors.append(f"04-documentation/03-mark-completed.md: lacks required concept '{concept}'")
        if not re.search(r"--require-tier --state", gate):
            errors.append("04-documentation/03-mark-completed.md: must require '--require-tier --state' lint")
        if not re.search(r"actual\s+(current\s+)?(plan\s+)?path", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: post-check must target the actual current path")
        if not re.search(r"after\s+final\s+marking[^\n]*(re-?run|check-plan|wf\s+plan\s+lint|wf\s+archive)", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: post-edit combined re-check missing")
        if re.search(r"still apply[^.]*completion marker", gate):
            errors.append("04-documentation/03-mark-completed.md: unresolved filing must not apply completion marker")
        if re.search(r"tick[^\n]*filing pair[^\n]*first[^\n]*(then|only then)[^\n]*Package filing:\s*VERIFIED", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: Package filing: VERIFIED must be recorded before the pair is ticked")
        if re.search(r"Phase 3[\s\S]*?Tick the terminal filing pair now", gate):
            errors.append("04-documentation/03-mark-completed.md: Phase 3 must not tick the filing pair")
        if not re.search(r"artifact lifecycle intake", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: lacks artifact lifecycle intake step")
        if not re.search(r"(before any|up front|first)[^\n]*(coverage|eligibility|lint)", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: intake must run before coverage/eligibility/lint")
        if not re.search(r"(final-check|final[- ]path|verification)[^\n]*fail[^\n]*(remove|rollback|never leave)", gate, re.I | re.S):
            errors.append("04-documentation/03-mark-completed.md: missing final-check failure rollback guard")
        if not re.search(r"never blindly reset|do not blindly reset", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: missing already-filed revalidation guard")
        if not re.search(r"both\b[^\n]*verified", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: COMPLETED rule must require both implementation and filing verified")
        if not re.search(r"privacy|sensitive|sanitiz", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: missing privacy/sensitive evidence review")
        if not re.search(r"resum|idempoten", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: missing resumable/idempotent guarantee")
        if not re.search(r"duplicat", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: missing no-duplicate-row guard")
        if not re.search(r"overwrit", gate, re.I):
            errors.append("04-documentation/03-mark-completed.md: missing no-overwrite guard")
        if re.search(r"Scan `project/build/` and `project/changelog/plans/`", gate):
            errors.append("04-documentation/03-mark-completed.md: scans archived plans for active claims")

        if exec_md is not None and confirm_md is not None:
            for rel, txt in (("02-code-build/01-execution.md", exec_md), ("02-code-build/02-confirm-execution.md", confirm_md)):
                if re.search(r"If plan is fully completed, file it in|File the completed plan in `project/plans-completed|Archive the plan into `project/changelog/plans/", txt):
                    errors.append(f"{rel}: independently archives plans (only terminal gate may archive)")
                if "03-mark-completed" not in txt:
                    errors.append(f"{rel}: does not hand off to 03-mark-completed.md")
                if not re.search(r"artifact|inventory|lifecycle", txt, re.I):
                    errors.append(f"{rel}: does not reference artifact inventory/lifecycle")
                if not re.search(r"(check-plan\.sh|wf plan lint)[^\n]*--state", txt):
                    errors.append(f"{rel}: does not run state lint check")
            if "If a completion marker is not already present, add one" in confirm_md:
                errors.append("02-code-build/02-confirm-execution.md: still adds completion marker")
            if "Only change task checkboxes when you find misreporting" in confirm_md:
                errors.append("02-code-build/02-confirm-execution.md: still downgrade-only")
            if "does not use task list syntax, add an addendum" in confirm_md:
                errors.append("02-code-build/02-confirm-execution.md: still replaces missing checkboxes with an addendum")
            if not re.search(r"filing.*never ticked|never ticked.*filing|filing pair.*(not|never) (ticked|tick)", confirm_md, re.I):
                errors.append("02-code-build/02-confirm-execution.md: must keep filing pair unticked")

        if combo_md is not None:
            for token in ("Verified Complete", "Not Eligible", "Reconcile only"):
                if token not in combo_md:
                    errors.append(f"02-code-build/03-execute-and-confirm.md: missing '{token}'")
            if "03-mark-completed" not in combo_md:
                errors.append("02-code-build/03-execute-and-confirm.md: does not route through 03-mark-completed.md")

        cb_dir = os.path.join(root, "02-code-build")
        if os.path.isdir(cb_dir):
            for fn in sorted(os.listdir(cb_dir)):
                if fn.endswith(".md"):
                    txt = common.read_text(os.path.join(cb_dir, fn))
                    if "Not Eligible" in txt and "Reconcile only" not in txt:
                        errors.append(f"02-code-build/{fn}: names Not Eligible without Reconcile only")

        for rel in (
            "01-planning-and-organizing/00-research-and-plan.md",
            "01-planning-and-organizing/01-plan-review.md",
            "01-planning-and-organizing/02-finalise-plan.md",
        ):
            txt = r(rel)
            if txt is not None:
                if not re.search(r"(check-plan\.sh|wf plan lint)[^\n]*--require-tier", txt):
                    errors.append(f"{rel}: does not require --require-tier check")
                if not re.search(r"artifact|inventory", txt, re.I):
                    errors.append(f"{rel}: missing artifact inventory check/seed")

        for rel in ("00-project/plans-completed/README.md", "00-project/docs/agents/changelog-and-troubleshooting.md"):
            txt = r(rel)
            if txt is not None and "03-mark-completed" not in txt:
                errors.append(f"{rel}: does not route completion filing through 03-mark-completed.md")

        setup_txt = r("00-project-setup/01-setup-project.md")
        if setup_txt is not None and not re.search(r"(check-plan\.sh|wf plan lint)[^\n]*--state", setup_txt):
            errors.append("00-project-setup/01-setup-project.md: AGENTS template lacks plan --state lint rule")

        readme_txt = r("README.md")
        if readme_txt is not None and "04-documentation/03-mark-completed.md" not in readme_txt:
            errors.append("README.md: does not link 04-documentation/03-mark-completed.md")

    glossary_txt = r("00-Meta-Workflow/00-meta/glossary.md")
    if glossary_txt is not None and re.search(r"may mark after applicable Verification Bar", glossary_txt, re.I):
        errors.append("00-Meta-Workflow/00-meta/glossary.md: still says 01-execution 'may' tick")

    return errors


def _run_meta_logs_check(root_dir, staged=False, commit_range=None):
    script = os.path.join(root_dir, "scripts", "validation", "check-meta-logs.sh")
    if not os.path.isfile(script):
        return []
    args = ["bash", script, "--staged"] if staged else ["bash", script, "--range", commit_range]
    res = subprocess.run(args, cwd=root_dir, capture_output=True, text=True)
    if res.returncode != 0:
        msg = (res.stderr or res.stdout).strip()
        return [msg or "check-meta-logs failed"]
    return []


def _run_version_check(root_dir):
    script = os.path.join(root_dir, "scripts", "validation", "check-version.sh")
    if not os.path.isfile(script):
        return []
    res = subprocess.run(["bash", script], cwd=root_dir, capture_output=True, text=True)
    if res.returncode != 0:
        return [(res.stderr or res.stdout).strip() or "check-version failed"]
    return []


def cmd_validate(args):
    root_dir = os.path.abspath(args.root or os.getcwd())
    all_errors = []

    if args.links_only:
        problems = check_markdown_links(root_dir, scopes=args.scope or None)
        if problems:
            for p in problems:
                print(f"wf validate: broken link: {p}", file=sys.stderr)
            return 1
        print("wf validate: links OK")
        return 0

    if args.policy_only:
        errs = check_workflow_policies(root_dir)
        if errs:
            for e in errs:
                print(f"wf validate: policy: {e}", file=sys.stderr)
            return 1
        print("wf validate: policies OK")
        return 0

    # Full validation mode
    all_errors.extend(_run_version_check(root_dir))
    link_problems = check_markdown_links(root_dir, scopes=args.scope or None)
    all_errors.extend(f"link: {p}" for p in link_problems)
    if os.path.isfile(os.path.join(root_dir, "00-Meta-Workflow", "00-meta", "plan-template.md")):
        all_errors.extend(f"policy: {e}" for e in check_workflow_policies(root_dir))
    if args.staged:
        all_errors.extend(_run_meta_logs_check(root_dir, staged=True))
    elif args.range:
        all_errors.extend(_run_meta_logs_check(root_dir, commit_range=args.range))

    if all_errors:
        for e in all_errors:
            print(f"wf validate: {e}", file=sys.stderr)
        return 1
    print("wf validate: OK")
    return 0
