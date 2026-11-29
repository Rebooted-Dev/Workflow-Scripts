"""Transactional, journaled plan archiving (`wf archive`, Design 4)."""
import json
import os
import re
import urllib.parse

from . import common, plancmd

VALID_CATEGORIES = ("implementation", "investigation", "migration", "review", "tooling")
_LINK_RE = re.compile(r"(!?\[[^\]]*\])\(([^)]+)\)")


def _maybe_inject_fault(step_num):
    val = os.environ.get("WF_ARCHIVE_FAIL_AFTER_STEP", "").strip()
    if val and val.isdigit() and int(val) == step_num:
        raise common.WfError(f"injected archive failure after step {step_num}", 9)


def _find_meta_for_plan(plan_abs, root_arg=None):
    if root_arg:
        return common.Conf(common.find_root(root_arg))
    cur = os.path.dirname(plan_abs)
    while True:
        if any(os.path.isfile(os.path.join(cur, name, common.CONF_NAME)) for name in ("project", "00-project")):
            return common.Conf(cur)
        if os.path.isfile(os.path.join(cur, common.CONF_NAME)):
            return common.Conf(os.path.dirname(cur))
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return common.Conf(common.find_root(None))


def _load_existing_journal(meta_dir, plan_abs):
    wf_dir = os.path.join(meta_dir, ".wf")
    if not os.path.isdir(wf_dir):
        return None, None
    for name in sorted(os.listdir(wf_dir)):
        if not (name.startswith("archive-") and name.endswith(".json")):
            continue
        jpath = os.path.join(wf_dir, name)
        try:
            data = json.loads(common.read_text(jpath))
        except (OSError, json.JSONDecodeError):
            continue
        if os.path.abspath(data.get("src_plan", "")) == plan_abs or os.path.abspath(data.get("dst_plan", "")) == plan_abs:
            return jpath, data
    return None, None


def _is_filing_task(task):
    text = task["text"].lower()
    return ("terminal gate" in text or "file the completed plan" in text or "filing" in text) and (
        task.get("open_reason") == "pending" or not task["ticked"]
    )


def _is_filing_criterion(crit):
    text = crit["text"].lower()
    return ("completed" in text or "plans-completed" in text or "filed" in text or "todo.md" in text)


def _extract_title(text, fallback_path):
    for line in text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            for prefix in ("Implementation Plan:", "Plan:"):
                if title.startswith(prefix):
                    title = title[len(prefix):].strip()
            return title or os.path.basename(fallback_path)
    return os.path.basename(fallback_path)


def _detect_bundle_mode(conf, plan_abs, plan_text, force_bundle=False, force_flat=False):
    if force_bundle:
        return True
    if force_flat:
        return False
    plans_dir = os.path.abspath(os.path.join(conf.meta_dir, "plans"))
    plan_dir = os.path.dirname(plan_abs)
    if plan_dir == plans_dir or not plan_dir.startswith(plans_dir + os.sep):
        return False
    # Inside a sub-directory of plans/: inspect Artifact lifecycle for bundle intent.
    bundle_name = os.path.basename(plan_dir)
    in_al = False
    for line in plan_text.splitlines():
        if line.startswith("## "):
            in_al = line.strip() == "## Artifact lifecycle"
            continue
        if in_al and (f"{bundle_name}/" in line or "bundle" in line.lower()):
            return True
    return False


def _iter_md_files(root_dir):
    out = []
    if not os.path.isdir(root_dir):
        return out
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in sorted(dirnames) if d not in (".git", "node_modules", ".wf")]
        for fn in sorted(filenames):
            if fn.endswith(".md"):
                out.append(os.path.join(dirpath, fn))
    return out


