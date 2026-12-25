"""`wf learn` verbs: add, adopt, check, digest, approve.

D-2 rules (applied as the plan's recommended defaults):
- NOTED entries need a non-empty free-text **Source:**;
- ACTIVE additionally needs a non-`unverified` Source, an **Approved:** date,
  and rule text after `ACTIVE;` in the index row;
- the `## Notes` section is optional for entries dated before the conf's
  legacy_notes_cutoff and required from the cutoff on.
"""
import os
import re
import sys

from . import common
from .common import check_title, slugify, today, valid_date, write_entry

SECTIONS = ("Situation", "Pattern to avoid", "Better approach", "Verification", "Notes")
STATUSES = ("ACTIVE", "NOTED", "PROMOTED", "SUPERSEDED")
_MD_LINK_RE = re.compile(r"^\[[^\[\]]+\]\(([^()]+)\)$")


def _unwrap_file_cell(cell):
    cell = (cell or "").strip()
    match = _MD_LINK_RE.fullmatch(cell)
    return match.group(1).strip() if match else cell


def _safe_entry(conf, rel):
    match = re.fullmatch(r"([a-z0-9_-]+)/(\d{4}-\d{2}-\d{2})-\1-[a-z0-9-]+\.md", rel)
    if not match or match[1] not in conf.learn_categories or not valid_date(match[2]):
        raise common.WfError(f"invalid learnings entry path: {rel}", 2)
    path = conf.learnings_entry(rel)
    if any(os.path.islink(p) for p in (conf.learnings_dir, os.path.dirname(path), path)):
        raise common.WfError(f"symlink in learnings path: {rel}", 2)
    return path


def dispatch(conf, args):
    if os.path.islink(conf.learnings_dir) or os.path.islink(conf.learnings_index):
        raise common.WfError("symlink in learnings directory or index", 2)
    if args.learn_cmd == "add":
        return cmd_add(conf, args)
    if args.learn_cmd == "adopt":
        return cmd_adopt(conf, args)
    if args.learn_cmd == "check":
        return cmd_check(conf, args)
    if args.learn_cmd == "digest":
        return cmd_digest(conf, args)
    if args.learn_cmd == "approve":
        return cmd_approve(conf, args)
    raise common.WfError(f"unknown learn verb {args.learn_cmd!r}", 2)


def _resolve_date(args):
    date = args.date or today()
    if not valid_date(date):
        raise common.WfError(f"invalid date {date!r}; use YYYY-MM-DD", 2)
    return date


def cmd_add(conf, args):
    if args.category not in conf.learn_categories:
        raise common.WfError(
            f"unknown learnings category '{args.category}' (conf lists: {' '.join(conf.learn_categories)})", 2)
    title = check_title(args.title)
    if args.source is not None:
        raw_source = common.check_single_line(args.source, label="source", allow_empty=True, allow_pipe=True)
    else:
        raw_source = ""
    for index_path in (conf.changelog_index, conf.trouble_index):
        if common.index_contains(index_path, f"| {title} |"):
            print(f"wf learn add: '{title}' is already recorded in {os.path.relpath(index_path, conf.meta_dir)}; "
                  "link that entry instead of duplicating it (learnings README: what the changelog or "
                  "troubleshooting already records does not belong here)")
            return 0
    date = _resolve_date(args)
    slug = slugify(title)
    rel = f"{args.category}/{date}-{args.category}-{slug}.md"
    path = _safe_entry(conf, rel)
    row_key = f"| {args.category} | {title} |"
    source = raw_source or \
        "unverified - replace with the actual source: a developer message, a command and its result, or a file path"
    entry = (f"# {title}\n\n"
             f"**Date:** {date}\n"
             f"**Category:** {args.category}\n"
             f"**Status:** NOTED\n"
             f"**Source:** {source}\n\n"
             f"---\n\n"
             f"## Situation\n- Recorded by wf learn add; describe what happened in one or two lines.\n\n"
             f"## Pattern to avoid\n- None.\n\n"
             f"## Better approach\n- None.\n\n"
             f"## Verification\n- None.\n\n"
             f"## Notes\n- None.\n")
    row = f"| {date} | {args.category} | {title} | {rel} | NOTED |"

    def _has_row():
        if common.index_contains(conf.learnings_index, row_key) or common.index_contains(conf.learnings_index, f"| {rel} |"):
            return True
        return any(len(cells) >= 4 and _unwrap_file_cell(cells[3]) == rel
                   for _ln, cells, _raw in _parse_rows(conf.learnings_index))

    try:
        with common.Lock(conf.meta_dir):
            if _has_row():
                print(f"wf learn add: already recorded: {rel}")
                return 0
            if os.path.exists(path):
                print(f"wf learn add: entry file exists without an index row: {rel}; use 'wf learn adopt {rel}'")
                return 0
            os.makedirs(os.path.dirname(path), exist_ok=True)
            write_entry(path, entry)
            common._prepend_row_locked(conf.learnings_index, row)
            print(f"wf learn add: {rel}")
            return 0
    except common.LockError:
        if _has_row():
            print(f"wf learn add: already recorded: {rel}")
            return 0
        if os.path.exists(path):
            print(f"wf learn add: entry file exists without an index row: {rel}; use 'wf learn adopt {rel}'")
            return 0
        os.makedirs(os.path.dirname(path), exist_ok=True)
        try:
            write_entry(path, entry)
        except common.WfError:
            if _has_row():
                print(f"wf learn add: already recorded: {rel}")
                return 0
            print(f"wf learn add: entry file exists without an index row: {rel}; use 'wf learn adopt {rel}'")
            return 0
        print(f"wf: index lock busy; add this row to {conf.learnings_index} manually:\n{row}", file=sys.stderr)
        print(f"wf learn add: {rel}")
        return 1


