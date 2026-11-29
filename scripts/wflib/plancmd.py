"""Plan commands for wf: init, lint, set-status, tasks, split (Design 3 & Design 7)."""
import json
import os
import re
import sys

from . import common

CANONICAL_STATUSES = ("DRAFT", "APPROVED", "IN_PROGRESS", "COMPLETED", "SUPERSEDED", "RETIRED")
VALID_OPEN_REASONS = ("pending", "blocked", "deferred", "retired")
NONCANONICAL_TICKS = ("x", "X", "✓", "✔", "☑")
VALID_TICKS = NONCANONICAL_TICKS + (" ", "✅")

_TIER_VALUE_RE = re.compile(r"^\s*\*\*Tier:\*\*\s+(T[123])\s*$")
_TIER_PREFIX_RE = re.compile(r"^\s*\*\*Tier\b")
_STATUS_LINE_RE = re.compile(r"^\s*\*\*Status:\*\*\s*(.*)$")
_CHOSEN_LINE_RE = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?Chosen:(?:\*\*)?(?:\s|$)", re.IGNORECASE)
_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_H1_RE = re.compile(r"^#\s+")
_H2_RE = re.compile(r"^##\s+(.+?)\s*$")
_H3_PLUS_RE = re.compile(r"^###[#]*\s+")
_BULLET_CHECK_RE = re.compile(r"^(\s*)([-*+]\s+)\[")
_ORDERED_CHECK_RE = re.compile(r"^(\s*)([0-9]+[.)]\s+)\[")
_OPEN_TOKEN_RE = re.compile(r"(?:^|\s)Open:")
_OPEN_VALID_RE = re.compile(r"^(pending|blocked|deferred|retired)(?:[^A-Za-z0-9_]|$)")


def normalize_status_token(raw_value):
    """Normalize a raw **Status:** line value to one of the D-4 canonical tokens or OTHER/NONE."""
    if raw_value is None:
        return "NONE"
    text = raw_value.strip()
    if not text:
        return "NONE"
    text = text.lstrip("✅").strip()
    if re.match(r"^IN PROGRESS(?=$|\s|[—\-:(])", text):
        return "IN_PROGRESS"
    m = re.match(r"^([A-Z_]+)(?=$|\s|[—\-:(])", text)
    if m and m.group(1) in CANONICAL_STATUSES:
        return m.group(1)
    return "OTHER"


def normalize_target_status(raw_arg):
    """Normalize a CLI target status argument for `wf plan set-status`."""
    cleaned = raw_arg.strip().lstrip("✅").strip().upper().replace("-", "_").replace(" ", "_")
    cleaned = re.sub(r"_+", "_", cleaned)
    if cleaned not in CANONICAL_STATUSES:
        allowed = ", ".join(CANONICAL_STATUSES)
        raise common.WfError(f"invalid status {raw_arg!r}; expected one of: {allowed}", 2)
    return cleaned


def _human_title_from_path(plan_path):
    stem = os.path.splitext(os.path.basename(plan_path))[0]
    stem = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
    words = [w for w in re.split(r"[-_]+", stem) if w]
    if not words:
        return "Untitled plan"
    return words[0].capitalize() + (" " + " ".join(words[1:]) if len(words) > 1 else "")


def _extract_last_open_value(text):
    """Return the stripped remainder after the last whitespace-delimited `Open:` token, or None."""
    last_end = None
    for m in _OPEN_TOKEN_RE.finditer(text):
        last_end = m.end()
    if last_end is None:
        return None
    return text[last_end:].lstrip()


def _open_reason_kind(text):
    val = _extract_last_open_value(text)
    if val is None or not val:
        return None
    m = _OPEN_VALID_RE.match(val)
    return m.group(1) if m else None


def _has_field(line, name):
    text = line.lstrip()
    m = re.match(r"^[-*+]\s+", text)
    if m:
        text = text[m.end():]
    return bool(re.search(rf"(?:^|\s){re.escape(name)}:\s*\S", text))


def _extract_field_value(line, name):
    text = line.lstrip()
    m = re.match(r"^[-*+]\s+", text)
    if m:
        text = text[m.end():]
    m = re.search(rf"(?:^|\s){re.escape(name)}:\s*(.+?)\s*$", text)
    return m.group(1).strip() if m else None


def _parse_checkbox(line):
    """Return checkbox info dict if `line` is a Markdown task checkbox line, else None."""
    m = _BULLET_CHECK_RE.match(line)
    kind = "bullet"
    if not m:
        m = _ORDERED_CHECK_RE.match(line)
        kind = "ordered"
    if not m:
        return None
    indent_str = m.group(1)
    prefix = m.group(2)
    indent = len(indent_str)
    content_indent = indent + len(prefix)
    has_tab = ("\t" in indent_str) or ("\t" in prefix)
    rest = line[m.end():]
    close_idx = rest.find("]")
    if close_idx == -1:
        return None
    marker = rest[:close_idx]
    if marker not in VALID_TICKS:
        return None
    tail = rest[close_idx + 1:]
    if not re.match(r"^\s+\S", tail):
        return None
    return {
        "indent": indent,
        "content_indent": content_indent,
        "has_tab": has_tab,
        "kind": kind,
        "marker": marker,
        "tail": tail,
        "text": tail.strip(),
    }


