"""Opt-in sync of Ascend's nested private data repository."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys


class SyncError(Exception):
    pass


CONFLICT = "Both devices have changes. Keep both copies and reconcile data/ manually. See README."
SETUP = "Sync isn't configured. Follow Private sync in README.md."
FILES = {"progress.json", "reviews.json", "solves.json", "notes.json", "practice.json",
         "LEARNER.md", "drafts.json"}


def run(root, *args, allowed=(0,)):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", GH_PROMPT_DISABLED="1")
    try:
        result = subprocess.run(args, cwd=root, env=env, stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=30,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except (OSError, subprocess.TimeoutExpired):
        raise SyncError("Check Git, GitHub CLI and your connection. Try Sync again.") from None
    if result.returncode not in allowed:
        raise SyncError("Sync stopped. Check connectivity, gh auth status and Git settings. See README.")
    return result.stdout.decode("utf-8").rstrip("\r\n")


def remote_id(root, url):
    match = re.fullmatch(r"https://github\.com/([a-zA-Z0-9-]+/ascend-data)\.git", url)
    if not match:
        raise SyncError(SETUP)
    name = match[1]
    repo = json.loads(run(root, "gh", "api", "--hostname", "github.com", "repos/" + name))
    if (repo["full_name"] != name or repo["private"] is not True
            or repo["visibility"] != "private" or not repo["permissions"]["push"]):
        raise SyncError("Sync requires a private ascend-data repository with write access.")
    return str(repo["id"])


def linked(path):
    return path.is_symlink() or path.is_junction()


def setup(root, owner):
    url = f"https://github.com/{owner}/ascend-data.git"
    if linked(root) or any(linked(p) or not (p.name == "README.md" or
            (p.name == "solutions" and p.is_dir() and not any(p.iterdir()))) for p in root.iterdir()):
        raise SyncError("Setup needs a fresh data/ folder. Preserve existing work and use a fresh app clone.")
    identity = remote_id(root, url)
    run(root, "git", "init", "-b", "main")
    run(root, "git", "config", "--local", "ascend.repoId", identity)
    run(root, "git", "config", "--local", "core.autocrlf", "false")
    run(root, "git", "remote", "add", "origin", url)
    with (root / ".git/info/exclude").open("a", encoding="utf8") as f:
        f.write("\n/README.md\n")
    sync(root, pull_only=True)


def check_paths(paths):
    for path in paths:
        if path not in FILES and not re.fullmatch(r"(solutions|retries)/[A-Za-z0-9_]+\.py", path):
            raise SyncError("Unexpected files in data/. Review git -C data status before syncing.")


def validate_drafts(items):
    if not isinstance(items, dict):
        raise SyncError("Invalid draft data.")
    for key, value in items.items():
        if (key != "activeDraft" and not re.fullmatch(r"(draft|attempt|retry|assisted):\w+", key)
                or value is not None and not isinstance(value, str)):
            raise SyncError("Invalid draft entry.")
    return items


def sync(folder, changes=None, *, pull_only=False, first=False):
    root = Path(folder)
    meta = root / ".git"
    if linked(root) or linked(meta) or not meta.is_dir():
        raise SyncError(SETUP)

    def git(*args, **kw):
        return run(root, "git", *args, **kw)

    if (Path(git("rev-parse", "--show-toplevel")).resolve() != root.resolve()
            or git("symbolic-ref", "HEAD") != "refs/heads/main"):
        raise SyncError(SETUP)
    url = git("remote", "get-url", "--all", "origin")
    if (git("remote", "get-url", "--push", "--all", "origin") != url
            or remote_id(root, url) != git("config", "--local", "ascend.repoId")):
        raise SyncError("Private repository settings changed. Check data/ before syncing.")

    for p in root.iterdir():
        if linked(p) or (p.name in ("solutions", "retries") and any(linked(q) for q in p.iterdir())):
            raise SyncError("Remove links from data/ before syncing.")
    if git("diff", "--cached", "--name-only") or git("ls-files", "--deleted"):
        raise SyncError("Review staged or deleted practice files before syncing.")
    tracked = git("ls-files", "-z").split("\0")[:-1]
    new = git("ls-files", "--others", "--exclude-standard", "-z").split("\0")[:-1]
    check_paths(tracked + new)
    changed = new + git("ls-files", "--modified", "-z").split("\0")[:-1]
    changes = validate_drafts({} if changes is None else changes)
    head = git("rev-parse", "--verify", "HEAD", allowed=(0, 128))
    git("fetch", "--no-tags", "origin", "refs/heads/main")
    upstream = git("rev-parse", "FETCH_HEAD")
    if head != upstream:
        for entry in git("ls-tree", "-rz", upstream).split("\0")[:-1]:
            info, name = entry.split("\t", 1)
            if not info.startswith("100644 blob "):
                raise SyncError("Unexpected file type in private repository.")
            check_paths([name])
        base = git("merge-base", head, upstream, allowed=(0, 1)) if head else ""
        if base != upstream:
            if base != head or changed or changes:
                raise SyncError(CONFLICT)
            git("merge", "--ff-only", upstream)
            head = upstream

    path = root / "drafts.json"
    drafts = validate_drafts(json.loads(path.read_text(encoding="utf8"))) if path.exists() else {}
    if pull_only:
        return drafts
    if first and any(k in drafts and drafts[k] != v for k, v in changes.items()):
        raise SyncError("This browser has different drafts. Preserve both copies before reconciling.")
    if changes and any(drafts.get(k) != v for k, v in changes.items()):
        drafts.update(changes)
        temp = meta / "drafts.tmp"
        temp.write_text(json.dumps(drafts, sort_keys=True, indent=1), encoding="utf8")
        temp.replace(path)
        changed.append(path.name)
    if changed:
        # Path-limited commit leaves no staged snapshot if identity or signing fails.
        if new or path.name in changed:
            git("add", "--intent-to-add", "--", *sorted(set(changed)))
        if git("diff", "--name-only"):
            git("commit", "-m", "chore: save practice progress", "--", *sorted(set(changed)))
        head = git("rev-parse", "HEAD")
    if head != upstream:
        git("push", "--no-follow-tags", "origin", "HEAD:refs/heads/main")
    return drafts


if __name__ == "__main__":
    data = Path(__file__).resolve().parent / "data"
    try:
        if len(sys.argv) == 3 and sys.argv[1] == "setup":
            setup(data, sys.argv[2])
        elif sys.argv[1:] == ["pull"]:
            sync(data, pull_only=True)
        else:
            sys.exit("Usage: practice_sync.py setup OWNER | pull")
    except (SyncError, OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
    print("Private practice data ready. Click Sync in Ascend to refresh browser drafts.")