def _rewrite_links_in_file(file_path, old_file_path, src_root, dst_root, is_moved_file):
    text = common.read_text(file_path)
    lines = text.splitlines()
    had_nl = text.endswith("\n") or not text
    in_fence = False
    fence_char = ""
    changed = False
    out_lines = []

    src_root_abs = os.path.abspath(src_root)
    dst_root_abs = os.path.abspath(dst_root)
    is_dir_move = os.path.isdir(dst_root_abs)

    def map_moved_target(abs_target):
        if is_dir_move:
            if abs_target == src_root_abs or abs_target.startswith(src_root_abs + os.sep):
                rel = os.path.relpath(abs_target, src_root_abs)
                return os.path.normpath(os.path.join(dst_root_abs, rel))
        else:
            if abs_target == src_root_abs:
                return dst_root_abs
        return None

    for line in lines:
        fm = plancmd._FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue

        def _repl(match):
            nonlocal changed
            prefix = match.group(1)
            raw = match.group(2).strip()
            if not raw or raw.startswith("#") or re.match(r"^[a-z][a-z0-9+.-]*:", raw, re.I) or raw.startswith("/"):
                return match.group(0)
            if "#" in raw:
                target_part, anchor = raw.split("#", 1)
                anchor_suffix = "#" + anchor
            else:
                target_part, anchor_suffix = raw, ""
            if not target_part:
                return match.group(0)
            decoded = urllib.parse.unquote(target_part)
            base_dir = os.path.dirname(old_file_path if is_moved_file else file_path)
            resolved_old = os.path.normpath(os.path.join(base_dir, decoded))
            mapped = map_moved_target(resolved_old)
            if is_moved_file:
                new_target_abs = mapped if mapped is not None else resolved_old
                new_rel = os.path.relpath(new_target_abs, os.path.dirname(file_path)).replace(os.sep, "/")
                if new_rel != target_part:
                    changed = True
                return f"{prefix}({new_rel}{anchor_suffix})"
            if mapped is not None:
                new_rel = os.path.relpath(mapped, os.path.dirname(file_path)).replace(os.sep, "/")
                if new_rel != target_part:
                    changed = True
                return f"{prefix}({new_rel}{anchor_suffix})"
            return match.group(0)

        new_line = _LINK_RE.sub(_repl, line)
        out_lines.append(new_line)

    if changed:
        common._atomic_write(file_path, "\n".join(out_lines) + ("\n" if had_nl else ""))
    return changed


def _rebase_all_links(conf, journal):
    src_root = journal["src_root"]
    dst_root = journal["dst_root"]
    if journal["mode"] == "bundle":
        moved_files = _iter_md_files(dst_root)
        for new_f in moved_files:
            rel = os.path.relpath(new_f, dst_root)
            old_f = os.path.join(src_root, rel)
            _rewrite_links_in_file(new_f, old_f, src_root, dst_root, is_moved_file=True)
    else:
        _rewrite_links_in_file(dst_root, src_root, src_root, dst_root, is_moved_file=True)

    # Scan inbound references in active meta directories and top-level docs/files.
    scan_files = []
    for sub in ("plans", "build", "research", "docs", "learnings", "changelog", "troubleshooting"):
        scan_files.extend(_iter_md_files(os.path.join(conf.meta_dir, sub)))
    scan_files.extend(_iter_md_files(os.path.join(conf.root, "docs")))
    for top in ("PROJECT.md", "AGENTS.md"):
        p = os.path.join(conf.root, top)
        if os.path.isfile(p):
            scan_files.append(p)
    dst_abs = os.path.abspath(dst_root)
    for fpath in scan_files:
        fpath_abs = os.path.abspath(fpath)
        if fpath_abs == dst_abs or fpath_abs.startswith(dst_abs + os.sep):
            continue
        _rewrite_links_in_file(fpath, fpath, src_root, dst_root, is_moved_file=False)


def _update_todo_on_archive(conf, src_plan, dst_plan, date_str):
    if not conf.todo_rel:
        return
    todo_path = os.path.join(conf.meta_dir, conf.todo_rel)
    if not os.path.isfile(todo_path):
        return
    todo_dir = os.path.dirname(os.path.abspath(todo_path))
    old_rel = os.path.relpath(os.path.abspath(src_plan), todo_dir).replace(os.sep, "/")
    new_rel = os.path.relpath(os.path.abspath(dst_plan), todo_dir).replace(os.sep, "/")
    with common.Lock(conf.meta_dir):
        for _ in range(common.CAS_ATTEMPTS):
            text = common.read_text(todo_path)
            digest = common.content_hash(text)
            lines = text.splitlines()
            had_nl = text.endswith("\n") or not text
            changed = False
            for i, line in enumerate(lines):
                if f"({old_rel})" in line or f"({new_rel})" in line:
                    updated_line = line
                    updated_line = updated_line.replace(f"({old_rel})", f"({new_rel})")
                    updated_line = re.sub(r"^(\s*[-*+]\s+)\[ \]", r"\1[✅]", updated_line, count=1)
                    if "verified complete" not in updated_line.lower():
                        # Strip Open: pending suffix if present
                        open_idx = updated_line.find("— Open:")
                        if open_idx != -1:
                            updated_line = updated_line[:open_idx].rstrip()
                        updated_line += f" — verified complete {date_str}; filed to `{new_rel}`."
                    if updated_line != line:
                        lines[i] = updated_line
                        changed = True
            if not changed:
                return
            updated_text = "\n".join(lines) + ("\n" if had_nl else "")
            if common.content_hash(common.read_text(todo_path)) != digest:
                continue
            common._atomic_write(todo_path, updated_text)
            return
        raise common.WfError(f"could not update {todo_path} atomically during archive")