def _is_option_line(line):
    text = line.lstrip()
    text = re.sub(r"^(?:[-*+]\s+|[0-9]+[.)]\s+)", "", text)
    if text.startswith("**"):
        text = text[2:]
    return bool(re.match(r"^option\s+[a-z0-9]", text, re.IGNORECASE))


def _heading_text(raw):
    m = _H2_RE.match(raw)
    if not m:
        return ""
    text = re.sub(r"\s+#+\s*$", "", m.group(1)).strip()
    return text


def analyze_plan_text(text, plan_path="<plan>", require_tier=False, state=False, override_status=None):
    """Parse and validate a Markdown plan document, returning structured results."""
    lines = text.splitlines()
    tier_matches = []
    malformed_tier = False
    raw_status = None
    in_fence = False
    fence_char = ""
    for line in lines:
        fm = _FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            continue
        if in_fence:
            continue
        if _TIER_PREFIX_RE.match(line):
            tm = _TIER_VALUE_RE.match(line)
            if tm:
                tier_matches.append(tm.group(1))
            else:
                malformed_tier = True
        if raw_status is None:
            sm = _STATUS_LINE_RE.match(line)
            if sm:
                raw_status = sm.group(1).strip()

    if malformed_tier or len(tier_matches) > 1:
        tier_state = "MALFORMED"
    elif not tier_matches:
        tier_state = "LEGACY"
    else:
        tier_state = tier_matches[0]

    normalized_status = override_status if override_status else normalize_status_token(raw_status)
    is_draft = (normalized_status == "DRAFT")

    errors = []
    warnings = []
    tasks = []
    criteria = []
    outside_boxes = []

    if tier_state == "MALFORMED":
        errors.append("malformed Tier header; expected exactly one **Tier:** T1, T2, or T3")
        return {
            "plan": plan_path,
            "tier": tier_state,
            "status": {"raw": raw_status, "normalized": normalized_status},
            "errors": errors,
            "warnings": warnings,
            "outside_checkboxes": {"count": 0, "lines": []},
            "tasks": tasks,
            "criteria": criteria,
            "sections": {},
        }

    if tier_state == "LEGACY":
        if require_tier:
            errors.append("no **Tier:** header; --require-tier needs exactly one **Tier:** T1, T2, or T3")
        else:
            warnings.append("warning: no **Tier:** header; treating as legacy")
        return {
            "plan": plan_path,
            "tier": tier_state,
            "status": {"raw": raw_status, "normalized": normalized_status},
            "errors": errors,
            "warnings": warnings,
            "outside_checkboxes": {"count": 0, "lines": []},
            "tasks": tasks,
            "criteria": criteria,
            "sections": {},
        }

    # Detailed parse for T1 / T2 / T3
    in_fence = False
    fence_char = ""
    in_tasks = False
    in_decision = False
    in_criteria = False

    sections = {
        "goal": False,
        "change_surface": False,
        "tasks": False,
        "decision": False,
        "design": False,
        "failure_modes": False,
        "test_strategy": False,
        "rollout": False,
        "artifact_lifecycle": False,
    }
    option_count = 0
    has_chosen = False

    # State-check tracking
    scope_open = None  # None or valid reason string when phase/section preamble sets Open:
    scope_pre = True
    parent_open = None
    parent_ticked = False
    parent_line = 0
    last_box_is_child = False
    open_wait_line = 0
    open_wait_kind = ""
    open_wait_target = None  # dict ref to task/criterion to record error if unclosed

    # Task structure tracking
    in_task = False
    task_number = 0
    current_task = None
    task_indent = 0
    task_content_indent = 0
    task_kind = ""
    task_has_files = False
    task_has_verify = False
    child_active = False
    child_content_indent = -1
    parent_field_max_indent = -1
    parent_field_indents = set()

    def state_flush():
        nonlocal open_wait_line, open_wait_target
        if state and not is_draft and open_wait_line > 0:
            errors.append(
                f"line {open_wait_line}: unticked {open_wait_kind} has no Open: reason (pending, blocked, deferred, or retired)"
            )
            if open_wait_target is not None:
                open_wait_target["state_error"] = "missing Open: reason"
        open_wait_line = 0
        open_wait_target = None

    def state_reset_scope():
        nonlocal scope_open, scope_pre, parent_open, parent_ticked
        state_flush()
        scope_open = None
        scope_pre = True
        parent_open = None
        parent_ticked = False

    def finish_task():
        nonlocal in_task, child_active, current_task
        if in_task:
            if not task_has_files:
                errors.append(f"task {task_number} is missing Files:")
            if not task_has_verify:
                errors.append(f"task {task_number} is missing Verify:")
            in_task = False
            child_active = False
            current_task = None

    def state_open_field(line_no, line_text):
        nonlocal scope_open, open_wait_line, open_wait_target, parent_open
        if not _has_field(line_text, "Open"):
            return
        reason = _open_reason_kind(line_text)
        if state and reason is None:
            errors.append(f"line {line_no}: Open: reason must start with pending, blocked, deferred, or retired")
        if scope_pre:
            if reason is not None:
                scope_open = reason
        else:
            if open_wait_line > 0 and reason is not None:
                if open_wait_target is not None:
                    open_wait_target["open_reason"] = reason
                    open_wait_target["open_valid"] = True
                    open_wait_target["effective_open_reason"] = reason
                open_wait_line = 0
                open_wait_target = None
            if not last_box_is_child and reason is not None:
                parent_open = reason
                if current_task is not None and current_task.get("open_reason") is None:
                    current_task["open_reason"] = reason
                    current_task["open_valid"] = True
                    current_task["effective_open_reason"] = reason

    def handle_state_checkbox(line_no, is_child, kind, cb, entry):
        nonlocal scope_pre, last_box_is_child, parent_ticked, parent_open, parent_line
        nonlocal open_wait_line, open_wait_kind, open_wait_target
        state_flush()
        scope_pre = False
        last_box_is_child = is_child
        marker = cb["marker"]
        if not is_child:
            parent_ticked = (marker == "✅")
            parent_open = None
            parent_line = line_no
        elif state and parent_ticked and marker != "✅":
            errors.append(
                f"line {line_no}: unticked sub-task under a ticked parent (line {parent_line}); "
                "a parent is ticked only when every sub-task is"
            )
        if marker == "✅":
            return
        if _has_field(cb["tail"], "Open"):
            reason = _open_reason_kind(cb["tail"])
            if reason is None:
                if state:
                    errors.append(f"line {line_no}: Open: reason must start with pending, blocked, deferred, or retired")
                entry["open_valid"] = False
            else:
                entry["open_reason"] = reason
                entry["open_valid"] = True
                entry["effective_open_reason"] = reason
                if not is_child:
                    parent_open = reason
            return
        inherited = scope_open or (parent_open if is_child else None)
        if inherited is not None:
            entry["effective_open_reason"] = inherited
            return
        open_wait_line = line_no
        open_wait_kind = kind
        open_wait_target = entry

    def record_task_field(line_text, name):
        nonlocal task_has_files, task_has_verify, parent_field_max_indent
        if not _has_field(line_text, name):
            return
        prefix_match = re.match(r"^(\s*)", line_text)
        prefix = prefix_match.group(1) if prefix_match else ""
        indent = len(prefix)
        if "\t" in prefix:
            errors.append(f"task {task_number} uses a tab-indented {name}: field; use spaces")
            return
        if child_active and indent not in parent_field_indents:
            if indent >= child_content_indent:
                val = _extract_field_value(line_text, name)
                if current_task is not None and current_task["children"]:
                    last_child = current_task["children"][-1]
                    if name == "Files":
                        last_child.setdefault("files", []).append(val)
                    elif name == "Verify":
                        last_child["verify"] = val
                return
        parent_field_indents.add(indent)
        if indent > parent_field_max_indent:
            parent_field_max_indent = indent
        val = _extract_field_value(line_text, name)
        if name == "Files":
            task_has_files = True
            if current_task is not None and val is not None:
                current_task["files"].append(val)
        elif name == "Verify":
            task_has_verify = True
            if current_task is not None and val is not None:
                current_task["verify"] = val

    for idx, line in enumerate(lines, start=1):
        fm = _FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            continue
        if in_fence:
            continue

        if _H3_PLUS_RE.match(line):
            if in_tasks:
                finish_task()
            state_reset_scope()
            continue

        if _H1_RE.match(line):
            if in_tasks:
                finish_task()
            state_reset_scope()
            in_tasks = False
            in_decision = False
            in_criteria = False
            continue

        if _H2_RE.match(line):
            finish_task()
            state_reset_scope()
            heading = _heading_text(line)
            in_tasks = (heading == "Tasks")
            in_decision = (heading == "Decision")
            in_criteria = (heading.lower() == "success criteria")
            if heading == "Goal":
                sections["goal"] = True
            elif heading == "Change Surface":
                sections["change_surface"] = True
            elif heading == "Tasks":
                sections["tasks"] = True
            elif heading == "Decision":
                sections["decision"] = True
            elif heading == "Design & Interfaces":
                sections["design"] = True
            elif heading == "Failure Modes & Recovery":
                sections["failure_modes"] = True
            elif heading == "Test Strategy":
                sections["test_strategy"] = True
            elif heading == "Rollout & Rollback":
                sections["rollout"] = True
            elif heading == "Artifact lifecycle":
                sections["artifact_lifecycle"] = True
            continue

        if in_decision:
            if _is_option_line(line):
                option_count += 1
            if _CHOSEN_LINE_RE.match(line):
                has_chosen = True

        cb = _parse_checkbox(line)
        if not in_tasks and not in_criteria:
            if cb is not None:
                outside_boxes.append(idx)
            continue

        if cb is not None and cb["marker"] in NONCANONICAL_TICKS:
            errors.append(
                f"line {idx}: non-canonical tick [{cb['marker']}]; use [✅] once verified, or [ ] with an Open: reason"
            )

        if in_criteria:
            if cb is not None:
                crit_entry = {
                    "index": len(criteria) + 1,
                    "line": idx,
                    "text": cb["text"],
                    "marker": cb["marker"],
                    "ticked": cb["marker"] == "✅",
                    "open_reason": None,
                    "open_valid": False,
                    "effective_open_reason": None,
                }
                criteria.append(crit_entry)
                handle_state_checkbox(idx, False, "criterion", cb, crit_entry)
            else:
                state_open_field(idx, line)
            continue

        if in_tasks and cb is not None:
            if cb["has_tab"]:
                finish_task()
                errors.append(
                    f"checkbox at line {idx} uses tab indentation; use 0-3 spaces for top-level tasks and 4+ spaces for nested children"
                )
                continue

            checkbox_ambiguous = False
            if cb["indent"] > 3 or not in_task:
                is_top = cb["indent"] <= 3
            elif cb["indent"] <= task_indent or cb["indent"] < task_content_indent:
                is_top = True
            elif cb["kind"] != task_kind:
                is_top = False
            else:
                is_top = False
                checkbox_ambiguous = True

            if is_top:
                finish_task()
                task_number += 1
                in_task = True
                task_indent = cb["indent"]
                task_content_indent = cb["content_indent"]
                task_kind = cb["kind"]
                task_has_files = False
                task_has_verify = False
                child_active = False
                child_content_indent = -1
                parent_field_max_indent = -1
                parent_field_indents = set()
                task_entry = {
                    "index": task_number,
                    "line": idx,
                    "text": cb["text"],
                    "marker": cb["marker"],
                    "ticked": cb["marker"] == "✅",
                    "open_reason": None,
                    "open_valid": False,
                    "effective_open_reason": None,
                    "files": [],
                    "verify": None,
                    "children": [],
                }
                tasks.append(task_entry)
                current_task = task_entry
                handle_state_checkbox(idx, False, "task", cb, task_entry)
                if _has_field(cb["tail"], "Files"):
                    task_has_files = True
                    parent_field_indents.add(task_indent)
                    parent_field_max_indent = task_indent
                    fval = _extract_field_value(cb["tail"], "Files")
                    if fval:
                        task_entry["files"].append(fval)
                if _has_field(cb["tail"], "Verify"):
                    task_has_verify = True
                    parent_field_indents.add(task_indent)
                    parent_field_max_indent = task_indent
                    vval = _extract_field_value(cb["tail"], "Verify")
                    if vval:
                        task_entry["verify"] = vval
            elif in_task:
                if checkbox_ambiguous:
                    errors.append(
                        f"checkbox at line {idx} has ambiguous 0-3-space nesting; use same/lower indent for a sibling, "
                        "a different marker at the content column, or 4+ spaces for a child"
                    )
                    continue
                child_entry = {
                    "line": idx,
                    "text": cb["text"],
                    "marker": cb["marker"],
                    "ticked": cb["marker"] == "✅",
                    "open_reason": None,
                    "open_valid": False,
                    "effective_open_reason": None,
                }
                if current_task is not None:
                    current_task["children"].append(child_entry)
                handle_state_checkbox(idx, True, "sub-task", cb, child_entry)
                child_active = True
                if child_content_indent < 0 or cb["content_indent"] < child_content_indent:
                    child_content_indent = cb["content_indent"]
                if parent_field_max_indent >= child_content_indent:
                    errors.append(
                        f"task {task_number} has ambiguous parent/child field indentation; keep parent fields shallower than child content"
                    )
            else:
                errors.append(
                    f"checkbox at line {idx} is indented {cb['indent']} spaces without an active parent task; top-level tasks allow 0-3 spaces"
                )
            continue

        if in_tasks:
            state_open_field(idx, line)
        if in_tasks and in_task:
            record_task_field(line, "Files")
            record_task_field(line, "Verify")

    finish_task()
    state_flush()

    if not sections["goal"]:
        errors.append("missing required section ## Goal")
    if not sections["change_surface"]:
        errors.append("missing required section ## Change Surface")
    if not sections["tasks"]:
        errors.append("missing required section ## Tasks")
    if task_number == 0:
        errors.append("## Tasks contains no top-level checkbox task")

    if tier_state in ("T2", "T3"):
        if not sections["decision"]:
            errors.append("missing required section ## Decision")
        if not sections["design"]:
            errors.append("missing required section ## Design & Interfaces")
        if not sections["failure_modes"]:
            errors.append("missing required section ## Failure Modes & Recovery")
        if not sections["test_strategy"]:
            errors.append("missing required section ## Test Strategy")
        if not sections["rollout"]:
            errors.append("missing required section ## Rollout & Rollback")
        if option_count < 2:
            errors.append("## Decision must contain at least two Option lines")
        if not has_chosen:
            if normalized_status in ("APPROVED", "IN_PROGRESS", "COMPLETED"):
                errors.append("## Decision must contain a Chosen line")
            elif not is_draft:
                warnings.append("warning: ## Decision has no Chosen line")

    if outside_boxes:
        warnings.append(
            f"warning: {len(outside_boxes)} checkbox(es) outside ## Tasks and ## Success Criteria (lines: "
            + ", ".join(str(n) for n in outside_boxes[:10])
            + (", ..." if len(outside_boxes) > 10 else "")
            + ")"
        )

    return {
        "plan": plan_path,
        "tier": tier_state,
        "status": {"raw": raw_status, "normalized": normalized_status},
        "errors": errors,
        "warnings": warnings,
        "outside_checkboxes": {"count": len(outside_boxes), "lines": outside_boxes},
        "tasks": tasks,
        "criteria": criteria,
        "sections": sections,
    }


