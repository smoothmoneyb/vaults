"""Find changes to Brian's Hermes setup since the setup page was last brought up to date.

Pre-run script for the nightly "Setup page check" job. It records the facts the setup page
(C:\vaults\ai\entities\my-second-brain-architecture.md) depends on: the Hermes version, which
model each helper job really uses (defaults included), approval and Discord settings, skills,
plugins, scheduled jobs, the scripts folder and the rule files. Then it compares them with the
state recorded last time.

Nothing changed: it prints nothing, so the scheduler skips the AI run and nothing is posted.
Something changed: it prints a plain "was X, now Y" list, with line-by-line differences for
text files, and the job's AI updates the setup page from it.

The recorded state only moves forward after a run that finished. If the AI step fails, the
same changes are reported again the next night.

Never opens .env, auth.json or honcho.json, and records only setting names and chosen values,
never keys or tokens. It changes nothing except its own files in <Hermes home>\setup-check\.
(Written by Claude, 2026-12-08, after the setup page missed changes made outside Hermes:
in Settings, from the command line, through approvals or by Claude.)
"""

import difflib
import hashlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path

HERMES_HOME = Path(os.environ.get("HERMES_HOME") or Path(__file__).resolve().parent.parent)
VAULTS = Path(os.environ.get("HERMES_VAULTS") or "C:/vaults")
STATE = Path(os.environ.get("SETUP_CHECK_STATE") or HERMES_HOME / "setup-check")  # override is for testing
BASELINE = STATE / "baseline.json"    # what the setup page was last brought up to date with
CANDIDATE = STATE / "candidate.json"  # what the last report described, until its run finishes
SCRIPT_NAME = Path(__file__).name
FINISHED = {"ok", "delivery_failed"}  # the AI step ran; only the post to Discord may have failed
MAX_DIFF_LINES = 80
MAX_LINE = 400
MAX_OUTPUT = 40000

# Plain names for the helper-model slots (config.yaml "auxiliary" entries).
AUX_NAMES = {
    "background_review": "after-chat self-review",
    "review": "/review command's reviewer",
    "approval": "smart-approval checker",
    "compression": "conversation compression",
    "vision": "image reading",
    "title_generation": "chat titles",
    "mcp": "MCP helper",
    "curator": "skill curator",
    "voice_chat": "voice chat",
    "kanban_decomposer": "kanban task splitter",
    "web_extract": "web page reading",
    "session_search": "past-chat search",
}
ALWAYS_AUX = ("background_review", "review", "approval")  # shown even when left on defaults


# ---------- reading ----------

