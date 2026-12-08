"""Unpack Hermes's approval queues (skill edits and memory notes) into readable text.

Pre-run script for the weekly "Approval queue digest" job. The queue files keep each
edit on one very long line, and Hermes's read_file tool cuts lines past 2,000
characters, so the job's AI reviews this script's output instead. Prints nothing
when nothing is waiting, which tells the scheduler to skip the AI run entirely.
It also says who owns each skill being edited (built-in, catalog-installed or Brian's
own) and appends Brian's rule files, so the AI can check whether a proposed lesson is
already covered. Read-only: it never approves, rejects or changes anything.
(Written by Claude, 2026-12-07.)
"""

import ast
import json
import os
import sys
from datetime import datetime
from pathlib import Path

HERMES_HOME = Path(os.environ.get("HERMES_HOME") or Path(__file__).resolve().parent.parent)
VAULTS = Path(os.environ.get("HERMES_VAULTS") or "C:/vaults")
MAX_FIELD = 12000  # characters shown per text field; anything longer is cut with a note
MAX_RULE_FILE = 40000
WRAP = 1500        # break very long single lines so nothing downstream cuts them
ORIGINS = {"background_review": "the after-chat self-review", "assistant_tool": "a chat"}


def _payload(raw):
    """The queue stores each edit as JSON or as a Python-style literal string."""
    if not isinstance(raw, str):
        return raw
    for parse in (json.loads, ast.literal_eval):
        try:
            return parse(raw)
        except Exception:
            pass
    return raw


def _text(value, limit=MAX_FIELD):
    s = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
    s = s.replace("```", "'''")  # the scheduler wraps this output in a ``` block
    note = ""
    if len(s) > limit:
        note = f"\n    [... {len(s) - limit:,} more characters not shown ...]"
        s = s[:limit]
    lines = []
    for line in s.splitlines() or [""]:
        while len(line) > WRAP:
            lines.append(line[:WRAP])
            line = line[WRAP:]
        lines.append(line)
    return "\n".join("    " + line for line in lines) + note


def _owners():
    """Skill names that ship with Hermes, and those installed from Nous's catalog."""
    built_in, catalog = set(), set()
    try:
        for line in (HERMES_HOME / "skills" / ".bundled_manifest").read_text(encoding="utf-8").splitlines():
            if ":" in line:
                built_in.add(line.split(":", 1)[0].strip())
    except OSError:
        pass
    try:
        lock = json.loads((HERMES_HOME / "skills" / ".hub" / "lock.json").read_text(encoding="utf-8"))
        catalog.update((lock.get("installed") or {}).keys())
    except (OSError, ValueError, AttributeError):
        pass
    return built_in, catalog


def _ownership(name, owners):
    built_in, catalog = owners
    if name in built_in:
        return "built-in (ships with Hermes); editing it stops Nous's updates to it"
    if name in catalog:
        return "installed from Nous's skill catalog; editing it stops catalog updates to it"
    if any((HERMES_HOME / "skills").glob(f"*/{name}/SKILL.md")):
        return "Brian's own skill"
    return "no installed skill has this name: the edit would create a new skill"


def _rule_files():
    """SOUL.md, the top-level vault rules, and each vault's AGENTS.md and SCHEMA.md."""
    files = [HERMES_HOME / "SOUL.md", VAULTS / "AGENTS.md"]
    try:
        for vault in sorted(d for d in VAULTS.iterdir() if (d / "SCHEMA.md").is_file()):
            files += [vault / "AGENTS.md", vault / "SCHEMA.md"]
    except OSError:
        pass
    out = ["== Brian's rule files, for checking whether a proposed lesson is already covered"]
    for f in files:
        try:
            out.append(f"-- {f}\n{_text(f.read_text(encoding='utf-8-sig'), MAX_RULE_FILE)}")
        except OSError:
            out.append(f"-- {f}: not found")
    return "\n\n".join(out)


def _describe(kind, path, owners):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return f"== {kind} item {path.stem}: could not be read ({exc})"
    created = data.get("created_at")
    try:
        created = datetime.fromtimestamp(float(created)).strftime("%Y-%m-%d %H:%M")
    except (TypeError, ValueError):
        pass
    out = [f"== {'skill edit' if kind == 'skills' else 'memory note'} {data.get('id', path.stem)}",
           f"summary: {data.get('summary')}",
           f"from: {ORIGINS.get(data.get('origin'), data.get('origin'))}",
           f"created: {created}"]
    payload = _payload(data.get("payload"))
    ops = payload.get("operations") if isinstance(payload, dict) else None
    if not isinstance(ops, list):
        ops = [payload]
    if kind == "skills":
        names = sorted({op.get("name") for op in ops if isinstance(op, dict) and op.get("name")})
        out += [f"skill {n}: {_ownership(n, owners)}" for n in names]
    for n, op in enumerate(ops, 1):
        if not isinstance(op, dict):
            out.append(f"-- change {n}:\n{_text(op)}")
            continue
        target = op.get("file_path") or ("SKILL.md" if kind == "skills" and op.get("name") else "")
        where = " ".join(str(x) for x in (op.get("name"), target) if x)
        out.append(f"-- change {n}: {op.get('action', '?')} {where}".rstrip())
        for key, value in op.items():
            if key not in ("action", "name", "file_path"):
                out.append(f"  {key}:\n{_text(value)}")
    return "\n".join(out)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Hermes reads it as UTF-8
    except AttributeError:
        pass
    items, owners = [], _owners()
    for kind in ("skills", "memory"):
        try:
            files = sorted(f for f in (HERMES_HOME / "pending" / kind).glob("*.json")
                           if not f.name.startswith("."))
        except OSError:
            files = []
        items += [_describe(kind, f, owners) for f in files]
    if items:
        print(f"{len(items)} item(s) waiting for approval, unpacked in full.\n")
        print("\n\n".join(items))
        print("\n\n" + _rule_files())


if __name__ == "__main__":
    main()