def fix_plan_ticks(plan_path, prog="wf plan lint"):
    """Demote non-canonical ticks inside Tasks and Success Criteria to [ ] + Open: pending. Never writes [✅]."""
    text = common.read_text(plan_path)
    lines = text.splitlines()
    had_trailing_nl = text.endswith("\n") or not text
    out = []
    in_fence = False
    fence_char = ""
    in_scope = False
    fixes = 0

    for line in lines:
        fm = _FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            out.append(line)
            continue
        if not in_fence and _H1_RE.match(line):
            in_scope = False
            out.append(line)
            continue
        if not in_fence and _H2_RE.match(line):
            heading = _heading_text(line).lower()
            in_scope = heading in ("tasks", "success criteria")
            out.append(line)
            continue
        if not in_fence and in_scope:
            cb = _parse_checkbox(line)
            if cb is not None and cb["marker"] in NONCANONICAL_TICKS:
                new_line = re.sub(r"\[(x|X|✓|✔|☑)\]", "[ ]", line, count=1)
                if not _has_field(new_line, "Open") or _open_reason_kind(new_line) is None:
                    new_line += " — Open: pending — normalized from a non-canonical tick; re-verify"
                fixes += 1
                out.append(new_line)
                continue
        out.append(line)

    if fixes > 0:
        print(f"normalized {fixes} non-canonical tick(s) to [ ] with Open: pending (never [✅])", file=sys.stderr)
    new_text = "\n".join(out) + ("\n" if had_trailing_nl else "")
    if new_text != text:
        common._atomic_write(plan_path, new_text)
        print(f"{prog}: {plan_path}: rewritten in place by --fix", file=sys.stderr)
    return fixes


