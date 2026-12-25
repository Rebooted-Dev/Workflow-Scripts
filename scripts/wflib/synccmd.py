"""wf sync: symlink-safe Workflow-Scripts synchronization."""

import os
import subprocess
import sys

from .common import WfError

WORKFLOWS_DIR_NAME = "Workflow-Scripts"
PRUNE_DIRS = {".git", "node_modules", "build", "dist", "backup", "backups"}
VALID_REMOTES = {
    "https://github.com/Rebooted-Dev/Workflow-Scripts",
    "https://github.com/Rebooted-Dev/Workflow-Scripts.git",
    "git@github.com:Rebooted-Dev/Workflow-Scripts",
    "git@github.com:Rebooted-Dev/Workflow-Scripts.git",
}


def _run_git(repo_dir, args):
    return subprocess.run(
        ["git", "-C", repo_dir, *args],
        text=True,
        capture_output=True,
        check=False,
    )


def _is_valid_remote(remote_url):
    if os.environ.get("WF_SYNC_ALLOW_ANY_REMOTE") == "1":
        return bool(remote_url)
    return remote_url in VALID_REMOTES


def _script_repo_root():
    return os.path.realpath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _default_branch():
    env_branch = os.environ.get("WORKFLOWS_BRANCH", "").strip()
    if env_branch:
        return env_branch
    proc = _run_git(_script_repo_root(), ["rev-parse", "--abbrev-ref", "HEAD"])
    branch = proc.stdout.strip() if proc.returncode == 0 else ""
    if branch and branch != "HEAD":
        return branch
    return "main"


def _discover_auto(base_dir, max_depth=3):
    base_real = os.path.abspath(base_dir)
    if not os.path.isdir(base_real):
        raise WfError(f"base directory does not exist: {base_dir}", 2)
    found = []
    base_depth = base_real.rstrip(os.sep).count(os.sep)
    for root, dirs, _files in os.walk(base_real, followlinks=False):
        depth = root.rstrip(os.sep).count(os.sep) - base_depth
        if WORKFLOWS_DIR_NAME in dirs:
            found.append(os.path.join(root, WORKFLOWS_DIR_NAME))
        if depth >= max_depth:
            dirs[:] = []
            continue
        dirs[:] = [d for d in sorted(dirs) if d not in PRUNE_DIRS and d != WORKFLOWS_DIR_NAME]
    return found


def _resolve_targets(args):
    candidates = []
    if args.targets:
        for t in args.targets:
            abs_t = os.path.abspath(t)
            if os.path.basename(abs_t) == WORKFLOWS_DIR_NAME or os.path.exists(os.path.join(abs_t, "scripts", "wf")):
                candidates.append(abs_t)
            else:
                candidates.append(os.path.join(abs_t, WORKFLOWS_DIR_NAME))
    elif args.auto:
        base_dir = args.base_dir or os.environ.get("WORKFLOW_SYNC_BASE_DIR") or os.getcwd()
        candidates = _discover_auto(base_dir, max_depth=int(os.environ.get("WORKFLOW_SYNC_MAX_DEPTH", "3")))
    elif args.projects or os.environ.get("WORKFLOW_SYNC_PROJECTS"):
        raw = args.projects or os.environ.get("WORKFLOW_SYNC_PROJECTS", "")
        for p in raw.split(":"):
            if p.strip():
                candidates.append(os.path.join(os.path.abspath(p.strip()), WORKFLOWS_DIR_NAME))
    else:
        base = os.path.abspath(args.root or os.getcwd())
        cur = base
        while True:
            ws = os.path.join(cur, WORKFLOWS_DIR_NAME)
            if os.path.exists(ws) or os.path.islink(ws):
                candidates.append(ws)
                break
            if os.path.isfile(os.path.join(cur, "scripts", "wf")):
                candidates.append(cur)
                break
            parent = os.path.dirname(cur)
            if parent == cur:
                raise WfError(f"no {WORKFLOWS_DIR_NAME} found from {base}; pass --target, --projects, or --auto", 2)
            cur = parent

    grouped = []
    seen = {}
    for ws_path in candidates:
        if os.path.islink(ws_path) and not os.path.exists(ws_path):
            raise WfError(f"broken {WORKFLOWS_DIR_NAME} symlink: {ws_path}", 2)
        if not os.path.isdir(ws_path):
            raise WfError(f"{WORKFLOWS_DIR_NAME} directory not found: {ws_path}", 2)
        real_path = os.path.realpath(ws_path)
        label = os.path.basename(os.path.dirname(os.path.abspath(ws_path))) or ws_path
        if real_path not in seen:
            entry = {"real_path": real_path, "consumers": [], "raw_paths": []}
            seen[real_path] = entry
            grouped.append(entry)
        seen[real_path]["consumers"].append(label)
        seen[real_path]["raw_paths"].append(ws_path)
    return grouped


