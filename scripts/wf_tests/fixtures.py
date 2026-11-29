"""Test fixtures: a minimal consumer repository for wf."""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
WF = os.path.join(SCRIPTS, "wf")
WF_PY = sys.executable
CHECK_LEARNINGS = os.path.join(SCRIPTS, "validation", "check-learnings.sh")

CHANGELOG_TYPES = ["added", "changed", "fixed", "improved", "docs", "refactor", "config"]
TROUBLE_CATS = ["build", "environment", "runtime", "security"]
LEARN_CATS = ["code", "communication", "facts", "tooling", "workflow"]

CHANGEDOG_INDEX = "# Changelog Index\n\n| Date | Type | Title | File | Notes |\n|---|---|---|---|---|\n"
TROUBLE_INDEX = "# Troubleshooting Index\n\n| Date | Category | Title | File | Status |\n|---|---|---|---|---|\n"
LEARN_INDEX = "# Agent Learnings Index\n\n| Date | Category | Title | File | Status |\n|---|---|---|---|---|\n"
CONF = ("changelog_types=" + " ".join(CHANGELOG_TYPES) + "\n"
        "troubleshooting_categories=" + " ".join(TROUBLE_CATS) + "\n"
        "learnings_categories=" + " ".join(LEARN_CATS) + "\n"
        "legacy_notes_cutoff=2026-11-29\n")


def build_repo(with_conf=True):
    root = tempfile.mkdtemp(prefix="wf-test-")
    meta = os.path.join(root, "project")
    for type_name in CHANGELOG_TYPES:
        os.makedirs(os.path.join(meta, "changelog", type_name))
    for category in TROUBLE_CATS:
        os.makedirs(os.path.join(meta, "troubleshooting", category))
    for category in LEARN_CATS:
        os.makedirs(os.path.join(meta, "learnings", category))
    with open(os.path.join(meta, "changelog", "index.md"), "w", encoding="utf-8") as handle:
        handle.write(CHANGEDOG_INDEX)
    with open(os.path.join(meta, "troubleshooting", "index.md"), "w", encoding="utf-8") as handle:
        handle.write(TROUBLE_INDEX)
    with open(os.path.join(meta, "learnings", "index.md"), "w", encoding="utf-8") as handle:
        handle.write(LEARN_INDEX)
    with open(os.path.join(meta, "learnings", "README.md"), "w", encoding="utf-8") as handle:
        handle.write("# Agent Learnings\n")
    if with_conf:
        with open(os.path.join(meta, "wf.conf"), "w", encoding="utf-8") as handle:
            handle.write(CONF)
    return root, meta


def cleanup(root):
    shutil.rmtree(root, ignore_errors=True)


def run_wf(root, *args):
    return subprocess.run([sys.executable, WF, "--root", root, *list(args)],
                          capture_output=True, text=True)


def data_rows(index_path):
    with open(index_path, encoding="utf-8") as handle:
        return [line for line in handle if line.startswith("| 20")]


sys.path.insert(0, SCRIPTS)