def lint_plan(plan_path, require_tier=False, state=False, fix=False, prog="wf plan lint", emit=True, override_status=None):
    """Run fix (if requested) + lint on `plan_path` and return (exit_code, analysis)."""
    if not os.path.isfile(plan_path) or not os.access(plan_path, os.R_OK):
        if emit:
            print(f"{prog}: {plan_path}: file is missing or unreadable", file=sys.stderr)
        return 1, None
    if fix:
        fix_plan_ticks(plan_path, prog=prog)
    text = common.read_text(plan_path)
    analysis = analyze_plan_text(
        text, plan_path=plan_path, require_tier=require_tier, state=state, override_status=override_status
    )
    if emit:
        for w in analysis["warnings"]:
            print(f"{prog}: {plan_path}: {w}", file=sys.stderr)
    if analysis["errors"]:
        if emit:
            for err in analysis["errors"]:
                print(f"{prog}: {plan_path}: {err}", file=sys.stderr)
        return 1, analysis
    if emit:
        if state:
            print(f"{prog}: {plan_path}: OK ({analysis['tier']}, state)")
        else:
            print(f"{prog}: {plan_path}: OK ({analysis['tier']})")
    return 0, analysis


def cmd_lint(args):
    code, _ = lint_plan(
        args.plan,
        require_tier=args.require_tier,
        state=args.state,
        fix=args.fix,
        prog=args.prog or "wf plan lint",
        emit=True,
    )
    return code


