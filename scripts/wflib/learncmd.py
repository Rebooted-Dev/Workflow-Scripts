"""`wf learn` verbs: add, check, digest, approve.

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


def dispatch(conf, args):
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
    for index_path in (conf.changelog_index, conf.trouble_index):
        if common.index_contains(index_path, f"| {title} |"):
            print(f"wf learn add: '{title}' is already recorded in {os.path.relpath(index_path, conf.meta_dir)}; "
                  "link that entry instead of duplicating it (learnings README: what the changelog or "
                  "troubleshooting already records does not belong here)")
            return 0
    date = _resolve_date(args)
    slug = slugify(title)
    rel = f"{args.category}/{date}-{args.category}-{slug}.md"
    path = conf.learnings_entry(rel)
    row_key = f"| {args.category} | {title} |"
    if common.index_contains(conf.learnings_index, row_key) or common.index_contains(conf.learnings_index, f"| {rel} |"):
        print(f"wf learn add: already recorded: {rel}")
        return 0
    if os.path.exists(path):
        print(f"wf learn add: entry file exists without an index row: {rel}; use 'wf learn adopt {rel}'")
        return 0
    source = (args.source or "").strip() or \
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
    write_entry(path, entry)
    row = f"| {date} | {args.category} | {title} | {rel} | NOTED |"
    rc = common.safe_prepend(conf.meta_dir, conf.learnings_index, row)
    print(f"wf learn add: {rel}")
    return rc


def cmd_adopt(conf, args):
    """Add the index row for an existing entry file that has none (reconciliation)."""
    rel = args.rel.strip().strip("/")
    if "/" not in rel or not rel.endswith(".md"):
        raise common.WfError("give the entry path as <category>/<file>.md", 2)
    path = conf.learnings_entry(rel)
    if not os.path.isfile(path):
        raise common.WfError(f"no such entry: {rel}", 2)
    if common.index_contains(conf.learnings_index, f"| {rel} |"):
        print(f"wf learn adopt: {rel} already has an index row")
        return 0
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
    rc = common.safe_prepend(conf.meta_dir, conf.learnings_index, row)
    print(f"wf learn adopt: {rel} (entry file unchanged)")
    return rc


def _parse_rows(index_path):
    """Yield (lineno, [date, category, title, file, status]) for data rows."""
    rows = []
    with open(index_path, encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            if line.startswith("| 20"):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if len(cells) >= 5:
                    rows.append((lineno, cells[:5], line.rstrip("\n")))
    return rows


def _entry_field(text, name):
    match = re.search(rf"^\*\*{re.escape(name)}:\*\* (.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def _entry_sections(text):
    return {name for name in SECTIONS if re.search(rf"^## {re.escape(name)}$", text, re.MULTILINE)}


def cmd_check(conf, args):
    problems = []
    index = conf.learnings_index
    rows = _parse_rows(index)
    prev_date = ""
    seen_files = []
    for lineno, cells, _line in rows:
        date, category, title, rel, status_raw = cells
        where = f"row {lineno}"
        if not valid_date(date):
            problems.append(f"{where}: bad date '{date}'")
        elif prev_date and date > prev_date:
            problems.append(f"{where}: {date} is newer than the row above ({prev_date}); newest must be first")
        prev_date = max(prev_date, date)
        if category not in conf.learn_categories:
            problems.append(f"{where}: category '{category}' is not in the conf")
        status = status_raw.split(";", 1)[0].strip()
        if status not in STATUSES:
            problems.append(f"{where}: status '{status_raw}' is not one of {', '.join(STATUSES)}")
        if status == "ACTIVE" and (";" not in status_raw or not status_raw.split(";", 1)[1].strip()):
            problems.append(f"{where}: ACTIVE row has no rule text after 'ACTIVE;'")
        path = conf.learnings_entry(rel)
        if not os.path.isfile(path):
            problems.append(f"{where}: file '{rel}' does not exist")
            continue
        seen_files.append(rel)
        if rel.split("/")[0] != category:
            problems.append(f"{where}: category '{category}' but file is in '{rel.split('/')[0]}/'")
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
            if not re.search(r"^\*\*Approved:\*\* [0-9]{4}-[0-9]{2}-[0-9]{2}", text, re.MULTILINE):
                problems.append(f"{rel}: ACTIVE needs an **Approved:** <yyyy-mm-dd> line")
        missing = [s for s in SECTIONS if f"## {s}" not in text]
        legacy = bool(valid_date(_entry_field(text, "Date") or "") and
                      _entry_field(text, "Date") < conf.legacy_notes_cutoff)
        required = [s for s in missing if s != "Notes" or not legacy]
        for section in required:
            problems.append(f"{rel}: missing section '## {section}'")
        if args.fix and missing and (not legacy or args.include_legacy):
            _append_missing_sections(path, missing)
            problems.append(f"{rel}: fixed by appending {', '.join(missing)}")
        base = os.path.basename(rel)
        if not re.fullmatch(rf"[0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}}-{re.escape(category)}-[a-z0-9-]+\.md", base):
            problems.append(f"{base}: name must be <yyyy-mm-dd>-{category}-<short-title>.md")
    entries = []
    for category in conf.learn_categories:
        cdir = os.path.join(conf.learnings_dir, category)
        if not os.path.isdir(cdir):
            continue
        for name in os.listdir(cdir):
            if name.endswith(".md"):
                entries.append(f"{category}/{name}")
    for rel in sorted(set(entries) - set(seen_files)):
        problems.append(f"orphan entry: {rel} has no index row")
    if len(seen_files) != len(set(seen_files)):
        problems.append("index has duplicate rows")
    if len(rows) != len(entries):
        problems.append(f"index has {len(rows)} rows but {len(entries)} entries exist")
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
    noted = [cells for _lineno, cells, _line in rows
             if cells[4].split(";", 1)[0].strip() == "NOTED"
             and (not args.since or cells[0] >= args.since)]
    noted.sort(key=lambda cells: cells[0], reverse=True)
    counts = {}
    for cells in noted:
        counts[cells[1]] = counts.get(cells[1], 0) + 1
    listed = noted[:max(args.top, 0)]
    print(f"wf learn digest: {len(noted)} NOTED entries ({', '.join(f'{k}: {v}' for k, v in sorted(counts.items())) or 'none'})")
    for date, category, title, rel, _status in listed:
        print(f"  {date}  {category:<13} {title}  ({rel})")
    if listed:
        files = " ".join(rel for _d, _c, _t, rel, _s in listed)
        print(f"propose: wf learn approve {files} --approved {today()} --rule \"<one-line rule>\"")
    return 0


def cmd_approve(conf, args):
    if not valid_date(args.approved):
        raise common.WfError(f"invalid --approved {args.approved!r}; use YYYY-MM-DD", 2)
    rule = check_title(args.rule)
    for rel in args.files:
        path = conf.learnings_entry(rel)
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
        if source.lower().startswith("unverified"):
            raise common.WfError(f"{rel}: ACTIVE needs a verified Source, not 'unverified'", 1)
        new_text = re.sub(r"^(\*\*Status:\*\*) NOTED$", r"\1 ACTIVE", text, count=1, flags=re.MULTILINE)
        if not re.search(r"^\*\*Approved:\*\*", new_text, re.MULTILINE):
            if re.search(r"^\*\*Source:\*\* .+$", new_text, re.MULTILINE):
                new_text = re.sub(r"^(\*\*Source:\*\* .+)$", r"\1\n**Approved:** " + args.approved,
                                  new_text, count=1, flags=re.MULTILINE)
            else:
                new_text = new_text.replace("**Status:** ACTIVE",
                                            "**Status:** ACTIVE\n**Approved:** " + args.approved, 1)
        common._atomic_write(path, new_text)
        _update_index_status(conf, rel, rule)
        print(f"wf learn approve: {rel} -> ACTIVE ({args.approved})")
    return 0


def _update_index_status(conf, rel, rule):
    index = conf.learnings_index
    with common.Lock(conf.meta_dir):
        lines = common.read_text(index).splitlines()
        for i, line in enumerate(lines):
            if f"| {rel} |" in line:
                lines[i] = re.sub(r"\| NOTED \|$", lambda _m: f"| ACTIVE; {rule} |", line)
                if lines[i] == line:
                    raise common.WfError(f"index row for {rel} does not end in '| NOTED |'", 1)
                break
        else:
            raise common.WfError(f"no index row for {rel}", 1)
        common._atomic_write(index, "\n".join(lines) + "\n")
