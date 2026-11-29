"""`wf log` and `wf trouble`: entry file plus one prepended index row."""
import os
import sys

from . import common
from .common import check_single_line, check_title, slugify, today, valid_date


def _resolve_date(args):
    date = args.date or today()
    if not valid_date(date):
        raise common.WfError(f"invalid date {date!r}; use YYYY-MM-DD", 2)
    return date


def _record_entry(meta_dir, index_path, path, rel, row_key, row, entry, verb):
    def _has_row():
        return common.index_contains(index_path, row_key) or common.index_contains(index_path, f"| {rel} |")

    try:
        with common.Lock(meta_dir):
            file_exists = os.path.exists(path)
            row_exists = _has_row()
            if row_exists:
                print(f"{verb}: already logged: {rel}")
                return 0
            if not file_exists:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                try:
                    with open(path, "x", encoding="utf-8") as handle:
                        handle.write(entry)
                except FileExistsError:
                    file_exists = True
            common._prepend_row_locked(index_path, row)
            if file_exists:
                print(f"{verb}: restored missing index row: {rel}")
            else:
                print(f"{verb}: {rel}")
            return 0
    except common.LockError:
        if _has_row():
            print(f"{verb}: already logged: {rel}")
            return 0
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            try:
                with open(path, "x", encoding="utf-8") as handle:
                    handle.write(entry)
            except FileExistsError:
                pass
        print(f"wf: index lock busy; add this row to {index_path} manually:\n{row}", file=sys.stderr)
        print(f"{verb}: {rel}")
        return 1


def cmd_log(conf, args):
    if args.type not in conf.changelog_types:
        raise common.WfError(
            f"unknown changelog type '{args.type}' (conf lists: {' '.join(conf.changelog_types)})", 2)
    title = check_title(args.title)
    date = _resolve_date(args)
    if args.notes is not None:
        raw_notes = check_single_line(args.notes, label="notes", allow_empty=True, allow_pipe=True)
    else:
        raw_notes = ""
    notes = raw_notes.replace("|", "/").strip() or "Recorded by wf log; replace with the change description."
    slug = slugify(title)
    rel = f"{args.type}/{date}-{args.type}-{slug}.md"
    path = os.path.join(conf.meta_dir, "changelog", rel)
    row_key = f"| {args.type} | {title} |"
    entry = (f"# {title}\n\n"
             f"**Date:** {date}\n"
             f"**Type:** {args.type}\n\n"
             f"{notes}\n")
    row = f"| {date} | {args.type} | {title} | {rel} | {notes} |"
    return _record_entry(conf.meta_dir, conf.changelog_index, path, rel, row_key, row, entry, "wf log")


def cmd_trouble(conf, args):
    if args.category not in conf.trouble_categories:
        raise common.WfError(
            f"unknown troubleshooting category '{args.category}' (conf lists: {' '.join(conf.trouble_categories)})", 2)
    title = check_title(args.title)
    date = _resolve_date(args)
    if args.symptom is not None:
        raw_symptom = check_single_line(args.symptom, label="symptom", allow_empty=True, allow_pipe=True)
    else:
        raw_symptom = ""
    symptom = raw_symptom or "Recorded by wf trouble; describe the symptom."
    slug = slugify(title)
    rel = f"{args.category}/{date}-{args.category}-{slug}.md"
    path = os.path.join(conf.meta_dir, "troubleshooting", rel)
    row_key = f"| {args.category} | {title} |"
    entry = (f"# {title}\n\n"
             f"**Date:** {date}\n"
             f"**Category:** {args.category}\n"
             f"**Status:** OPEN\n\n"
             f"## Symptom\n- {symptom}\n\n"
             f"## Root Cause\n- To be determined.\n\n"
             f"## Fix\n- To be determined.\n\n"
             f"## Verification\n- To be determined.\n\n"
             f"## Notes\n- None.\n")
    row = f"| {date} | {args.category} | {title} | {rel} | OPEN |"
    return _record_entry(conf.meta_dir, conf.trouble_index, path, rel, row_key, row, entry, "wf trouble")