def cmd_tasks(args):
    if not os.path.isfile(args.plan) or not os.access(args.plan, os.R_OK):
        raise common.WfError(f"{args.plan}: file is missing or unreadable", 1)
    text = common.read_text(args.plan)
    # Run the exact same validator used by `wf plan lint --state` / `check-plan.sh --state`.
    state_analysis = analyze_plan_text(text, plan_path=args.plan, require_tier=False, state=True)
    base_analysis = analyze_plan_text(text, plan_path=args.plan, require_tier=False, state=False)
    payload = {
        "plan": args.plan,
        "tier": state_analysis["tier"],
        "status": state_analysis["status"],
        "lint_ok": len(base_analysis["errors"]) == 0,
        "state_ok": len(state_analysis["errors"]) == 0,
        "errors": base_analysis["errors"],
        "state_errors": state_analysis["errors"],
        "warnings": state_analysis["warnings"],
        "outside_checkboxes": state_analysis["outside_checkboxes"],
        "tasks": state_analysis["tasks"],
        "criteria": state_analysis["criteria"],
    }
    if args.format == "json":
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"Plan: {payload['plan']} (Tier: {payload['tier']}, Status: {payload['status']['normalized']}, state_ok: {payload['state_ok']})")
        for t in payload["tasks"]:
            mark = "✅" if t["ticked"] else (t["effective_open_reason"] or "OPEN-NO-REASON")
            print(f"  {t['index']}. [{t['marker']}] ({mark}) line {t['line']}: {t['text']}")
    return 0


