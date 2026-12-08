---
title: My second brain (architecture)
created: 2026-12-03
updated: 2026-12-08
type: entity
tags: [setup, agent]
sources: [_config-backup/config.yaml, _config-backup/cron-jobs.json, _config-backup/SOUL.md, _config-backup/scripts/vault-backup.py, AGENTS.md, .gitignore]
confidence: high
---

# My second brain (architecture)

The map of Brian's Hermes setup: what runs where, what each piece is for, and how they
connect. Read this before answering a question about the setup or writing "Implications
for my setup". When it disagrees with the live files, the live files win: say so and fix
this page. Keep the diagram and the text in step whenever the setup changes.

```mermaid
flowchart LR
    phone["Brian's phone<br/>Discord app, Webapp"]
    pc["Brian at the laptop<br/>Desktop app, Obsidian"]
    discord["Discord server<br/>#inbox · #ai · #reports"]
    ts["Tailscale<br/>private https address"]
    subgraph laptop["Windows laptop · Hermes account"]
        gw["Hermes gateway<br/>starts at login"]
        agent["Hermes Agent v0.23.6<br/>main: GPT-6.1 Sol<br/>fallback: Kimi K3.1"]
        logo["Desktop appearance<br/>Classic Hermes Logo v1.1.0<br/>classic default · optional PNG"]
        logoAssets["Private plugin image folder<br/>logo.png optional<br/>classic PNG copies saved"]
        rules["Rule files<br/>SOUL · USER · AGENTS · SCHEMA"]
        skills["Skills<br/>llm-wiki · paper-intake v1.3.0 · built-ins<br/>papers: cited BibTeX · same-PDF reuse"]
        jobs["Scheduled jobs<br/>Heartbeat 9 AM · Setup check 10:30 PM · Backup 11 PM<br/>Approval queue digest Sun 11 AM Eastern"]
        pending["Pending skill edits and memory notes<br/>manual approval only"]
        reviewScript["pending_review.py<br/>read-only approval digest pre-run"]
        setupScript["setup_check.py<br/>compares setup with last completed check"]
        desktopInbox["Desktop/Web Inbox<br/>approval digest results · not Discord #inbox"]
        vaults[("C:/vaults<br/>inbox · ai · more planned")]
    end
    gh[("GitHub<br/>smoothmoneyb/vaults, private")]
    phone --> discord --> gw
    phone --> ts --> gw
    pc --> gw
    pc --> logo
    logo --> logoAssets
    gw --> agent
    agent --> rules
    agent --> skills
    agent --> vaults
    jobs -- digest pre-run --> reviewScript
    pending --> reviewScript
    reviewScript -- Script Output --> agent
    jobs -- setup check pre-run --> setupScript
    setupScript -- setup changes --> agent
    jobs --> discord
    jobs -- approval digest --> desktopInbox
    jobs --> vaults
    vaults -- nightly push --> gh
```

## In short

Brian's second brain runs on Hermes Agent v0.23.6 from Nous Research, in its own Windows
account ("Hermes") on his laptop. A gateway process starts when that account logs in and
connects Hermes to Discord. Brian also works through the Desktop app and the Webapp (the
Desktop workspace in a browser, reachable from anywhere over Tailscale). Knowledge lives in
`C:\vaults`: one folder, one git repository backed up to GitHub every night, and one
Obsidian vault. The installed source checkout and Desktop reported v0.23.6 on
2026-12-04, after Brian's upgrade. ^[_config-backup/config.yaml] ^[Brian, 2026-12-04]

## Ways in

- **Discord** (bot: Hermes1977). `#inbox` is for capture and answers without an @mention;
  its prompt says to read `inbox/AGENTS.md` first. `#ai` is the ai vault's channel; its
  prompt says to read the ai vault's AGENTS.md and SCHEMA.md. `#reports` is the home
  channel, where scheduled jobs post. In vault channels, an @mention starts a thread; DMs
  need no @mention. ^[_config-backup/config.yaml]
- **Desktop app** (in the Hermes account): the main workspace. Projects, one per vault,
  start chats inside that vault's folder, so its rules load from the first message.
  Discord conversations show up there too, but session commands like `/context` only work
  in chats the Desktop started. `/handoff discord` moves a chat to a new thread under
  `#reports`. The model picker can lag a turn or two behind a switch, so every reply ends
  with the name of the model that actually wrote it (a SOUL.md rule). ^[Brian, 2026-12-03]
  ^[_config-backup/SOUL.md]
- **Webapp**: served at `127.0.0.1:9120` and published privately as
  `https://computer.tail989ef5.ts.net` with Tailscale Serve (free Personal plan, runs
  unattended). It needs a username and password; approvals work there, phone included.
  ^[_config-backup/config.yaml]

### Desktop appearance

