"""Shared plumbing for wf: configuration, locking, atomic index writes.

Guarantees (host plan, Design 2):
- one O_EXCL lock file per metadata root; stale after 60 s; 5 attempts;
- index writes read, hash-compare, insert, and replace atomically;
- entry files are created exclusively (no silent overwrite);
- a final lock failure writes the entry, prints the exact row, exits non-zero.
"""
import datetime
import hashlib
import os
import re
import sys
import tempfile
import time
import uuid

CONF_NAME = "wf.conf"
CANONICAL_CHANGELOG_TYPES = ("added", "changed", "fixed", "improved", "docs", "refactor", "config")
DEFAULT_LEGACY_NOTES_CUTOFF = "2026-11-29"
LOCK_STALE_SECONDS = 60.0
LOCK_ATTEMPTS = 5
CAS_ATTEMPTS = 5
TITLE_MAX = 120


class WfError(Exception):
    """User-facing error; `code` is the process exit status."""

    def __init__(self, message, code=1):
        super().__init__(message)
        self.code = code


class LockError(WfError):
    pass


def today():
    return time.strftime("%Y-%m-%d")


def declared_version():
    """Read this checkout's declared version from the VERSION file at the repo root."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "VERSION")
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("version="):
                    return line.strip().split("=", 1)[1]
    except OSError:
        pass
    return "unknown"


def valid_date(text):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text or ""):
        return False
    try:
        datetime.date.fromisoformat(text)
        return True
    except ValueError:
        return False


def check_single_line(text, label="value", max_len=None, allow_empty=False, allow_pipe=False):
    if text is None:
        if allow_empty:
            return ""
        raise WfError(f"{label} must not be empty", 2)
    if "\n" in text or "\r" in text:
        raise WfError(f"{label} must be a single line (no newlines)", 2)
    stripped = text.strip()
    if not stripped:
        if allow_empty:
            return ""
        raise WfError(f"{label} must not be empty", 2)
    if not allow_pipe and "|" in stripped:
        raise WfError(f"{label} must not contain a pipe character (index table cell)", 2)
    if max_len is not None and len(stripped) > max_len:
        raise WfError(f"{label} longer than {max_len} characters", 2)
    return stripped


def check_title(title, label="title"):
    return check_single_line(title, label=label, max_len=TITLE_MAX, allow_empty=False, allow_pipe=False)


def slugify(title, maxlen=60):
    slug = re.sub(r"[^a-z0-9]+", "-", title.strip().lower())
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug[:maxlen].rstrip("-") or "entry"


def conf_candidates(root):
    return [os.path.join(root, CONF_NAME),
            os.path.join(root, "project", CONF_NAME),
            os.path.join(root, "00-project", CONF_NAME)]


def find_root(explicit):
    if explicit:
        if any(os.path.isfile(c) for c in conf_candidates(explicit)):
            return explicit
        raise WfError(f"no {CONF_NAME} under {explicit}; run 'wf init {explicit}'", 2)
    cur = os.getcwd()
    while True:
        if any(os.path.isfile(c) for c in conf_candidates(cur)):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    raise WfError(f"no {CONF_NAME} found upward from {os.getcwd()}; pass --root or run wf init", 2)


def _discover(path, canonical=False):
    if not os.path.isdir(path):
        return []
    names = sorted(n for n in os.listdir(path)
                   if os.path.isdir(os.path.join(path, n)) and re.fullmatch(r"[a-z][a-z0-9-]*", n))
    if canonical:
        return [n for n in names if n in CANONICAL_CHANGELOG_TYPES]
    return names


def _discover_conf_pairs(meta_dir):
    changelog_types = _discover(os.path.join(meta_dir, "changelog"), canonical=True)
    trouble_categories = _discover(os.path.join(meta_dir, "troubleshooting"))
    learn_categories = _discover(os.path.join(meta_dir, "learnings"))
    empty = [
        name for name, vals in (
            ("changelog_types", changelog_types),
            ("troubleshooting_categories", trouble_categories),
            ("learnings_categories", learn_categories),
        ) if not vals
    ]
    if empty:
        raise WfError(f"{meta_dir} has no category directories for: {', '.join(empty)}", 2)
    pairs = [
        ("changelog_types", " ".join(changelog_types)),
        ("troubleshooting_categories", " ".join(trouble_categories)),
        ("learnings_categories", " ".join(learn_categories)),
        ("legacy_notes_cutoff", DEFAULT_LEGACY_NOTES_CUTOFF),
        ("completed_dir", "plans-completed"),
        ("completed_index", "plans-completed/index.md"),
        ("changelog_index", "changelog/index.md"),
        ("troubleshooting_index", "troubleshooting/index.md"),
        ("learnings_index", "learnings/index.md"),
    ]
    if os.path.isfile(os.path.join(meta_dir, "plans", "TODO.md")):
        pairs.append(("todo", "plans/TODO.md"))
    return pairs


def write_conf(meta_dir, force=False):
    """Probe the existing log structure and write <meta>/wf.conf. Never guesses: fails on missing structure."""
    path = os.path.join(meta_dir, CONF_NAME)
    if os.path.isfile(path) and not force:
        raise WfError(f"{path} already exists; pass --upgrade to add missing keys or --force to overwrite", 2)
    pairs = _discover_conf_pairs(meta_dir)
    lines = ["# wf configuration (generated by wf init; edit by hand if needed)"]
    lines.extend(f"{key}={value}" for key, value in pairs)
    _atomic_write(path, "\n".join(lines) + "\n")
    return path


def upgrade_conf(meta_dir):
    """Idempotently add missing keys to <meta>/wf.conf without clobbering existing values."""
    path = os.path.join(meta_dir, CONF_NAME)
    if not os.path.isfile(path):
        return write_conf(meta_dir, force=False), []
    existing_text = read_text(path)
    existing_values = {}
    for line in existing_text.splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and "=" in stripped:
            key, value = stripped.split("=", 1)
            existing_values[key.strip()] = value.strip()
    pairs = _discover_conf_pairs(meta_dir)
    completed_dir_val = existing_values.get("completed_dir") or "plans-completed"
    added = []
    extra_lines = []
    for key, default_val in pairs:
        if key not in existing_values:
            val = os.path.join(completed_dir_val, "index.md") if key == "completed_index" else default_val
            extra_lines.append(f"{key}={val}")
            added.append(key)
    if extra_lines:
        base = existing_text if existing_text.endswith("\n") or not existing_text else existing_text + "\n"
        _atomic_write(path, base + "\n".join(extra_lines) + "\n")
    return path, added


class Conf:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        try:
            self.conf_path = next(c for c in conf_candidates(self.root) if os.path.isfile(c))
        except StopIteration:
            raise WfError(f"no {CONF_NAME} under {self.root}", 2)
        self.meta_dir = os.path.dirname(self.conf_path)
        values = {}
        with open(self.conf_path, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    values[key.strip()] = value.strip()
        self.changelog_types = values.get("changelog_types", "").split()
        self.trouble_categories = values.get("troubleshooting_categories", "").split()
        self.learn_categories = values.get("learnings_categories", "").split()
        self.legacy_notes_cutoff = values.get("legacy_notes_cutoff", DEFAULT_LEGACY_NOTES_CUTOFF)
        self.todo_rel = values.get("todo", "")
        self.completed_dir_rel = values.get("completed_dir") or "plans-completed"
        self.completed_dir = os.path.join(self.meta_dir, self.completed_dir_rel)
        self.completed_index = os.path.join(
            self.meta_dir, values.get("completed_index") or os.path.join(self.completed_dir_rel, "index.md")
        )
        self.changelog_index = os.path.join(
            self.meta_dir, values.get("changelog_index") or os.path.join("changelog", "index.md")
        )
        self.trouble_index = os.path.join(
            self.meta_dir, values.get("troubleshooting_index") or os.path.join("troubleshooting", "index.md")
        )
        self.troubleshooting_index = self.trouble_index
        self.learnings_index = os.path.join(
            self.meta_dir, values.get("learnings_index") or os.path.join("learnings", "index.md")
        )
        self.learnings_dir = os.path.dirname(self.learnings_index)
        if not (self.changelog_types and self.trouble_categories and self.learn_categories):
            raise WfError(f"{CONF_NAME} must list changelog_types, troubleshooting_categories and learnings_categories", 2)
        missing = [p for p in (self.changelog_index, self.trouble_index, self.learnings_index)
                   if not os.path.isfile(p)]
        if missing:
            raise WfError("missing index file(s): " + ", ".join(missing), 2)

    def changelog_dir(self, type_name):
        return os.path.join(self.meta_dir, "changelog", type_name)

    def trouble_dir(self, category):
        return os.path.join(self.meta_dir, "troubleshooting", category)

    def learnings_entry(self, rel):
        return os.path.join(self.learnings_dir, rel)


class Lock:
    """O_EXCL lock file holding pid, timestamp, and unique ownership token; stale locks are stolen safely."""

    def __init__(self, meta_dir):
        self.dir = os.path.join(meta_dir, ".wf")
        os.makedirs(self.dir, exist_ok=True)
        self.path = os.path.join(self.dir, "lock")
        self.token = None

    def _try_reclaim_stale(self):
        try:
            age = time.time() - os.path.getmtime(self.path)
        except FileNotFoundError:
            return True
        if age <= LOCK_STALE_SECONDS:
            return False
        reclaim_path = self.path + ".reclaim"
        try:
            rfd = os.open(reclaim_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(reclaim_path) > LOCK_STALE_SECONDS:
                    os.unlink(reclaim_path)
            except FileNotFoundError:
                pass
            time.sleep(0.02)
            return True
        try:
            os.close(rfd)
            try:
                if time.time() - os.path.getmtime(self.path) > LOCK_STALE_SECONDS:
                    os.unlink(self.path)
            except FileNotFoundError:
                pass
        finally:
            try:
                os.unlink(reclaim_path)
            except FileNotFoundError:
                pass
        return True

    def __enter__(self):
        delay = 0.1
        attempts = 0
        reclaim_attempts = 0
        while attempts < LOCK_ATTEMPTS:
            token = uuid.uuid4().hex
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
                try:
                    with os.fdopen(fd, "w", encoding="utf-8") as handle:
                        handle.write(f"{os.getpid()} {int(time.time())} {token}\n")
                except BaseException:
                    try:
                        os.unlink(self.path)
                    except OSError:
                        pass
                    raise
                self.token = token
                return self
            except FileExistsError:
                if self._try_reclaim_stale():
                    reclaim_attempts += 1
                    if reclaim_attempts > LOCK_ATTEMPTS * 2:
                        raise LockError(f"index lock busy: {self.path}")
                    continue
                attempts += 1
                if attempts >= LOCK_ATTEMPTS:
                    break
                time.sleep(delay)
                delay = min(delay * 2, 0.8)
        raise LockError(f"index lock busy: {self.path}")

    def __exit__(self, *exc):
        if self.token:
            try:
                parts = read_text(self.path).strip().split()
                if len(parts) >= 3 and parts[2] == self.token:
                    os.unlink(self.path)
            except FileNotFoundError:
                pass
            finally:
                self.token = None
        return False


def content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_text(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def index_contains(index_path, needle):
    try:
        return needle in read_text(index_path)
    except FileNotFoundError:
        return False


def _insert_row_after_separator(text, row):
    lines = text.splitlines()
    for i, line in enumerate(lines[:30]):
        if re.fullmatch(r"\|[-: |]+\|", line.strip()):
            lines.insert(i + 1, row)
            return "\n".join(lines) + "\n"
    raise WfError("no table separator row found in first 30 lines; refusing to guess", 2)


def _atomic_write(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=parent, prefix=".wf-tmp-", delete=False
        ) as handle:
            tmp_path = handle.name
            handle.write(text)
        os.replace(tmp_path, path)
    except BaseException:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
        raise


def _prepend_row_locked(index_path, row, expected_hash=None):
    """Insert `row` directly under the table separator while caller already holds `Lock`."""
    note = "index changed while writing"
    for _ in range(CAS_ATTEMPTS):
        text = read_text(index_path)
        digest = content_hash(text)
        if expected_hash is not None and digest != expected_hash:
            raise WfError(f"could not update {index_path} atomically (index changed externally before lock)")
        updated = _insert_row_after_separator(text, row)
        if content_hash(read_text(index_path)) != digest:
            note = "index changed between reads"
            continue
        _atomic_write(index_path, updated)
        return
    raise WfError(f"could not update {index_path} atomically ({note})")


def prepend_row(meta_dir, index_path, row, expected_hash=None):
    """Insert `row` directly under the table separator, under the lock, with hash verification."""
    with Lock(meta_dir):
        _prepend_row_locked(index_path, row, expected_hash=expected_hash)


def write_entry(path, content):
    """Create an entry file exclusively; never overwrite."""
    try:
        with open(path, "x", encoding="utf-8") as handle:
            handle.write(content)
    except FileExistsError:
        raise WfError(f"entry already exists: {path}")
    return path


def safe_prepend(meta_dir, index_path, row, expected_hash=None):
    """prepend_row with the documented fallback: on lock failure, print the row and exit non-zero."""
    try:
        prepend_row(meta_dir, index_path, row, expected_hash=expected_hash)
        return 0
    except LockError:
        print(f"wf: index lock busy; add this row to {index_path} manually:\n{row}", file=sys.stderr)
        return 1