def _render_plan_scaffold(plan_path, tier, title, rel_plan=None, parent_rel=None, initial_tasks_block=None):
    rel_display = rel_plan or plan_path
    lines = [
        f"# Implementation Plan: {title}",
        "",
        f"**Created:** {common.today()}",
        "**Status:** DRAFT",
        f"**Tier:** {tier}",
        "",
        "## Goal",
        "",
        "<Describe the outcome and why this change is needed.>",
        "",
        "## Change Surface",
        "",
        "- `<target file or module>` — <role>",
        "",
    ]
    if tier in ("T2", "T3"):
        lines.extend([
            "## Decision",
            "",
            "- **Option A:** <Recommended scoped approach.> **Reversibility:** <how to revert.>",
            "- **Option B:** <Alternative approach.> **Reversibility:** <how to revert.>",
            "",
            "**Chosen:** Option A.",
            "",
            "## Design & Interfaces",
            "",
            "- <Module boundaries, signatures, and invariants.>",
            "",
            "## Failure Modes & Recovery",
            "",
            "| Failure | Detection | User sees | Recovery |",
            "|---|---|---|---|",
            "| <Failure case> | <Signal> | <Surface> | <Recovery step> |",
            "",
            "## Test Strategy",
            "",
            "- <Targeted automated tests and verification commands.>",
            "",
            "## Rollout & Rollback",
            "",
            "1. <Ordered rollout step.>",
            "2. <Rollback step if verification fails.>",
            "",
        ])

    lines.extend([
        "## Artifact lifecycle",
        "",
        "| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |",
        "|---|---|---|---|---|",
        f"| `{rel_display}` | <owner repo> | active plan (this document) | At completed terminal gate move to `plans-completed/implementation/` and update indexes | Gate checks final path and state |",
    ])
    if parent_rel:
        lines.append(
            f"| `{parent_rel}` | <owner repo> | parent plan | Retain; spawned this split child plan | Link resolves |"
        )
    lines.extend([
        "| `TODO.md` | <owner repo> | active task index | Retain; row updated at filing | Links checked |",
        "",
        "## Tasks",
        "",
    ])
    if initial_tasks_block:
        lines.extend(initial_tasks_block)
        if initial_tasks_block[-1] != "":
            lines.append("")
    else:
        lines.extend([
            "- [ ] 1. <Describe the implementation step>",
            "  - Files: `<file-to-edit>`",
            "  - Verify: <command or check>",
        ])
    lines.extend([
        "- [ ] File the completed plan package through the terminal gate.",
        "  - Open: pending — gate-owned terminal filing, excluded with its paired criterion from implementation-entry eligibility.",
        f"  - Files: `{rel_display}`, `plans-completed/index.md`, `changelog/index.md`, `TODO.md`",
        "  - Verify: `wf archive` reports `Package filing: VERIFIED` and lint + scoped links pass at final path",
        "",
        "## Success Criteria",
        "",
        "- [ ] <Primary deliverable passes focused verification>",
        "- [ ] Plan status is `✅ COMPLETED`, the plan package is filed under `plans-completed/`, and active `TODO.md` and indexes are updated.",
        "",
    ])
    return "\n".join(lines)


def _relative_from_meta(plan_path):
    cur = os.path.dirname(os.path.abspath(plan_path))
    while True:
        conf_path = os.path.join(cur, common.CONF_NAME)
        if os.path.isfile(conf_path):
            return os.path.relpath(os.path.abspath(plan_path), os.path.dirname(cur)), cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None, None
        cur = parent


def cmd_init(args):
    plan_path = args.path
    if os.path.exists(plan_path) and not args.force:
        raise common.WfError(f"plan already exists: {plan_path}; pass --force to overwrite", 1)
    parent_dir = os.path.dirname(os.path.abspath(plan_path))
    os.makedirs(parent_dir, exist_ok=True)
    title = args.title or _human_title_from_path(plan_path)
    rel_display, _ = _relative_from_meta(plan_path)
    content = _render_plan_scaffold(plan_path, args.tier, title, rel_plan=rel_display or plan_path)
    common._atomic_write(plan_path, content)
    print(f"wf plan init: wrote {plan_path} ({args.tier})")
    return 0


def cmd_set_status(args):
    plan_path = args.plan
    if not os.path.isfile(plan_path) or not os.access(plan_path, os.R_OK):
        raise common.WfError(f"{plan_path}: file is missing or unreadable", 1)
    target = normalize_target_status(args.status)
    if target in ("APPROVED", "IN_PROGRESS", "COMPLETED"):
        code, analysis = lint_plan(
            plan_path,
            require_tier=True,
            state=True,
            fix=False,
            prog="wf plan set-status",
            emit=True,
            override_status=target,
        )
        if code != 0:
            raise common.WfError(
                f"cannot set status {target} on {plan_path}: plan failed --require-tier --state checks",
                1,
            )

    display_status = "✅ COMPLETED" if target == "COMPLETED" else target
    if args.reason:
        display_status = f"{display_status} — {args.reason.strip()}"
    new_status_line = f"**Status:** {display_status}"

    text = common.read_text(plan_path)
    lines = text.splitlines()
    had_trailing_nl = text.endswith("\n") or not text
    in_fence = False
    fence_char = ""
    replaced = False
    out = []
    for line in lines:
        fm = _FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            out.append(line)
            continue
        if not in_fence and not replaced and _STATUS_LINE_RE.match(line):
            out.append(new_status_line)
            replaced = True
            continue
        out.append(line)

    if not replaced:
        insert_idx = 0
        for i, line in enumerate(out):
            if _H1_RE.match(line) or line.startswith("**Created:**"):
                insert_idx = i + 1
        out.insert(insert_idx, new_status_line)
        if insert_idx == 1:
            out.insert(1, "")

    common._atomic_write(plan_path, "\n".join(out) + ("\n" if had_trailing_nl else ""))
    print(f"wf plan set-status: {plan_path} -> {display_status}")
    return 0