**Classic Hermes Logo v1.1.0** is installed in
`C:\Users\Hermes\AppData\Local\hermes\desktop-plugins\classic-hermes-logo\` at Brian's
request (updated 2026-12-04). The default remains the original **HERMES AGENT** lettering
using the embedded Collapse Bold font. An optional local PNG can replace it without
editing code; the plugin uses the supported, scoped `ctx.files` API and makes no network
or gateway calls. Hermes source, settings and React-owned markup are unchanged.
^[Brian, 2026-12-04]

Images live in `C:\Users\Hermes\AppData\Roaming\Hermes\plugin-files\data\classic-hermes-logo\`.
Save a PNG as **logo.png**, then run **Reload desktop plugins** from the command palette
(normally Ctrl+K), or restart Hermes. Rename/remove **logo.png** and reload to return to
the theme-adaptive classic lettering. PNGs are bounded by Hermes' 16 MiB file-read limit;
missing, damaged, invalid or unreadable files retain classic mode. **No logo.png was
installed**, so Brian's classic default is preserved. The folder contains a short README
and personal-use transparent exports, **classic-logo.png** (light lettering) and
**classic-logo-dark.png** (dark lettering), both 2400 × 322 pixels. ^[Brian, 2026-12-04]

Keep **Settings → Appearance → General → Intro Splash** on. Disabling **Capabilities →
Plugins → Classic Hermes Logo** removes its styles and restores Hermes' blue wing, not
the classic lettering. Brian confirmed v1.0.0 worked in Desktop after re-enabling the
splash. The installed v1.1.0 passed four automated tests, including real Chromium and
upstream file-door checks, classic pixel parity, wide/square/tall PNGs, fallbacks and
late-read cleanup; no new live Desktop UI readback was performed. Its source folder
contains the tests, instructions and a hash-verified v1.0.0 backup. ^[Brian, 2026-12-04]

## Models

- **Main:** GPT-6.1 Sol through Brian's ChatGPT sign-in (provider `openai-codex`),
  reasoning effort extra-high. ^[_config-backup/config.yaml]
- **Fallback:** Kimi K3.1 (`k3.1-pro`, Kimi coding plan). If Sol fails, the turn carries
  on with Kimi. Kimi K3.1 isn't in Hermes's built-in model list: choose it with "Custom
  model…" and type `k3.1-pro`. ^[_config-backup/config.yaml]
- **Helper jobs:** the background review of skills and memory, chat titles and MCP run on
  Kimi K3.1; vision, compression, the curator and voice chat run on Sol.
  ^[_config-backup/config.yaml]
- **Scheduled jobs** use their own pinned model if they have one, else the main model.
  A pinned job gets no fallback. Heartbeat and Nightly backup are scripts with no model;
  Approval queue digest and Setup page check are agent-backed with no per-job model pin.
  ^[_config-backup/cron-jobs.json] ^[Brian, 2026-12-08]

## Rule files

| File | Where | Loads | Holds |
|---|---|---|---|
| SOUL.md | Hermes folder | every chat | identity, tone, honesty, how to act |
| USER.md | Hermes folder `memories\` | every chat | who Brian is (1,375-character cap) |
| MEMORY.md | Hermes folder `memories\` | every chat | Hermes's own notes (2,200 cap; empty so far) |
| `AGENTS.md` | `C:\vaults` | every chat starting in `C:\vaults` | rules for the whole vault system |
| `<vault>\AGENTS.md` | each vault | when Hermes works in that vault | that vault's habits and evidence scope |
| `<vault>\SCHEMA.md` | each vault | at the start of wiki work | folders, page types, tags, citations, templates |
| `inbox\AGENTS.md` | inbox | when Hermes touches the inbox | capture and idea rules |
| Channel prompts | `config.yaml` | every message in that channel | pointers to the files above |

New vaults start from `_templates\vault-AGENTS.md` and `_templates\vault-SCHEMA.md`.
Rule files are never named `.hermes.md`, which would silently override AGENTS.md.
^[AGENTS.md] ^[_config-backup/SOUL.md]

## Vaults and the inbox

- **ai** is the only vault so far (open evidence scope). Planned, to be built after the
  Phase 8 tests: pharmacy (closed), politics, music, forex, philosophy (with religion and
  biblical scholarship) and personal. Vaults never nest. ^[AGENTS.md]
- **inbox** holds captures waiting for triage, `_scratchpad.md` for ideas with no vault
  yet, and `pdf-tests\` (git-ignored) for staging and experiments. ^[AGENTS.md]
- **Four words:** capture (to the inbox), convert (a source into one Markdown file in a
  vault's `raw\`), ingest (build wiki pages), triage (sort and convert inbox items).
  Nothing happens until Brian asks. Ideas go to a vault's `_ideas.md` or the scratchpad,
  with two-way links to related pages. ^[AGENTS.md]

## Skills

- **llm-wiki** (v2.1.0): builds and maintains each vault's wiki. ^[_config-backup/config.yaml]
- **paper-intake** (v1.3.0, Brian's own): brings papers into `raw\papers\`. TeX source
  first, otherwise PyMuPDF4LLM plus the lean fix. Never web_extract for papers.
  The converter update installed on 2026-12-04 automatically retains only
  cited BibTeX entries when a compiled bibliography is absent, and leaves the PDF
  untouched when it is already the same file in `raw\papers\`. The documentation/version
  update was approved and verified in the live skill on the same date. ^[Brian, 2026-12-04]
- **Built-ins** (46 skills in all) stay as Nous ships them, so updates keep arriving;
  pdf and hermes-agent were reset on 2026-12-01. Lessons about Brian's workflows go into
  his own skills. Every skill edit and memory write needs Brian's approval.
  ^[_config-backup/config.yaml] ^[_config-backup/SOUL.md]

## Scheduled jobs

- **Heartbeat:** 9 AM daily, script `heartbeat.py`, posts "Hermes still awake" with the
  time to `#reports`. It waits up to three minutes for the network after the laptop wakes.
  ^[_config-backup/cron-jobs.json]