def _mark_final_plan(dst_plan):
    text = common.read_text(dst_plan)
    lines = text.splitlines()
    had_nl = text.endswith("\n") or not text
    analysis = plancmd.analyze_plan_text(text, plan_path=dst_plan)
    filing_task_lines = {t["line"] for t in analysis["tasks"] if _is_filing_task(t)}
    filing_crit_lines = {c["line"] for c in analysis["criteria"] if _is_filing_criterion(c)}

    has_pkg_filing = False
    status_line_idx = None
    out = []
    for idx, line in enumerate(lines, start=1):
        if line.startswith("**Status:**"):
            status_line_idx = len(out)
            out.append("**Status:** ✅ COMPLETED")
            continue
        if line.startswith("**Package filing:**"):
            has_pkg_filing = True
            out.append("**Package filing:** VERIFIED")
            continue
        if idx in filing_task_lines or idx in filing_crit_lines:
            new_line = re.sub(r"\[ \]", "[✅]", line, count=1)
            new_line = re.sub(r"\s*—\s*Open:\s*(?:pending|blocked|deferred|retired).*$", "", new_line)
            out.append(new_line)
            continue
        out.append(line)

    if not has_pkg_filing:
        insert_at = (status_line_idx + 1) if status_line_idx is not None else 1
        out.insert(insert_at, "**Package filing:** VERIFIED")

    common._atomic_write(dst_plan, "\n".join(out) + ("\n" if had_nl else ""))


def _scoped_link_check(root_dir, scopes):
    from . import validatecmd
    problems = validatecmd.check_markdown_links(root_dir, scopes=scopes)
    if problems:
        raise common.WfError("archived package has broken links:\n" + "\n".join(problems), 1)


def _write_journal(jpath, data):
    os.makedirs(os.path.dirname(jpath), exist_ok=True)
    common._atomic_write(jpath, json.dumps(data, indent=2) + "\n")