def _read(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return None


def _get(data, *keys, default=None):
    for key in keys:
        if not isinstance(data, dict) or key not in data:
            return default
        data = data[key]
    return data


def _config():
    import hermes_yaml as yaml  # use Hermes's installed YAML reader
    text = _read(HERMES_HOME / "config.yaml")
    data = yaml.safe_load(text) if text else {}
    return data if isinstance(data, dict) else {}


def _hermes_version():
    for stamp in (HERMES_HOME / "hermes-agent" / "install-stamp.json",):
        try:
            data = json.loads(stamp.read_text(encoding="utf-8-sig"))
            return str(data.get("displayVersion") or data.get("baseVersion") or "unknown")
        except (OSError, ValueError, AttributeError):
            pass
    return "unknown"


def _route(block):
    """'provider / model' for a helper slot, or None when it is left on Hermes's default."""
    if not isinstance(block, dict):
        block = {}
    provider = str(block.get("provider") or "").strip()
    model = str(block.get("model") or "").strip()
    if provider in ("", "auto", "main") and not model:
        return None
    return " / ".join(part for part in (provider, model) if part)


def _settings(cfg):
    facts = {"Hermes version": _hermes_version()}
    facts["Main model"] = " / ".join(
        str(x) for x in (_get(cfg, "model", "provider"), _get(cfg, "model", "default")) if x) or "not set"
    facts["Main model reasoning effort"] = str(_get(cfg, "agent", "reasoning_effort", default="default"))
    fallbacks = cfg.get("fallback_providers") or []
    facts["Fallback models"] = ", ".join(
        f"{e.get('provider')} / {e.get('model')}" for e in fallbacks if isinstance(e, dict)) or "none"

    aux = cfg.get("auxiliary") if isinstance(cfg.get("auxiliary"), dict) else {}
    for key in sorted({k for k, v in aux.items() if isinstance(v, dict)} | set(ALWAYS_AUX)):
        block = aux.get(key) if isinstance(aux.get(key), dict) else {}
        route = _route(block)
        if route is None:
            route = "main model (default)" if key == "background_review" else "Hermes's default routing (auto)"
        if block.get("reasoning_effort"):
            route += f", effort {block['reasoning_effort']}"
        if key == "background_review" and block.get("enabled") is False:
            route = "off"
        facts[f"Helper model: {AUX_NAMES.get(key, key)} (auxiliary.{key})"] = route

    facts["Command approvals (approvals.mode)"] = str(_get(cfg, "approvals", "mode", default="smart (default)"))
    facts["Risky commands in scheduled jobs (approvals.cron_mode)"] = str(
        _get(cfg, "approvals", "cron_mode", default="deny (default)"))
    facts["Skill edits wait for approval (skills.write_approval)"] = str(
        _get(cfg, "skills", "write_approval", default="default"))
    facts["Memory notes wait for approval (memory.write_approval)"] = str(
        _get(cfg, "memory", "write_approval", default="default"))
    facts["Memory provider (memory.provider)"] = str(_get(cfg, "memory", "provider", default="built-in (default)"))
    facts["Time zone"] = str(cfg.get("timezone") or "not set")
    facts["Web search (web.search_backend)"] = str(_get(cfg, "web", "search_backend", default="default"))
    facts["Web page reading (web.extract_backend)"] = str(_get(cfg, "web", "extract_backend", default="default"))
    platforms = cfg.get("platforms") if isinstance(cfg.get("platforms"), dict) else {}
    facts["Messaging platforms switched on"] = ", ".join(
        sorted(k for k, v in platforms.items() if isinstance(v, dict) and v.get("enabled"))) or "none"
    facts["Discord home channel"] = str(_get(cfg, "platforms", "discord", "home_channel", "name", default="not set"))
    facts["Discord channels that answer without an @mention"] = str(
        _get(cfg, "discord", "free_response_channels", default="none"))
    webapp = cfg.get("webapp") if isinstance(cfg.get("webapp"), dict) else {}
    facts["Webapp"] = ("on" if webapp.get("enabled") else "off") + (
        f", {webapp['public_url']}" if webapp.get("enabled") and webapp.get("public_url") else "")
    mcp = cfg.get("mcp_servers")
    facts["MCP servers"] = ", ".join(sorted(map(str, mcp))) if isinstance(mcp, dict) and mcp else "none"
    enabled = _get(cfg, "plugins", "enabled", default=[]) or []
    facts["Hermes plugins switched on (plugins.enabled)"] = ", ".join(map(str, enabled)) or "none"
    return facts


def _texts(cfg, jobs):
    """Text whose exact wording matters: rule files, channel prompts, job prompts, scripts."""
    texts = {}
    texts["Rule file: Hermes folder/SOUL.md"] = _read(HERMES_HOME / "SOUL.md")
    texts["Rule file: C:/vaults/AGENTS.md"] = _read(VAULTS / "AGENTS.md")
    try:
        folders = sorted(d for d in VAULTS.iterdir() if d.is_dir() and not d.name.startswith((".", "_")))
    except OSError:
        folders = []
    for folder in folders:
        for name in ("AGENTS.md", "SCHEMA.md"):
            text = _read(folder / name)
            if text is not None:
                texts[f"Rule file: C:/vaults/{folder.name}/{name}"] = text
    prompts = _get(cfg, "discord", "channel_prompts", default={}) or {}
    if isinstance(prompts, dict):
        for channel, prompt in prompts.items():
            texts[f"Discord channel prompt for channel {channel}"] = str(prompt)
    for job in jobs.values():
        texts[f"Prompt of scheduled job \"{job['name']}\""] = job.pop("_prompt", "")
    try:
        scripts = sorted(p for p in (HERMES_HOME / "scripts").glob("*.py") if ".bak" not in p.name)
    except OSError:
        scripts = []
    for script in scripts:
        texts[f"Script: Hermes folder/scripts/{script.name}"] = _read(script)
    return {k: v for k, v in texts.items() if v is not None}


def _jobs():
    try:
        data = json.loads((HERMES_HOME / "cron" / "jobs.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}, None
    entries = data.get("jobs", []) if isinstance(data, dict) else data
    jobs, own = {}, None
    for job in entries or []:
        if not isinstance(job, dict):
            continue
        if Path(str(job.get("script") or "").replace("\\", "/")).name == SCRIPT_NAME:
            own = job
        schedule = job.get("schedule")
        if isinstance(schedule, dict):
            schedule = schedule.get("expr") or schedule.get("display") or json.dumps(schedule, sort_keys=True)
        jobs[str(job.get("id") or job.get("name"))] = {
            "name": str(job.get("name") or job.get("id")),
            "schedule": str(schedule),
            "switched on": str(job.get("enabled", True)),
            "posts to": str(job.get("deliver") or "default"),
            "pre-run script": str(job.get("script") or "none"),
            "script only (no AI)": str(bool(job.get("no_agent"))),
            "model pin": " / ".join(str(x) for x in (job.get("provider"), job.get("model")) if x) or "none",
            "working folder": str(job.get("workdir") or "none"),
            "tools": ", ".join(map(str, job.get("enabled_toolsets") or [])) or "all (default)",
            "skills": ", ".join(map(str, job.get("skills") or [])) or "none",
            "_prompt": str(job.get("prompt") or ""),
        }
    return jobs, own


def _skill_owners():
    built_in, catalog = set(), set()
    text = _read(HERMES_HOME / "skills" / ".bundled_manifest") or ""
    built_in.update(line.split(":", 1)[0].strip() for line in text.splitlines() if ":" in line)
    try:
        lock = json.loads((HERMES_HOME / "skills" / ".hub" / "lock.json").read_text(encoding="utf-8-sig"))
        catalog.update((lock.get("installed") or {}).keys())
    except (OSError, ValueError, AttributeError):
        pass
    return built_in, catalog


def _tree_hash(folder, recursive=True):
    digest = hashlib.sha256()
    files = folder.rglob("*") if recursive else folder.glob("*")
    # Sort by the forward-slash path text, so the order (and the hash) is the same on any system.
    for path in sorted((p for p in files if p.is_file()), key=lambda p: p.relative_to(folder).as_posix()):
        rel = path.relative_to(folder)
        if any(part.startswith(".") or part == "__pycache__" for part in rel.parts) or path.suffix == ".pyc":
            continue
        digest.update(rel.as_posix().encode("utf-8"))
        try:
            digest.update(path.read_bytes())
        except OSError:
            pass
    return digest.hexdigest()[:16]


def _frontmatter(text, key):
    if not text or not text.startswith("---"):
        return None
    for line in text.splitlines()[1:40]:
        if line.strip() == "---":
            break
        if line.startswith(f"{key}:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def _skills():
    built_in, catalog = _skill_owners()
    root = HERMES_HOME / "skills"
    skills = {}
    try:
        found = sorted(root.rglob("SKILL.md"))
    except OSError:
        found = []
    for md in found:
        if any(part.startswith(".") for part in md.relative_to(root).parts):
            continue
        text = _read(md)
        name = _frontmatter(text, "name") or md.parent.name
        owner = "built-in" if name in built_in else "catalog" if name in catalog else "Brian's own"
        skills[name] = {"owner": owner, "version": _frontmatter(text, "version") or "none",
                        "files": _tree_hash(md.parent)}
    return skills


def _plugins():
    plugins = {}
    for kind, folder in (("Hermes plugin", HERMES_HOME / "plugins"),
                         ("Desktop plugin", HERMES_HOME / "desktop-plugins")):
        try:
            entries = sorted(d for d in folder.iterdir() if d.is_dir() and not d.name.startswith("."))
        except OSError:
            continue
        for d in entries:
            version = None
            for manifest in ("plugin.yaml", "manifest.json", "package.json"):
                text = _read(d / manifest)
                if text:
                    for line in text.splitlines():
                        stripped = line.strip().strip(",")
                        if stripped.startswith(("version:", '"version":')):
                            version = stripped.split(":", 1)[1].strip().strip("\"'")
                            break
                if version:
                    break
            plugins[f"{kind} {d.name}"] = {"version": version or "none", "files": _tree_hash(d, recursive=False)}
    return plugins


def _snapshot():
    cfg = _config()
    jobs, own = _jobs()
    texts = _texts(cfg, jobs)  # takes the prompts out of the job records
    state = {"settings": _settings(cfg), "jobs": jobs, "skills": _skills(),
             "plugins": _plugins(), "texts": texts}
    return state, own


# ---------- comparing ----------

def _short(value):
    value = str(value)
    return value if len(value) <= 200 else value[:200] + "…"


def _diff(old, new):
    lines = list(difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=1))[2:]
    out = [line if len(line) <= MAX_LINE else line[:MAX_LINE] + " …[line cut]" for line in lines]
    if len(out) > MAX_DIFF_LINES:
        out = out[:MAX_DIFF_LINES] + [f"…[{len(lines) - MAX_DIFF_LINES} more diff lines: read the file itself]"]
    return "\n".join("    " + line for line in out)


def _compare(old, new):
    sections = []

    lines = []
    for key in sorted(set(old["settings"]) | set(new["settings"])):
        a, b = old["settings"].get(key), new["settings"].get(key)
        if a != b:
            lines.append(f"- {key}: was {_short(a) if a is not None else '(not tracked)'}, "
                         f"now {_short(b) if b is not None else '(gone)'}")
    if lines:
        sections.append(("Settings", lines))

    lines = []
    for jid in sorted(set(old["jobs"]) | set(new["jobs"]), key=lambda j: (new["jobs"].get(j) or old["jobs"][j])["name"]):
        a, b = old["jobs"].get(jid), new["jobs"].get(jid)
        if a is None:
            details = "; ".join(f"{k}: {_short(v)}" for k, v in b.items() if k != "name")
            lines.append(f"- New job \"{b['name']}\" ({details})")
        elif b is None:
            lines.append(f"- Job \"{a['name']}\" was deleted")
        else:
            for key in b:
                if a.get(key) != b[key]:
                    lines.append(f"- Job \"{b['name']}\": {key} was {_short(a.get(key))}, now {_short(b[key])}")
    if lines:
        sections.append(("Scheduled jobs", lines))

    lines = []
    for name in sorted(set(old["skills"]) | set(new["skills"])):
        a, b = old["skills"].get(name), new["skills"].get(name)
        if a is None:
            lines.append(f"- New skill {name} ({b['owner']}, version {b['version']})")
        elif b is None:
            lines.append(f"- Skill {name} ({a['owner']}) was removed")
        elif a["version"] != b["version"]:
            lines.append(f"- Skill {name} ({b['owner']}): version {a['version']} → {b['version']}")
        elif a["files"] != b["files"]:
            lines.append(f"- Skill {name} ({b['owner']}): files changed, version still {b['version']}")
        elif a["owner"] != b["owner"]:
            lines.append(f"- Skill {name}: was {a['owner']}, now {b['owner']}")
    if lines:
        sections.append(("Skills", lines))

    lines = []
    for name in sorted(set(old["plugins"]) | set(new["plugins"])):
        a, b = old["plugins"].get(name), new["plugins"].get(name)
        if a is None:
            lines.append(f"- New {name} (version {b['version']})")
        elif b is None:
            lines.append(f"- {name} was removed")
        elif a != b:
            change = f"version {a['version']} → {b['version']}" if a["version"] != b["version"] else "files changed"
            lines.append(f"- {name}: {change}")
    if lines:
        sections.append(("Plugins", lines))

    lines = []
    for key in sorted(set(old["texts"]) | set(new["texts"])):
        a, b = old["texts"].get(key), new["texts"].get(key)
        if a is None:
            lines.append(f"- New: {key}\n{_diff('', b)}")
        elif b is None:
            lines.append(f"- Gone: {key}")
        elif a != b:
            lines.append(f"- Changed: {key}\n{_diff(a, b)}")
    if lines:
        sections.append(("Rule files, prompts and scripts (- removed lines, + added lines)", lines))
    return sections


# ---------- state ----------

def _load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _save(path, data):
    STATE.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    os.replace(tmp, path)


def _when(value):
    try:
        moment = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.astimezone()


def _promote_if_finished(own_job):
    """If the run that reported the last changes finished, the page has caught up with them."""
    candidate = _load(CANDIDATE)
    if not candidate or not own_job:
        return
    ran, written = _when(own_job.get("last_run_at")), _when(candidate.get("recorded_at"))
    if own_job.get("last_status") in FINISHED and ran and written and ran >= written:
        _save(BASELINE, candidate)
        try:
            CANDIDATE.unlink()
        except OSError:
            pass


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    current, own_job = _snapshot()
    current["recorded_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
    _promote_if_finished(own_job)
    baseline = _load(BASELINE)
    if not baseline:  # first run: remember today's setup as the starting point and stay quiet
        _save(BASELINE, current)
        return
    sections = _compare(baseline, current)
    if not sections:
        return
    _save(CANDIDATE, current)
    out = [f"Setup changes since the setup page was last brought up to date "
           f"({baseline.get('recorded_at', 'unknown time')}):"]
    for title, lines in sections:
        out.append(f"\n{title}\n" + "\n".join(lines))
    text = "\n".join(out)
    if len(text) > MAX_OUTPUT:
        text = text[:MAX_OUTPUT] + "\n…[report cut for length: read the live files for the rest]"
    print(text)


if __name__ == "__main__":
    main()