- **Nightly backup:** 11 PM, script `vault-backup.py`, working folder `C:\vaults`. It
  mirrors config, SOUL.md, memories, scripts and skills into `_config-backup\` (never
  secrets), writes `cron-jobs.json` and `pdf-list.md`, then commits and pushes if anything
  changed. It posts to `#reports` after a push or a failure and stays quiet otherwise.
  ^[_config-backup/scripts/vault-backup.py]
- **Approval queue digest** (`606fd16ce07b`): Sundays at 11 AM in `America/New_York`,
  unchanged by the 2026-12-07 edit. Delivers to Discord's home channel `#reports` and the
  Desktop/Web sidebar Inbox (`deliver: discord,inbox`), never Discord's `#inbox`.
  Pre-run script `scripts\pending_review.py` under the Hermes home reads the pending
  skill and memory JSON files and unpacks their payloads as Script Output. Brian's
  replacement prompt is stored verbatim: use that output rather than open the queue
  files; report each item's ID, target and chat versus after-chat self-review origin;
  explain its change and rationale in one or two plain-English sentences; compare
  coverage by SOUL.md, `C:\vaults\AGENTS.md`, and the ai vault's AGENTS.md and SCHEMA.md;
  then recommend approve or reject with a one-line reason. Flag built-in edits because
  they stop receiving Nous's updates. Report only; never apply an approval, rejection
  or edit. Only the file toolset remains enabled (no agent terminal), no response
  wrapper or model pin; `no_agent: false` keeps the AI review after the script.
  The script is unchanged: fields above 12,000 characters are cut with an omission
  notice, despite its "unpacked in full" heading. The 2026-12-07 test completed and its
  scheduler receipt confirmed delivery, but the report could not verify rule-file
  overlap or built-in ownership: those inputs are not included in Script Output.
  Adding them is a proposed improvement, not an applied change. ^[Brian, 2026-12-07]
- **Setup page check:** daily at 10:30 PM Eastern, working folder `C:\vaults\ai`.
  `setup_check.py` compares settings, jobs, rules, prompts, scripts, skills and plugins
  with the last completed check. Hermes updates only this page and `ai/log.md`, keeps
  the diagram in step, and posts a short summary to `#reports`; no page change means
  no post. An unchanged setup prints no report, but currently still invokes the AI.
  Agent-backed,
  llm-wiki skill, file tools only, no model pin. ^[Brian, 2026-12-08]
- **Missed runs** (laptop asleep) run once when it wakes. ^[_config-backup/config.yaml]

## Backups

- `C:\vaults` → `github.com/smoothmoneyb/vaults` (private, branch master). The push uses a
  fine-grained token (Contents read/write) through Git Credential Manager; it expires about
  a year after late November 2026, so renew it before then. ^[Brian, 2026-11-26]
- Out of git: PDFs and videos (listed in `_config-backup/pdf-list.md`), Obsidian workspace
  files and `inbox/pdf-tests/`. Never anywhere in `C:\vaults`: `.env`, `auth.json`,
  `honcho.json`. ^[.gitignore] ^[AGENTS.md]
- Older rule files and edited skills are kept in the Hermes folder's `backups\`, and
  `config.yaml.bak-*` copies sit beside config.yaml. ^[Brian, 2026-12-01]

## Web services

- **Search:** OpenAI's built-in search, used by the main model. When a tool-side search
  is needed instead, Hermes falls back to free public services.
  ^[_config-backup/config.yaml]
- **Extract** (reading web pages): Firecrawl's free tier, set 2026-12-01. Good for
  articles, not papers. ^[_config-backup/config.yaml]

## Safety

- Approvals are manual: every risky action asks first. Plan: switch to smart mode once
  setup is done. ^[_config-backup/config.yaml]
- No action on money, accounts or identity without Brian. Secrets live only in Hermes's
  `.env`. The Webapp is private (Tailscale) and password-protected.
  ^[_config-backup/SOUL.md] ^[AGENTS.md]

## Not set up yet

Honcho (memory plugin), GBrain and Graphify, the Claude subscription plugin, other model
API keys, an AI council, the nightly news job, the remaining vaults, smart approvals, the
PDF converter bake-off (MinerU, Docling, Marker balanced), the Desktop from Brian's own
account, and possibly a small always-on server. Update this page as each one lands.
^[Brian, 2026-12-03]

Related: [[index]], [[SCHEMA]], [[log]], [[concepts/agent-harnesses]],
[[summaries/harness-zero-2609-24974v1]] (research relevant to possible guided review;
not an installed feature).