def cmd_adopt(conf, args):
    """Add the index row for an existing entry file that has none (reconciliation)."""
    rel = args.rel.strip()
    if "/" not in rel or not rel.endswith(".md"):
        raise common.WfError("give the entry path as <category>/<file>.md", 2)
    path = _safe_entry(conf, rel)
    if not os.path.isfile(path):
        raise common.WfError(f"no such entry: {rel}", 2)
    index_text = common.read_text(conf.learnings_index)
    if f"| {rel} |" in index_text or any(len(cells) >= 4 and _unwrap_file_cell(cells[3]) == rel
                                         for _ln, cells, _raw in _parse_rows(conf.learnings_index)):
        print(f"wf learn adopt: {rel} already has an index row")
        return 0
    expected_hash = common.content_hash(index_text)
    text = common.read_text(path)
    title_match = re.search(r"^# (.+)$", text, re.MULTILINE)
    if not title_match:
        raise common.WfError(f"{rel}: no '# <Title>' heading to build a row from", 1)
    title = title_match.group(1).strip()
    if "|" in title:
        raise common.WfError(f"{rel}: entry title contains a pipe; fix the entry first", 1)
    category = _entry_field(text, "Category")
    status = _entry_field(text, "Status")
    date = _entry_field(text, "Date")
    if not date:
        file_date = re.match(r"([0-9]{4}-[0-9]{2}-[0-9]{2})-", os.path.basename(rel))
        date = file_date.group(1) if file_date else ""
    if not valid_date(date):
        raise common.WfError(f"{rel}: no usable **Date:** field or filename date", 1)
    if category not in conf.learn_categories:
        raise common.WfError(f"{rel}: Category field '{category}' is not in the conf", 1)
    if rel.split("/")[0] != category:
        raise common.WfError(f"{rel}: file is in '{rel.split('/')[0]}/' but its Category field says '{category}'", 1)
    if status != "NOTED":
        raise common.WfError(
            f"{rel}: adoption builds a plain NOTED row; status '{status}' needs its index suffix, add the row manually", 1)
    row = f"| {date} | {category} | {title} | {rel} | {status} |"
    rc = common.safe_prepend(conf.meta_dir, conf.learnings_index, row, expected_hash=expected_hash)
    print(f"wf learn adopt: {rel} (entry file unchanged)")
    return rc