def _collect_top_task_blocks(text):
    """Return list of dicts `{index, id_token, start_line, end_line}` (0-based line indices) for top-level tasks."""
    lines = text.splitlines()
    in_fence = False
    fence_char = ""
    in_tasks = False
    in_task = False
    task_indent = 0
    task_content_indent = 0
    task_kind = ""
    blocks = []
    current = None

    for idx, line in enumerate(lines):
        fm = _FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            continue
        if in_fence:
            continue
        if _H1_RE.match(line):
            if current is not None:
                current["end"] = idx
                blocks.append(current)
                current = None
            in_tasks = False
            in_task = False
            continue
        if _H2_RE.match(line):
            if current is not None:
                current["end"] = idx
                blocks.append(current)
                current = None
            in_tasks = (_heading_text(line) == "Tasks")
            in_task = False
            continue
        if _H3_PLUS_RE.match(line):
            if current is not None:
                current["end"] = idx
                blocks.append(current)
                current = None
            in_task = False
            continue
        if not in_tasks:
            continue
        cb = _parse_checkbox(line)
        if cb is not None:
            if cb["indent"] > 3 or not in_task:
                is_top = cb["indent"] <= 3
            elif cb["indent"] <= task_indent or cb["indent"] < task_content_indent:
                is_top = True
            else:
                is_top = False
            if is_top:
                if current is not None:
                    current["end"] = idx
                    blocks.append(current)
                in_task = True
                task_indent = cb["indent"]
                task_content_indent = cb["content_indent"]
                task_kind = cb["kind"]
                id_match = re.match(r"^([A-Za-z0-9_.-]+)(?:[:.]|\s)", cb["text"])
                current = {
                    "index": len(blocks) + 1,
                    "id_token": id_match.group(1) if id_match else str(len(blocks) + 1),
                    "start": idx,
                    "end": len(lines),
                    "text": cb["text"],
                }
    if current is not None:
        current["end"] = len(lines)
        blocks.append(current)
    # Trim trailing blank lines from each block end
    for b in blocks:
        while b["end"] > b["start"] + 1 and not lines[b["end"] - 1].strip():
            b["end"] -= 1
    return blocks


def _append_artifact_lifecycle_row(plan_path, source_locator, relationship, disposition, verification="Link resolves"):
    text = common.read_text(plan_path)
    lines = text.splitlines()
    had_trailing_nl = text.endswith("\n") or not text
    new_row = f"| `{source_locator}` | <owner repo> | {relationship} | {disposition} | {verification} |"
    in_al = False
    table_end = None
    for i, line in enumerate(lines):
        if _H2_RE.match(line):
            if in_al:
                break
            in_al = (_heading_text(line) == "Artifact lifecycle")
            continue
        if in_al and line.strip().startswith("|"):
            table_end = i + 1
    if table_end is not None:
        if new_row not in text:
            lines.insert(table_end, new_row)
    else:
        # Insert Artifact lifecycle section right before ## Tasks (or at end)
        insert_at = len(lines)
        for i, line in enumerate(lines):
            if _H2_RE.match(line) and _heading_text(line) == "Tasks":
                insert_at = i
                break
        block = [
            "## Artifact lifecycle",
            "",
            "| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |",
            "|---|---|---|---|---|",
            new_row,
            "",
        ]
        lines[insert_at:insert_at] = block
    common._atomic_write(plan_path, "\n".join(lines) + ("\n" if had_trailing_nl else ""))


def _update_todo_on_split(meta_dir, todo_rel, parent_path, child_path, child_title):
    todo_path = os.path.join(meta_dir, todo_rel)
    if not os.path.isfile(todo_path):
        return
    todo_dir = os.path.dirname(os.path.abspath(todo_path))
    parent_rel = os.path.relpath(os.path.abspath(parent_path), todo_dir).replace(os.sep, "/")
    child_rel = os.path.relpath(os.path.abspath(child_path), todo_dir).replace(os.sep, "/")
    child_bullet = f"- [ ] [{child_title}]({child_rel}) — Open: pending — split from [{os.path.basename(parent_path)}]({parent_rel})."
    with common.Lock(meta_dir):
        for _ in range(common.CAS_ATTEMPTS):
            text = common.read_text(todo_path)
            digest = common.content_hash(text)
            if f"({child_rel})" in text:
                return
            lines = text.splitlines()
            had_nl = text.endswith("\n") or not text
            insert_at = None
            for i, line in enumerate(lines):
                if f"({parent_rel})" in line:
                    insert_at = i + 1
                    break
            if insert_at is None:
                for i, line in enumerate(lines):
                    if line.strip() == "## Active":
                        insert_at = i + 1
                        while insert_at < len(lines) and not lines[insert_at].strip():
                            insert_at += 1
                        break
            if insert_at is None:
                insert_at = len(lines)
            lines.insert(insert_at, child_bullet)
            updated = "\n".join(lines) + ("\n" if had_nl else "")
            if common.content_hash(common.read_text(todo_path)) != digest:
                continue
            common._atomic_write(todo_path, updated)
            return
        raise common.WfError(f"could not update {todo_path} atomically during split")