def cmd_archive(args):
    plan_arg = args.plan
    plan_abs = os.path.abspath(plan_arg)
    conf = _find_meta_for_plan(plan_abs, root_arg=args.root)

    jpath, journal = _load_existing_journal(conf.meta_dir, plan_abs)
    if journal is None:
        # Step 1: Preflight on the active plan.
        if not os.path.isfile(plan_abs) or not os.access(plan_abs, os.R_OK):
            raise common.WfError(f"{plan_arg}: file is missing or unreadable", 1)
        code, analysis = plancmd.lint_plan(plan_abs, require_tier=True, state=True, emit=True)
        if code != 0:
            raise common.WfError(f"preflight lint failed for {plan_arg}; fix lint errors before archiving", 1)

        unticked_non_filing = []
        for t in analysis["tasks"]:
            if not t["ticked"] and not _is_filing_task(t):
                unticked_non_filing.append(f"task {t['index']} (line {t['line']})")
        for c in analysis["criteria"]:
            if not c["ticked"] and not _is_filing_criterion(c):
                unticked_non_filing.append(f"criterion {c['index']} (line {c['line']})")
        if unticked_non_filing:
            raise common.WfError(
                "cannot archive while non-filing boxes remain unticked: " + ", ".join(unticked_non_filing),
                1,
            )

        category = args.category or "implementation"
        if category not in VALID_CATEGORIES:
            raise common.WfError(f"invalid archive category {category!r}; choose from {', '.join(VALID_CATEGORIES)}", 2)

        plan_text = common.read_text(plan_abs)
        is_bundle = _detect_bundle_mode(
            conf, plan_abs, plan_text, force_bundle=args.bundle, force_flat=args.flat
        )
        cat_dir = os.path.join(conf.completed_dir, category)
        if is_bundle:
            src_root = os.path.dirname(plan_abs)
            bundle_name = os.path.basename(src_root)
            dst_root = os.path.join(cat_dir, bundle_name)
            dst_plan = os.path.join(dst_root, os.path.basename(plan_abs))
            slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", bundle_name)
        else:
            src_root = plan_abs
            dst_root = os.path.join(cat_dir, os.path.basename(plan_abs))
            dst_plan = dst_root
            slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", os.path.splitext(os.path.basename(plan_abs))[0])

        if os.path.exists(dst_root):
            raise common.WfError(f"archive destination already exists: {dst_root}", 1)

        journal = {
            "version": 1,
            "mode": "bundle" if is_bundle else "flat",
            "src_root": src_root,
            "dst_root": dst_root,
            "src_plan": plan_abs,
            "dst_plan": dst_plan,
            "category": category,
            "plan_title": _extract_title(plan_text, plan_abs),
            "date": common.today(),
            "moves_done": False,
            "links_rebased": False,
            "completed_row_written": False,
            "changelog_row_written": False,
            "todo_updated": False,
            "status_marked": False,
            "verified": False,
        }
        if args.dry_run:
            print(json.dumps(journal, indent=2))
            return 0
        jpath = os.path.join(conf.meta_dir, ".wf", f"archive-{slug}.json")
        _write_journal(jpath, journal)
        _maybe_inject_fault(2)

    if args.dry_run:
        print(json.dumps(journal, indent=2))
        return 0

    # Step 3: Move file or bundle directory.
    if not journal["moves_done"]:
        if os.path.exists(journal["dst_root"]):
            raise common.WfError(f"archive destination already exists: {journal['dst_root']}", 1)
        os.makedirs(os.path.dirname(journal["dst_root"]), exist_ok=True)
        os.rename(journal["src_root"], journal["dst_root"])
        journal["moves_done"] = True
        _write_journal(jpath, journal)
    _maybe_inject_fault(3)

    # Step 4: Rebase outbound and rewrite inbound links.
    if not journal["links_rebased"]:
        _rebase_all_links(conf, journal)
        journal["links_rebased"] = True
        _write_journal(jpath, journal)
    _maybe_inject_fault(4)

    # Step 5: Index rows and TODO.md (idempotent under lock).
    rel_from_completed = os.path.relpath(journal["dst_plan"], os.path.dirname(conf.completed_index)).replace(os.sep, "/")
    if not journal["completed_row_written"]:
        comp_row = (
            f"| {journal['date']} | {journal['category']} | {journal['plan_title']} | "
            f"{rel_from_completed} | Archived via wf archive |"
        )
        if not common.index_contains(conf.completed_index, rel_from_completed):
            common.prepend_row(conf.meta_dir, conf.completed_index, comp_row)
        journal["completed_row_written"] = True
        _write_journal(jpath, journal)
    _maybe_inject_fault(5)

    rel_from_changelog = os.path.relpath(journal["dst_plan"], os.path.dirname(conf.changelog_index)).replace(os.sep, "/")
    if not journal["changelog_row_written"]:
        cl_row = (
            f"| {journal['date']} | plan | {journal['plan_title']} | "
            f"{rel_from_changelog} | Filed to {journal['category']} via wf archive |"
        )
        if not common.index_contains(conf.changelog_index, rel_from_changelog):
            common.prepend_row(conf.meta_dir, conf.changelog_index, cl_row)
        journal["changelog_row_written"] = True
        _write_journal(jpath, journal)
    _maybe_inject_fault(6)

    if not journal["todo_updated"]:
        _update_todo_on_archive(conf, journal["src_plan"], journal["dst_plan"], journal["date"])
        journal["todo_updated"] = True
        _write_journal(jpath, journal)

    # Step 6: Mark final plan COMPLETED + tick filing pair + Package filing: VERIFIED.
    if not journal["status_marked"]:
        _mark_final_plan(journal["dst_plan"])
        journal["status_marked"] = True
        _write_journal(jpath, journal)
    _maybe_inject_fault(7)

    # Step 7: Final lint and scoped link verification.
    if not journal["verified"]:
        code, _ = plancmd.lint_plan(journal["dst_plan"], require_tier=True, state=True, emit=True)
        if code != 0:
            raise common.WfError(f"final-path lint failed on {journal['dst_plan']}", 1)
        scopes = [journal["dst_root"], conf.completed_index, conf.changelog_index]
        if conf.todo_rel:
            todo_p = os.path.join(conf.meta_dir, conf.todo_rel)
            if os.path.isfile(todo_p):
                scopes.append(todo_p)
        _scoped_link_check(conf.root, scopes)
        journal["verified"] = True
        _write_journal(jpath, journal)

    # Step 8: Delete journal.
    try:
        os.unlink(jpath)
    except FileNotFoundError:
        pass
    print("Package filing: VERIFIED")
    print(f"wf archive: filed {journal['dst_plan']}")
    return 0