def _parse_rows(index_path):
    """Return (lineno, cells, raw_line) for every table data row."""
    rows = []
    seen_header = False
    with open(index_path, encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            if re.fullmatch(r"\|[-: |]+\|", stripped):
                continue
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if not seen_header and [c.lower() for c in cells[:5]] == ["date", "category", "title", "file", "status"]:
                seen_header = True
                continue
            rows.append((lineno, cells, line.rstrip("\n")))
    return rows


def _entry_field(text, name):
    match = re.search(rf"^\*\*{re.escape(name)}:\*\* (.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def _has_section(text, name):
    return bool(re.search(rf"^##\s+{re.escape(name)}\s*$", text, re.MULTILINE))


def cmd_check(conf, args):
    problems = []
    index = conf.learnings_index
    rows = _parse_rows(index)
    prev_date = ""
    seen_files = []
    legacy_count = 0
    for lineno, cells, _line in rows:
        where = f"row {lineno}"
        if len(cells) != 5:
            problems.append(f"{where}: malformed row (expected 5 columns, got {len(cells)})")
            continue
        date, category, title, rel_raw, status_raw = cells
        rel = _unwrap_file_cell(rel_raw)
        if not valid_date(date):
            problems.append(f"{where}: bad date '{date}'")
        else:
            if date < conf.legacy_notes_cutoff:
                legacy_count += 1
            if prev_date and date > prev_date:
                problems.append(f"{where}: {date} is newer than the row above ({prev_date}); newest must be first")
            prev_date = max(prev_date, date)
        if category not in conf.learn_categories:
            problems.append(f"{where}: category '{category}' is not in the conf")
        status = status_raw.split(";", 1)[0].strip()
        if status not in STATUSES:
            problems.append(f"{where}: status '{status_raw}' is not one of {', '.join(STATUSES)}")
        if status == "ACTIVE" and (";" not in status_raw or not status_raw.split(";", 1)[1].strip()):
            problems.append(f"{where}: ACTIVE row has no rule text after 'ACTIVE;'")
        try:
            path = _safe_entry(conf, rel)
        except common.WfError as exc:
            problems.append(f"{where}: {exc}")
            continue
        if not rel.startswith(f"{category}/{date}-{category}-"):
            problems.append(f"{where}: file '{rel}' does not match date and category")
            continue
        if not os.path.isfile(path):
            problems.append(f"{where}: file '{rel}' does not exist")
            continue
        seen_files.append(rel)
        text = common.read_text(path)
        entry_status = _entry_field(text, "Status")
        if entry_status != status:
            problems.append(f"{rel}: index says '{status}', entry says '{entry_status}'")
        entry_category = _entry_field(text, "Category")
        if entry_category != category:
            problems.append(f"{rel}: index says '{category}', entry says '{entry_category}'")
        source = _entry_field(text, "Source")
        if not source:
            problems.append(f"{rel}: Source is empty; cite a developer message, command, file or 'unverified'")
        if status == "ACTIVE":
            if source.lower().startswith("unverified"):
                problems.append(f"{rel}: ACTIVE needs a verified Source, not 'unverified'")
            approvals = re.findall(r"^\*\*Approved:\*\* (.*)$", text.partition("\n---\n")[0], re.MULTILINE)
            if len(approvals) != 1 or not valid_date(approvals[0]):
                problems.append(f"{rel}: ACTIVE needs an **Approved:** <yyyy-mm-dd> line")
        missing = [s for s in SECTIONS if not _has_section(text, s)]
        entry_date = _entry_field(text, "Date") or ""
        if entry_date != date:
            problems.append(f"{rel}: entry date '{entry_date}' differs from '{date}'")
            continue
        legacy = bool(valid_date(entry_date) and entry_date < conf.legacy_notes_cutoff)
        required = [s for s in missing if s != "Notes" or not legacy]
        to_fix = missing if (args.fix and (not legacy or args.include_legacy)) else []
        if to_fix:
            _append_missing_sections(path, to_fix)
            print(f"wf learn check: {rel}: fixed by appending {', '.join(to_fix)}")
        for section in required:
            if section not in to_fix:
                problems.append(f"{rel}: missing section '## {section}'")
    entries = []
    for folder, dirs, files in os.walk(conf.learnings_dir, onerror=lambda e: problems.append(str(e))):
        for name in dirs + files:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, conf.learnings_dir)
            if os.path.islink(path):
                problems.append(f"symlink: {rel}")
            elif name.endswith(".md") and rel not in ("README.md", "index.md"):
                entries.append(rel)
    for rel in sorted(set(entries) - set(seen_files)):
        problems.append(f"orphan entry: {rel} has no index row")
    if len(seen_files) != len(set(seen_files)):
        problems.append("index has duplicate rows")
    if len(rows) != len(entries):
        problems.append(f"index has {len(rows)} rows but {len(entries)} entries exist")
    if legacy_count > 0:
        print(f"wf learn check: {legacy_count} legacy entries dated before {conf.legacy_notes_cutoff} (lenient rules)")
    if problems:
        for problem in problems:
            print(f"wf learn check: {problem}", file=sys.stderr)
        print(f"wf learn check: {len(problems)} problem(s)", file=sys.stderr)
        return 1
    print(f"wf learn check: OK ({len(rows)} rows, {len(entries)} entries)")
    return 0


def _append_missing_sections(path, missing):
    text = common.read_text(path)
    add = "".join(f"\n## {section}\n- None.\n" for section in missing if section in SECTIONS)
    if add:
        with open(path, "a", encoding="utf-8") as handle:
            if not text.endswith("\n"):
                handle.write("\n")
            handle.write(add)


def cmd_digest(conf, args):
    if args.since and not valid_date(args.since):
        raise common.WfError(f"invalid --since {args.since!r}; use YYYY-MM-DD", 2)
    rows = _parse_rows(conf.learnings_index)
    noted = [cells[:5] for _lineno, cells, _line in rows
             if len(cells) >= 5
             and cells[4].split(";", 1)[0].strip() == "NOTED"
             and (not args.since or cells[0] >= args.since)]
    noted.sort(key=lambda cells: cells[0], reverse=True)
    counts = {}
    for cells in noted:
        counts[cells[1]] = counts.get(cells[1], 0) + 1
    listed = noted[:max(args.top, 0)]
    print(f"wf learn digest: {len(noted)} NOTED entries ({', '.join(f'{k}: {v}' for k, v in sorted(counts.items())) or 'none'})")
    for date, category, title, rel_raw, _status in listed:
        rel = _unwrap_file_cell(rel_raw)
        print(f"  {date}  {category:<13} {title}  ({rel})")
    if listed:
        files = " ".join(_unwrap_file_cell(rel_raw) for _d, _c, _t, rel_raw, _s in listed)
        print(f"propose: wf learn approve {files} --approved {today()} --rule \"<one-line rule>\"")
    return 0


def cmd_approve(conf, args):
    if not valid_date(args.approved):
        raise common.WfError(f"invalid --approved {args.approved!r}; use YYYY-MM-DD", 2)
    rule = check_title(args.rule, label="rule")
    pending = []
    for rel in args.files:
        path = _safe_entry(conf, rel)
        if not os.path.isfile(path):
            raise common.WfError(f"no such entry: {rel}", 2)
        text = common.read_text(path)
        status = _entry_field(text, "Status")
        if status == "ACTIVE":
            print(f"wf learn approve: {rel} is already ACTIVE")
            continue
        if status != "NOTED":
            raise common.WfError(f"{rel}: status is '{status}', only NOTED can be approved", 1)
        source = _entry_field(text, "Source")
        if not source or source.lower().startswith("unverified"):
            raise common.WfError(f"{rel}: ACTIVE needs a verified Source, not 'unverified'", 1)
        new_text = re.sub(r"^(\*\*Status:\*\*)\s+NOTED\s*$", r"\1 ACTIVE", text, count=1, flags=re.MULTILINE)
        if new_text == text:
            raise common.WfError(f"{rel}: could not update **Status:** NOTED field", 1)
        if not re.search(r"^\*\*Approved:\*\*", new_text, re.MULTILINE):
            if re.search(r"^\*\*Source:\*\* .+$", new_text, re.MULTILINE):
                new_text = re.sub(r"^(\*\*Source:\*\* .+)$", r"\1\n**Approved:** " + args.approved,
                                  new_text, count=1, flags=re.MULTILINE)
            else:
                new_text = new_text.replace("**Status:** ACTIVE",
                                            "**Status:** ACTIVE\n**Approved:** " + args.approved, 1)
        pending.append((rel, path, text, new_text))

    for rel, path, orig_text, new_text in pending:
        try:
            with common.Lock(conf.meta_dir):
                new_index = _build_approved_index(conf.learnings_index, rel, rule)
                common._atomic_write(path, new_text)
                try:
                    common._atomic_write(conf.learnings_index, new_index)
                except BaseException:
                    common._atomic_write(path, orig_text)
                    raise
        except common.LockError:
            print(
                f"wf: index lock busy; could not approve {rel} (entry and index unchanged); "
                f"retry or update manually:\n| ACTIVE; {rule} |",
                file=sys.stderr,
            )
            return 1
        print(f"wf learn approve: {rel} -> ACTIVE ({args.approved})")
    return 0


def _build_approved_index(index_path, rel, rule):
    raw_lines = common.read_text(index_path).splitlines()
    for i, line in enumerate(raw_lines):
        stripped = line.strip()
        if not stripped.startswith("|") or re.fullmatch(r"\|[-: |]+\|", stripped):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) >= 5 and _unwrap_file_cell(cells[3]) == rel:
            updated = re.sub(r"\|\s*NOTED\s*(?:\|\s*)?$", lambda _m: f"| ACTIVE; {rule} |", line)
            if updated == line:
                raise common.WfError(f"index row for {rel} does not end in '| NOTED |'", 1)
            raw_lines[i] = updated
            return "\n".join(raw_lines) + "\n"
    raise common.WfError(f"no index row for {rel}", 1)
