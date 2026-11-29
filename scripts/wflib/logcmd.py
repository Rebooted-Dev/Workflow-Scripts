"""`wf log` and `wf trouble`: entry file plus one prepended index row."""
import os

from . import common
from .common import check_title, slugify, today, valid_date, write_entry


def _resolve_date(args):
    date = args.date or today()
    if not valid_date(date):
        raise common.WfError(f"invalid date {date!r}; use YYYY-MM-DD", 2)
    return date


def cmd_log(conf, args):
    if args.type not in conf.changelog_types:
        raise common.WfError(
            f"unknown changelog type '{args.type}' (conf lists: {' '.join(conf.changelog_types)})", 2)
    title = check_title(args.title)
    date = _resolve_date(args)
    slug = slugify(title)
    rel = f"{args.type}/{date}-{args.type}-{slug}.md"
    path = os.path.join(conf.meta_dir, "changelog", rel)
    row_key = f"| {args.type} | {title} |"
    if os.path.exists(path) or common.index_contains(conf.changelog_index, row_key):
        print(f"wf log: already logged: {rel}")
        return 0
    notes = (args.notes or "").replace("|", "/").strip() or "Recorded by wf log; replace with the change description."
    entry = (f"# {title}\n\n"
             f"**Date:** {date}\n"
             f"**Type:** {args.type}\n\n"
             f"{notes}\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    write_entry(path, entry)
    row = f"| {date} | {args.type} | {title} | {rel} | {notes} |"
    rc = common.safe_prepend(conf.meta_dir, conf.changelog_index, row)
    print(f"wf log: {rel}")
    return rc


def cmd_trouble(conf, args):
    if args.category not in conf.trouble_categories:
        raise common.WfError(
            f"unknown troubleshooting category '{args.category}' (conf lists: {' '.join(conf.trouble_categories)})", 2)
    title = check_title(args.title)
    date = _resolve_date(args)
    slug = slugify(title)
    rel = f"{args.category}/{date}-{args.category}-{slug}.md"
    path = os.path.join(conf.meta_dir, "troubleshooting", rel)
    row_key = f"| {args.category} | {title} |"
    if os.path.exists(path) or common.index_contains(conf.trouble_index, row_key):
        print(f"wf trouble: already logged: {rel}")
        return 0
    symptom = (args.symptom or "").strip() or "Recorded by wf trouble; describe the symptom."
    entry = (f"# {title}\n\n"
             f"**Date:** {date}\n"
             f"**Category:** {args.category}\n"
             f"**Status:** OPEN\n\n"
             f"## Symptom\n- {symptom}\n\n"
             f"## Root Cause\n- To be determined.\n\n"
             f"## Fix\n- To be determined.\n\n"
             f"## Verification\n- To be determined.\n\n"
             f"## Notes\n- None.\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    write_entry(path, entry)
    row = f"| {date} | {args.category} | {title} | {rel} | OPEN |"
    rc = common.safe_prepend(conf.meta_dir, conf.trouble_index, row)
    print(f"wf trouble: {rel}")
    return rc