def cmd_split(args):
    parent_path = args.plan
    child_path = args.to
    if not os.path.isfile(parent_path) or not os.access(parent_path, os.R_OK):
        raise common.WfError(f"{parent_path}: file is missing or unreadable", 1)
    if os.path.exists(child_path):
        raise common.WfError(f"destination plan already exists: {child_path}", 1)

    parent_text = common.read_text(parent_path)
    parent_analysis = analyze_plan_text(parent_text, plan_path=parent_path)
    blocks = _collect_top_task_blocks(parent_text)
    if not blocks:
        raise common.WfError(f"{parent_path}: no top-level tasks found under ## Tasks", 1)

    requested = [tok.strip() for tok in args.tasks.split(",") if tok.strip()]
    if not requested:
        raise common.WfError("--tasks must list at least one task index or ID", 2)

    selected = []
    seen_idx = set()
    for tok in requested:
        matches = [b for b in blocks if (tok.isdigit() and b["index"] == int(tok)) or b["id_token"] == tok]
        if not matches:
            raise common.WfError(f"task {tok!r} not found in {parent_path}", 1)
        for m in matches:
            if m["index"] not in seen_idx:
                seen_idx.add(m["index"])
                selected.append(m)

    parent_lines = parent_text.splitlines()
    had_trailing_nl = parent_text.endswith("\n") or not parent_text
    moved_lines = []
    for b in selected:
        moved_lines.extend(parent_lines[b["start"]:b["end"]])

    tier = args.tier or (parent_analysis["tier"] if parent_analysis["tier"] in ("T1", "T2", "T3") else "T1")
    child_title = args.title or _human_title_from_path(child_path)

    parent_dir = os.path.dirname(os.path.abspath(parent_path))
    child_dir = os.path.dirname(os.path.abspath(child_path))
    os.makedirs(child_dir, exist_ok=True)
    child_rel_from_parent = os.path.relpath(os.path.abspath(child_path), parent_dir).replace(os.sep, "/")
    parent_rel_from_child = os.path.relpath(os.path.abspath(parent_path), child_dir).replace(os.sep, "/")

    rel_display, meta_dir = _relative_from_meta(child_path)
    child_content = _render_plan_scaffold(
        child_path,
        tier,
        child_title,
        rel_plan=rel_display or child_path,
        parent_rel=parent_rel_from_child,
        initial_tasks_block=moved_lines,
    )
    common._atomic_write(child_path, child_content)

    # Mark moved tasks in parent as deferred to the split child plan (never drop tasks).
    new_parent_lines = list(parent_lines)
    for b in sorted(selected, key=lambda x: x["start"], reverse=True):
        task_line = new_parent_lines[b["start"]]
        task_line = re.sub(r"\[( |x|X|✓|✔|☑|✅)\]", "[ ]", task_line, count=1)
        # Replace any trailing Open: field or append canonical deferred disposition.
        last_open = None
        for m in _OPEN_TOKEN_RE.finditer(task_line):
            last_open = m.start()
        if last_open is not None:
            task_line = task_line[:last_open].rstrip(" —-")
        task_line += f" — Open: deferred — split to [{child_rel_from_parent}]({child_rel_from_parent})"
        new_parent_lines[b["start"]] = task_line

    common._atomic_write(parent_path, "\n".join(new_parent_lines) + ("\n" if had_trailing_nl else ""))
    _append_artifact_lifecycle_row(
        parent_path,
        child_rel_from_parent,
        "split child plan",
        f"Retain in child plan; moved tasks {', '.join(requested)}",
    )

    if meta_dir is not None:
        try:
            conf = common.Conf(os.path.dirname(meta_dir))
            if conf.todo_rel:
                _update_todo_on_split(conf.meta_dir, conf.todo_rel, parent_path, child_path, child_title)
        except common.WfError:
            pass
    elif args.root:
        try:
            conf = common.Conf(common.find_root(args.root))
            if conf.todo_rel:
                _update_todo_on_split(conf.meta_dir, conf.todo_rel, parent_path, child_path, child_title)
        except common.WfError:
            pass

    print(f"wf plan split: moved {len(selected)} task(s) from {parent_path} to {child_path}")
    return 0


def dispatch(args):
    if args.plan_cmd == "init":
        return cmd_init(args)
    if args.plan_cmd == "lint":
        return cmd_lint(args)
    if args.plan_cmd == "set-status":
        return cmd_set_status(args)
    if args.plan_cmd == "tasks":
        return cmd_tasks(args)
    if args.plan_cmd == "split":
        return cmd_split(args)
    raise common.WfError(f"unknown plan verb {args.plan_cmd!r}", 2)
