"""Nightly vault backup (script-only cron job; no model involved).

1. Mirrors Hermes's own settings into C:\\vaults\\_config-backup:
   config.yaml, SOUL.md, memories\\*.md, scripts\\, the skills folder (minus caches, locks and
   usage counters) and a summary of the scheduled jobs. Never copies .env, auth.json, honcho.json
   or anything else on the deny list below.
2. Writes pdf-list.md: every PDF under C:\\vaults (PDFs themselves are kept out of git).
3. Commits whatever changed in C:\\vaults and pushes to GitHub.

Prints one line when it committed something, nothing when there was nothing to back up, and
exits with an error (which Hermes posts as an alert) if anything fails.
Written by Claude, 2026-11-26; hardened 2026-11-27 (waits for Wi-Fi after wake, never hangs on a pop-up).
2026-12-07: also copies waiting skill edits and memory notes into _config-backup\\proposals
(proposal_archive.py), which keeps them after they're approved or rejected.
2026-12-20: while Brian's Browser Ctrl+F patch is installed (Hermes folder on branch
local/browser-ctrl-f), also downloads new Hermes release tags (vX.Y.Z) into the Hermes source
folder: with the patch, Hermes's update check can only offer a release whose tag is already
local (see the browser-ctrl-f-patch skill). Skips itself on the standard build. Adds git data
only; no files change, and a failure never stops the backup.
"""
import datetime as dt
import fnmatch
import glob
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

HERMES = Path(os.environ.get("HERMES_HOME") or Path(os.environ["LOCALAPPDATA"]) / "hermes")
VAULTS = Path(os.environ.get("HERMES_VAULTS_DIR", r"C:\vaults"))
DEST = VAULTS / "_config-backup"

# Never copied, wherever they turn up (matched against file names, case-insensitive).
DENY_FILES = [".env", ".env.*", "auth.json", "auth.lock", "honcho.json", "*.key", "*.pem",
              "*credential*", "*secret*", "*.lock", "*.tmp", "*.pyc"]
# Skipped inside the skills folder (paths relative to it, forward slashes).
SKIP_IN_SKILLS = [".hub/index-cache", ".hub/scan-cache", ".hub/quarantine", ".hub/audit.log",
                  ".locks", ".usage.json", ".curator_state", ".curator_ledger.jsonl"]
SKIP_DIR_NAMES = {"__pycache__", ".venv", "node_modules", ".git"}
JOB_FIELDS = ["id", "name", "schedule", "script", "no_agent", "prompt", "skills", "deliver",
              "workdir", "model", "provider", "reasoning_effort", "enabled", "catch_up"]


def denied(name: str) -> bool:
    low = name.lower()
    return any(fnmatch.fnmatch(low, pat) for pat in DENY_FILES)


def write_if_changed(path: Path, data: bytes) -> None:
    if path.exists() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def mirror_tree(src: Path, dst: Path, skip_rel=()) -> None:
    """Make dst an exact copy of src (minus skipped and denied entries), deleting extras."""
    wanted = set()
    if src.is_dir():
        for root, dirs, files in os.walk(src):
            rel_root = Path(root).relative_to(src).as_posix()
            rel_root = "" if rel_root == "." else rel_root + "/"
            dirs[:] = [d for d in dirs if d not in SKIP_DIR_NAMES
                       and not any((rel_root + d).startswith(s) for s in skip_rel)]
            for f in files:
                rel = rel_root + f
                if denied(f) or any(rel.startswith(s) for s in skip_rel):
                    continue
                wanted.add(rel)
                write_if_changed(dst / rel, (Path(root) / f).read_bytes())
    if dst.is_dir():
        for root, dirs, files in os.walk(dst, topdown=False):
            for f in files:
                rel = (Path(root) / f).relative_to(dst).as_posix()
                if rel not in wanted:
                    (Path(root) / f).unlink()
            for d in dirs:
                p = Path(root) / d
                if p.is_dir() and not any(p.iterdir()):
                    p.rmdir()