def cmd_sync(args):
    targets = _resolve_targets(args)
    if not targets:
        print("wf sync: no Workflow-Scripts checkouts found")
        return 0
    branch = args.branch or _default_branch()
    failures = 0
    for item in targets:
        real_path = item["real_path"]
        consumers = ", ".join(item["consumers"])
        root = _run_git(real_path, ["rev-parse", "--show-toplevel", "--show-prefix"])
        # At the physical checkout root Git prints the top-level and an empty prefix.
        if root.returncode != 0 or root.stdout != f"{real_path}\n\n":
            print(f"FAIL  {real_path} ({consumers}): not its own git repository root", file=sys.stderr)
            failures += 1
            continue
        remote_proc = _run_git(real_path, ["remote", "get-url", "origin"])
        remote_url = remote_proc.stdout.strip() if remote_proc.returncode == 0 else ""
        if not _is_valid_remote(remote_url):
            print(f"FAIL  {real_path} ({consumers}): unexpected origin remote {remote_url!r}", file=sys.stderr)
            failures += 1
            continue

        target_ref = f"origin/{branch}"
        if args.dry_run and not args.status:
            print(f"DRY-RUN  {real_path} (consumers: {consumers}) -> would fetch origin and pull --ff-only {target_ref}")
            continue

        fetch_proc = _run_git(real_path, ["fetch", "origin", "--quiet"])
        if fetch_proc.returncode != 0:
            print(f"FAIL  {real_path} ({consumers}): fetch origin failed: {fetch_proc.stderr.strip()}", file=sys.stderr)
            failures += 1
            continue

        ref_proc = _run_git(real_path, ["rev-parse", "--verify", target_ref])
        if ref_proc.returncode != 0:
            print(f"FAIL  {real_path} ({consumers}): remote branch not found: {target_ref}", file=sys.stderr)
            failures += 1
            continue

        local_sha = _run_git(real_path, ["rev-parse", "HEAD"]).stdout.strip()
        remote_sha = ref_proc.stdout.strip()
        base_sha = _run_git(real_path, ["merge-base", "HEAD", target_ref]).stdout.strip()

        if local_sha == remote_sha:
            print(f"UP-TO-DATE  {real_path} ({branch}; consumers: {consumers})")
            continue
        if local_sha == base_sha:
            behind = _run_git(real_path, ["rev-list", "--count", f"HEAD..{target_ref}"]).stdout.strip()
            if args.status:
                print(f"BEHIND  {real_path} ({branch} by {behind}; consumers: {consumers})")
                continue
            dirty = _run_git(real_path, ["status", "--porcelain"]).stdout.strip()
            if dirty:
                print(f"FAIL  {real_path} ({consumers}): uncommitted changes prevent pull", file=sys.stderr)
                failures += 1
                continue
            cur_branch = _run_git(real_path, ["rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip()
            if cur_branch != branch:
                sw = _run_git(real_path, ["checkout", branch])
                if sw.returncode != 0:
                    print(f"FAIL  {real_path} ({consumers}): cannot checkout {branch}: {sw.stderr.strip()}", file=sys.stderr)
                    failures += 1
                    continue
            pull_proc = _run_git(real_path, ["pull", "--ff-only", "origin", branch])
            if pull_proc.returncode != 0:
                print(f"FAIL  {real_path} ({consumers}): pull --ff-only failed: {pull_proc.stderr.strip()}", file=sys.stderr)
                failures += 1
                continue
            print(f"UPDATED  {real_path} ({branch}, +{behind} commit(s); consumers: {consumers})")
        elif remote_sha == base_sha:
            ahead = _run_git(real_path, ["rev-list", "--count", f"{target_ref}..HEAD"]).stdout.strip()
            print(f"AHEAD  {real_path} ({branch} by {ahead}; consumers: {consumers})")
        else:
            print(f"DIVERGED  {real_path} ({branch}; consumers: {consumers})", file=sys.stderr)
            if not args.status:
                failures += 1

    return 1 if failures else 0