def backup_hermes_files() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for name in ("config.yaml", "SOUL.md"):
        src = HERMES / name
        if src.is_file():
            write_if_changed(DEST / name, src.read_bytes())
    mirror_tree(HERMES / "memories", DEST / "memories")
    mirror_tree(HERMES / "scripts", DEST / "scripts")
    mirror_tree(HERMES / "skills", DEST / "skills", SKIP_IN_SKILLS)
    jobs_file = HERMES / "cron" / "jobs.json"
    if jobs_file.is_file():
        raw = json.loads(jobs_file.read_text(encoding="utf-8"))
        jobs = raw.get("jobs", raw) if isinstance(raw, dict) else raw
        stable = [{k: j.get(k) for k in JOB_FIELDS if k in j} for j in jobs]  # no run times: no nightly churn
        write_if_changed(DEST / "cron-jobs.json",
                         (json.dumps(stable, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def write_pdf_list() -> None:
    rows = []
    for root, dirs, files in os.walk(VAULTS):
        dirs[:] = [d for d in dirs if d not in {".git", ".trash", ".obsidian"}]
        for f in files:
            if f.lower().endswith(".pdf"):
                p = Path(root) / f
                rows.append((p.relative_to(VAULTS).as_posix(), p.stat().st_size))
    rows.sort(key=lambda r: r[0].lower())
    lines = ["# PDFs in C:\\vaults", "",
             "PDFs are kept out of git. This list, rewritten by the nightly backup, records which ones exist.", "",
             "| File | Size |", "| --- | --- |"]
    lines += [f"| {path} | {size / 1_048_576:.1f} MB |" for path, size in rows]
    write_if_changed(DEST / "pdf-list.md", ("\n".join(lines) + "\n").encode("utf-8"))


def find_git() -> str:
    found = shutil.which("git")
    if found:
        return found
    bundled = sorted(glob.glob(str(HERMES / "tools" / "git-*" / "cmd" / "git.exe")))
    if bundled:
        return bundled[-1]
    raise RuntimeError("git not found")


def wait_for_network(host: str, minutes: int = 3) -> None:
    """Right after the laptop wakes, Wi-Fi can take a minute to come back; wait instead of failing."""
    deadline = time.monotonic() + minutes * 60
    while True:
        try:
            socket.getaddrinfo(host, 443)
            return
        except OSError:
            if time.monotonic() > deadline:
                raise RuntimeError(f"no internet connection (couldn't reach {host} for {minutes} minutes)")
            time.sleep(10)


def git(*args: str, timeout: int = 300, repo: Path = VAULTS) -> str:
    """Run git in C:\\vaults (or ``repo``) without ever waiting on a pop-up: on a timeout the whole
    process tree (git plus any credential helper it started) is killed, so the job fails loudly."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    proc = subprocess.Popen([find_git(), "-C", str(repo), *args], stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            encoding="utf-8", errors="replace", env=env)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        else:
            proc.kill()
        try:
            proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        raise RuntimeError(f"git {args[0]} gave no answer for {timeout // 60} minutes "
                           "(probably waiting on a sign-in pop-up) and was stopped")
    if proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {(err or out).strip()[:500]}")
    return out


CTRL_F_BRANCH = "local/browser-ctrl-f"


def ctrl_f_patch_installed(src: Path) -> bool:
    """True while the Hermes source folder runs Brian's Browser Ctrl+F patch (its own branch)."""
    if not (src / ".git").exists():
        return False
    return git("branch", "--show-current", timeout=30, repo=src).strip() == CTRL_F_BRANCH


def fetch_hermes_release_tags() -> None:
    """Download new release tags into the Hermes source folder, so Hermes's update check can
    prove a new release isn't installed yet (with Ctrl+F's local commit it can't otherwise tell,
    and offers nothing). Existing tags are never overwritten.

    Only needed while the Ctrl+F patch is installed, so it switches itself off otherwise: on the
    standard build (or right after an update, before the patch is reapplied) Hermes's own check
    works and this does nothing. If the patch is retired for good, this step can be deleted."""
    src = HERMES / "hermes-agent"
    if not ctrl_f_patch_installed(src):
        return
    wait_for_network("github.com")
    git("fetch", "--no-tags", "--quiet", "origin", "refs/tags/v*:refs/tags/v*", timeout=180, repo=src)


def main() -> None:
    try:  # never let the release-tag download break the backup
        fetch_hermes_release_tags()
    except Exception:
        pass
    backup_hermes_files()
    try:  # the proposals archive must never break the backup
        from proposal_archive import archive_pending
        archive_pending(HERMES, DEST / "proposals")
    except Exception:
        pass
    write_pdf_list()
    git("add", "-A")
    changed = [line for line in git("status", "--porcelain").splitlines() if line.strip()]
    if not changed:
        ahead = git("rev-list", "--count", "@{u}..HEAD").strip()
        if ahead != "0":  # an earlier push failed; try again
            wait_for_network("github.com")
            git("push")
            print(f"Backup: pushed {ahead} earlier commit(s) to GitHub.")
        return  # nothing new: stay silent
    git("commit", "-m", f"Nightly backup {dt.date.today().isoformat()}")
    wait_for_network("github.com")
    git("push")
    short = git("rev-parse", "--short", "HEAD").strip()
    print(f"Backup: {len(changed)} file(s) committed and pushed to GitHub ({short}).")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # non-zero exit = Hermes delivers an error alert
        print(f"Backup FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
