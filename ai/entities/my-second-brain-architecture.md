---
title: My second brain (architecture)
created: 2026-12-03
updated: 2026-12-24
type: entity
tags: [setup, agent]
sources: [_config-backup/config.yaml, _config-backup/cron-jobs.json, 'C:/Users/Hermes/AppData/Local/hermes/cron/jobs.json', _config-backup/SOUL.md, _config-backup/scripts/vault-backup.py, _config-backup/scripts/heartbeat.py, _config-backup/scripts/pending_review.py, _config-backup/proposals/README.md, _config-backup/skills/research/paper-intake/SKILL.md, _config-backup/skills/web/blocked-page-recovery/SKILL.md, 'C:/Users/Hermes/AppData/Local/hermes/skills/web/camofox-maintenance/SKILL.md', 'C:/Users/Hermes/AppData/Local/hermes/skills/software-development/browser-ctrl-f-patch/SKILL.md', 'C:/Users/Hermes/AppData/Local/hermes/skills/software-development/browser-ctrl-f-patch/', 'C:/Users/Hermes/Projects/hermes-ctrl-f/apps/desktop/src/app/chat/right-rail/preview-find.ts', 'C:/Users/Hermes/Projects/hermes-browser-find-data/install/Install-Browser-CtrlF.cmd', 'C:/Users/Hermes/AppData/Local/hermes/SOUL.md', 'C:/Users/Hermes/AppData/Local/hermes/config.yaml', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/install-stamp.json', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/.git/HEAD', 'C:/Users/Hermes/AppData/Local/hermes/plugins/camofox/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/plugins/camofox/README.md', 'C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/model_catalog.py', 'C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/directsdk_setup.py', 'C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/cli_update.py', 'C:/Users/Hermes/AppData/Local/hermes/plugins/google/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/plugins/hermes-mobile-app-connector/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/plugins/qqbot/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/plugins/weixin/plugin.yaml', 'C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/accent-picker/plugin.js', 'C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/inline-annotations/plugin.js', 'C:/Users/Hermes/Projects/hermes-inline-comments/README.md', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/apps/desktop/src/contrib/plugins-store.ts', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/auxiliary_client.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/curator.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/hermes_constants.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/hermes_cli/update_cmd.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/context_compressor.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/native_compaction.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/codex_responses_adapter.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/prepared_compaction.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/review_engine.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/subagents/config.py', 'C:/Users/Hermes/AppData/Local/hermes/hermes-agent/tui_gateway/session_compression.py', AGENTS.md, ai/AGENTS.md, ai/SCHEMA.md, .gitignore]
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
        agent["Hermes Agent v1.0.8 + Browser Ctrl+F patch<br/>main: GPT-6.1 Sol · vision + /review: GPT-6.3 Astra<br/>Configured fallbacks: gpt-6.1-sol (openai-codex)<br/>→ claude-sonnet-5-5[1m] (Claude Subscription DirectSDK)<br/>→ gpt-6.3-astra (openai-codex)"]
        compression["Native Codex compaction: auto<br/>Hermes summaries: Sol · medium effort when needed<br/>60% base · standard Astra/Sol start at 85%"]
        curator["Configured skill curator: claude-opus-5-5[1m]<br/>Claude Subscription DirectSDK<br/>saved effort high · code uses global/model effort"]
        plugins["Enabled Hermes plugins<br/>Claude Subscription DirectSDK (Experimental) v0.5.10<br/>Claude Code: model discovery + background updater<br/>google v1.2.0 · hermes-mobile-app-connector v2.0.4<br/>qqbot v2.0.2 · weixin v2.0.3"]
        recovery["Blocked public pages<br/>blocked-page-recovery, step 5<br/>Standard browser first"]
        fox["Camofox v1.2.3<br/>Local, headless backup browser<br/>Configured for Hermes Windows sign-in"]
        foxCare["camofox-maintenance v1.0.0<br/>Failures, maintenance and requested checks only"]
        login["Sites requiring login<br/>Brian signs in via Desktop's in-app browser<br/>No private links to recovery services"]
        logo["Desktop appearance<br/>Classic Hermes Logo v1.1.0<br/>classic default · optional PNG"]
        accent["Desktop appearance<br/>Accent Picker installed<br/>optional status-bar color picker"]
        annotations["Desktop chat<br/>Inline Annotations v0.1.0 (Brian's own)<br/>quote/comment bubbles sent with Enter · noted passages highlighted · shared drafts and recovery"]
        logoAssets["Private plugin image folder<br/>logo.png optional<br/>classic PNG copies saved"]
        rules["Rule files<br/>SOUL · USER · AGENTS · SCHEMA"]
        skills["Skills<br/>llm-wiki v2.2.0 · paper-intake v1.4.0 · built-ins<br/>papers: cited BibTeX · same-PDF reuse · newer-version check"]
        browserFind["browser-ctrl-f-patch v1.3.0<br/>Ctrl+F in the preview pane: web pages, HTML, Markdown<br/>removed by any Hermes update · reapply via skill"]
        jobs["Scheduled jobs<br/>Heartbeat 9 AM · Setup check 10:30 PM · Backup 11 PM<br/>Approval queue digest paused · saved Sun 11 AM Eastern"]
        pending["Pending skill edits and memory notes<br/>manual approval only"]
        archive[("Proposals archive<br/>_config-backup/proposals<br/>Queued proposals saved at 9 AM and 11 PM<br/>approval/rejection leaves copies")]
        reviewScript["pending_review.py<br/>read-only approval digest pre-run · job paused"]
        setupScript["setup_check.py<br/>compares setup with last completed check"]
        desktopInbox["Desktop/Web Inbox<br/>saved approval digest destination · not Discord #inbox"]
        vaults[("C:/vaults<br/>inbox · ai (AI and tech) · more planned<br/>ideas + images kept outside wiki")]
    end
    gh[("GitHub<br/>smoothmoneyb/vaults, private")]
    phone --> discord --> gw
    phone --> ts --> gw
    pc --> gw
    pc --> logo
    pc --> accent
    pc --> annotations
    logo --> logoAssets
    gw --> agent
    agent -- Claude fallback --> plugins
    agent -- long conversations --> compression
    agent -- skill curation --> curator
    curator -- Claude provider --> plugins
    gw -- enabled plugin packages --> plugins
    plugins --> fox
    skills --> recovery
    skills --> foxCare
    skills --> browserFind
    foxCare -. diagnoses .-> fox
    recovery -. if still blocked by bot detection .-> fox
    pc --> login
    rules -- SOUL.md --> login
    agent --> rules
    agent --> skills
    agent --> vaults
    jobs -. digest pre-run paused .-> reviewScript
    pending --> reviewScript
    pending -- copied by heartbeat and backup --> archive
    reviewScript -- Script Output --> agent
    jobs -- setup check pre-run --> setupScript
    setupScript -- setup changes --> agent
    jobs --> discord
    jobs -. digest delivery paused .-> desktopInbox
    jobs --> vaults
    vaults -- nightly push --> gh
```

## In short

Brian's second brain runs on Hermes Agent v1.0.8 from Nous Research, with his own Browser
Ctrl+F patch and Inline Annotations desktop plugin, in its own Windows
account ("Hermes") on his laptop. A gateway process starts when that account logs in and
connects Hermes to Discord. Brian also works through the Desktop app and the Webapp (the
Desktop workspace in a browser, reachable from anywhere over Tailscale). Knowledge lives in
`C:\vaults`: one folder, one git repository backed up to GitHub every night, and one
Obsidian vault. ^[_config-backup/config.yaml] ^[Brian, 2026-12-04]
^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/install-stamp.json]

## Ways in

- **Discord** (bot: Hermes1977). `#inbox` is for capture and answers without an @mention;
  its prompt says to read `inbox/AGENTS.md` once if absent from the conversation. `#ai`
  defaults to work inside `C:\vaults\ai`; its prompt says to read that vault's AGENTS.md
  once if absent and follow it alongside the top-level rules. `#reports` is the home
  channel, where scheduled jobs post. In vault channels, an @mention starts a thread;
  DMs need no @mention. ^[_config-backup/config.yaml]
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

### Hermes plugins

`config.yaml` enables `camofox`, `claude-subscription-directsdk-experimental`, `google`,
`hermes-mobile-app-connector`, `qqbot` and `weixin`. These are Hermes-side plugin
packages, separate from the Desktop plugins below. Installed versions include
**google v1.2.0**, **hermes-mobile-app-connector v2.0.4**, **qqbot v2.0.2** and
**weixin v2.0.3**.
Being enabled does not by itself confirm signed-in accounts, paired mobile devices or
connected messaging channels. ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/google/plugin.yaml]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/hermes-mobile-app-connector/plugin.yaml]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/qqbot/plugin.yaml]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/weixin/plugin.yaml]

**Camofox v1.2.3** is the backup browser plugin. The `Hermes Camofox` Windows task
is set to start the headless service at `127.0.0.1:9377` when the Hermes account signs in.
The service uses Camofox Browser 1.19.0 with Playwright 1.62.1. Each session gets a
fresh browser profile; no logins are saved for reuse. ^[Brian, 2026-12-14]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/camofox/plugin.yaml]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/camofox/README.md]

**Claude Subscription DirectSDK (Experimental) v0.5.10** is a model-provider plugin for
Claude Pro/Max through the official Claude Code CLI (command-line program). Hermes keeps
its tools, approvals and compaction (context compression). The package is installed and
enabled; Claude sign-in and successful model calls on this laptop remain unverified.
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/plugin.yaml]

**Claude model discovery:** model facts and family aliases follow the installed Claude
Code's recorded answer, with the built-in catalog as fallback. Each Hermes process keeps
one fixed view; refreshed facts take effect after a restart. The catalog includes Opus 5.6
and Sonnet 5.6 at 1M tokens; Brian's fallback and curator still explicitly select 5.5.
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/model_catalog.py]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/directsdk_setup.py]
^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]

**New Claude models:** when Claude Code lists a model not yet in the built-in catalog,
it gets both a `[1m]` entry and a plain 200K entry if its family's newest catalog entry
supports 1M and it is at least that new. Its family alias uses 1M; the plain entry is
available if the account rejects 1M.
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/model_catalog.py]
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/directsdk_setup.py]

**Claude Code upkeep:** first use of the provider under a new plugin version can start
a background Claude Code update, unless `DISABLE_AUTOUPDATER` opts out. The updater checks
that the binary starts and retries failures after a delay. This is separate from Hermes
updates; whether it has completed on this laptop remains unverified.
^[C:/Users/Hermes/AppData/Local/hermes/plugins/claude-subscription-directsdk-experimental/cli_update.py]

### Desktop appearance

**Accent Picker** (`accent-picker`) is installed. When enabled under **Capabilities →
Plugins → Accent Picker**, it adds a status-bar color picker, saves the chosen accent
for later launches and offers a reset to the theme default. It ships off by default;
its current enabled state is unverified.
^[C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/accent-picker/plugin.js]
^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/apps/desktop/src/contrib/plugins-store.ts]

**Classic Hermes Logo v1.1.0** is installed in
`C:\Users\Hermes\AppData\Local\hermes\desktop-plugins\classic-hermes-logo\`.
The default is the original **HERMES AGENT** lettering
using the embedded Collapse Bold font. An optional local PNG can replace it without
editing code; the plugin uses the supported, scoped `ctx.files` API and makes no network
or gateway calls. It leaves Hermes source, settings and React-owned markup alone.
^[Brian, 2026-12-04]

Images live in `C:\Users\Hermes\AppData\Roaming\Hermes\plugin-files\data\classic-hermes-logo\`.
Save a PNG as **logo.png**, then run **Reload desktop plugins** from the command palette
(normally Ctrl+K), or restart Hermes. Rename/remove **logo.png** and reload to return to
the theme-adaptive classic lettering. PNGs are bounded by Hermes' 16 MiB file-read limit;
missing, damaged, invalid or unreadable files retain classic mode. **No logo.png is
present**, so Brian sees the classic default. The folder contains a short README
and personal-use transparent exports, **classic-logo.png** (light lettering) and
**classic-logo-dark.png** (dark lettering), both 2400 × 322 pixels. ^[Brian, 2026-12-04]

Keep **Settings → Appearance → General → Intro Splash** on. Disabling **Capabilities →
Plugins → Classic Hermes Logo** removes its styles and restores Hermes' blue wing, not
the classic lettering. ^[Brian, 2026-12-04]

The source folder contains four automated tests, instructions and a hash-verified v1.0.0
backup. The tests cover real Chromium and upstream file-door checks, classic pixel parity,
wide/square/tall PNGs, fallbacks and late-read cleanup. ^[Brian, 2026-12-04]

### Desktop Browser search

Brian's **Browser Ctrl+F patch** adds Ctrl+F search to Desktop's preview pane (the
right-hand panel), separate from chat search. Web pages and HTML files use Chromium's own
search; rendered Markdown files use the patch's document search. Code and plain-text
files, Source view and PDFs aren't covered yet. It is installed: the everyday source
checkout is on branch `local/browser-ctrl-f` (one commit on top of v1.0.8), and the
Desktop app is built from it. Brian has tested it in the everyday app. ^[Brian, 2026-12-22]
^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/.git/HEAD]

Any Hermes update replaces the patched checkout, so Browser Ctrl+F disappears until it
is reapplied. This source install never updates on its own: only **Update now** (or
`hermes update`) installs one. The patch fits one exact release, so a port comes before
each update: tell the agent before clicking **Update now**, so the patch is ported and
tested first. ^[Brian, 2026-12-20]
Changes are made and tested in their own copy, `C:\Users\Hermes\Projects\hermes-ctrl-f`,
plus an isolated test app (desktop shortcut "Hermes TEST - Browser Ctrl+F") with no AI.
The copy holds its own Git history, and the inline-annotations project tests against it
too. `hermes-browser-find-data` beside it holds the test engine, the test app's launcher and
the install scripts. With Hermes closed, `Install-Browser-CtrlF.cmd` applies the patch and rebuilds the app;
`Remove-Browser-CtrlF.cmd` returns it to the official version.
^[C:/Users/Hermes/AppData/Local/hermes/skills/software-development/browser-ctrl-f-patch/SKILL.md]
^[C:/Users/Hermes/Projects/hermes-ctrl-f/apps/desktop/src/app/chat/right-rail/preview-find.ts]
^[C:/Users/Hermes/Projects/hermes-browser-find-data/install/Install-Browser-CtrlF.cmd]

While the patch is installed, Hermes can't tell on its own that a newer release exists:
the patch's commit exists only on the laptop, so the update check can't compare it and
reports "latest version". The nightly backup works around this by downloading new
release tags; it does this only while the patch is installed and skips itself otherwise.
If the patch is ever retired for good, that backup step can be deleted.
^[_config-backup/scripts/vault-backup.py]

### Desktop chat annotations

**Inline Annotations v0.1.0** (`inline-annotations`, Brian's own) is installed in
`C:\Users\Hermes\AppData\Local\hermes\desktop-plugins\inline-annotations\`. Selecting text
in a finished answer shows **Add comment**, even while another reply is running. Quotes
can span headings, lists, tables and code blocks; the chip stays inside the visible chat
near where the mouse was released. Each quote and comment becomes a removable bubble
above the typing box, and its comment stays editable. While it waits, the quoted passage
stays highlighted in the answer and hovering it shows the comment; sending or removing the
note clears the highlight.
^[C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/inline-annotations/plugin.js]

Waiting notes go with the next message: Enter or Hermes's send arrow sends one text
message, each exact quote as email-style `>` lines, a blank line, its comment, then
a divider line and anything typed, with any attached image or file and Hermes's own Reply
header. Idle, Hermes's official composer hook adds the notes, only to the message just sent
from that chat's typing box; while a reply runs, the plugin puts the whole message in the
typing box and triggers Hermes's own send (an interrupt here; with a Reply it is queued).
Slash commands, an open `@` or `/` menu, a queued message, a pending question or approval,
or an unsaved comment edit leave the notes waiting, with a line saying so. A **Send N notes** button appears only when
the typing box is empty with nothing attached, where Enter does nothing. If an update
removes the hook, the button does every send with notes and the bubbles say *Normal
Send/Enter sends ONLY typed text and attachments. Notes not included.*
^[Brian, 2026-12-20]
^[C:/Users/Hermes/Projects/hermes-inline-comments/README.md]

Annotated messages look the same sent and while editing: header dimmed, each quote in an
outlined box with no `>`, comments at full brightness, wrapped lines aligned. Clicking one
opens Hermes's own edit box, taller, with the quotes locked against typing and a × that
removes a quote with its comment (Undo or Ctrl+Z brings it back). Hermes still does the
editing and resending. Colours follow the current theme.
^[C:/Users/Hermes/Projects/hermes-inline-comments/src/dresser.mjs]

If a message with notes never shows up in the chat (30 seconds with no reply running), a
small prompt offers **Put notes back**. Right-click the typing box ▸ **Recover notes…** puts a chat's latest or up to 10
earlier saved batches back as bubbles. Recovery never resends or overwrites a newer
draft. Notes and recovery history are shared between Desktop windows, but duplicate
sends from two windows are not blocked.
^[C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/inline-annotations/plugin.js]
^[C:/Users/Hermes/Projects/hermes-inline-comments/README.md]

It is a plain desktop plugin, so Hermes updates leave it in place, but they can break it
(it reads parts of Hermes's chat layout); the chip then just stops appearing and messages
keep Hermes's plain look. Turn it off
under **Capabilities → Plugins → Inline annotations** or delete its folder. Source, unit
tests and an isolated test app (no AI) are in
`C:\Users\Hermes\Projects\hermes-inline-comments\`. Brian uses it in the everyday app.
^[C:/Users/Hermes/AppData/Local/hermes/desktop-plugins/inline-annotations/plugin.js]
^[C:/Users/Hermes/Projects/hermes-inline-comments/README.md]

## Models

- **Main:** GPT-6.1 Sol through Brian's ChatGPT sign-in (provider `openai-codex`),
  reasoning effort extra-high. ^[_config-backup/config.yaml]
- **Configured fallbacks, in order:** `gpt-6.1-sol` through `openai-codex`, then
  `claude-sonnet-5-5[1m]` through `claude-subscription-directsdk-experimental`,
  then `gpt-6.3-astra` through `openai-codex`. None has a URL override.
  Successful live failover remains unverified.
  ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]
- **Long conversations:** Native compaction is set to `auto`. Through Brian's ChatGPT
  sign-in, Hermes asks OpenAI for an encrypted checkpoint first. Hermes can still
  summarize the active conversation as text when needed; its configured helper is
  GPT-6.1 Sol (`openai-codex`), with medium reasoning effort. This helper setting is
  separate from OpenAI's native encrypted checkpoints.
  ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/native_compaction.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/context_compressor.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/auxiliary_client.py]
- **Model switches:** Kimi and Sol don't get Astra's checkpoint. Kimi can use the
  shared text history, and Hermes can prepare a summary in the background near the
  trigger. Returning to Astra can reuse a compatible checkpoint still in that history.
  ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/codex_responses_adapter.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/prepared_compaction.py] ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]
- **Thresholds:** The global trigger is 60% of usable input space. Hermes's automatic
  adjustment starts standard Codex Astra and Sol at 85%.
  ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/auxiliary_client.py]
- **Desktop caveat:** A live settings refresh can use the explicit global percentage
  instead, with a 75% minimum for windows below 512,000 tokens. Switching models can
  carry the previous percentage into the new window. There are no per-model overrides.
  ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/tui_gateway/session_compression.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/context_compressor.py] ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]
- **Helper jobs:** chat titles and MCP run on Kimi K3.1. Vision uses GPT-6.3 Astra;
  voice chat uses Sol. ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml]
- **Skill curator:** configured for `claude-opus-5-5[1m]` through
  `claude-subscription-directsdk-experimental`, with saved effort `high`. The installed
  curator does not pass that per-helper effort on: it uses the global/model effort
  instead (currently `xhigh`). Successful Claude calls remain unverified.
  ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/curator.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/hermes_constants.py]
- **After-chat self-review** looks for skill edits and memory notes to propose.
  Its setting, `background_review`, isn't in config.yaml, so it uses
  the main model (Sol). ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml] ^[Brian, 2026-12-07]
- **`/review` reviewer:** GPT-6.3 Astra (`gpt-6.3-astra`, provider `openai-codex`),
  selected through `auxiliary.review`. Its saved effort is extra-high (`xhigh`), but
  the installed code does not pass that field on. With no delegation effort override,
  the reviewer inherits the parent chat's reasoning effort.
  ^[C:/Users/Hermes/AppData/Local/hermes/config.yaml] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/review_engine.py] ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/agent/subagents/config.py]
- **Scheduled jobs** use their own pinned model if they have one, else the main model.
  A pinned job gets no fallback. Heartbeat and Nightly backup are scripts with no model;
  Approval queue digest (paused) and Setup page check are agent-backed with no per-job
  model pin. ^[C:/Users/Hermes/AppData/Local/hermes/cron/jobs.json] ^[Brian, 2026-12-08]

## Rule files

| File | Where | Loads | Holds |
|---|---|---|---|
| SOUL.md | Hermes folder (Desktop: **Agent settings → Instructions**) | every chat | identity, tone, honesty, how to act, browser preferences |
| USER.md | Hermes folder `memories\` | every chat | who Brian is (1,375-character cap) |
| MEMORY.md | Hermes folder `memories\` | every chat | Hermes's own notes (2,200 cap; empty so far) |
| `AGENTS.md` | `C:\vaults` | every chat starting in `C:\vaults` | rules for the whole vault system |
| `<vault>\AGENTS.md` | each vault | when Hermes works in that vault | that vault's habits and evidence scope |
| `<vault>\SCHEMA.md` | each vault | once per conversation, at first wiki work | folders, page types, tags, citations, templates |
| `inbox\AGENTS.md` | inbox | when Hermes touches the inbox | capture and idea rules |
| Channel prompts | `config.yaml` | every message in that channel | pointers to the files above |

New vaults start from `_templates\vault-AGENTS.md` and `_templates\vault-SCHEMA.md`.
Rule files are never named `.hermes.md`, which would silently override AGENTS.md.
^[AGENTS.md] ^[_config-backup/SOUL.md]

**Wiki orientation:** read the vault's SCHEMA.md and index.md once per conversation,
at the first wiki work. Read recent log.md entries only for ingestion, linting, resuming
earlier work or questions about changes. Re-read these files only if they change or are
no longer in context; these top-level rules replace llm-wiki's orientation step.
^[AGENTS.md] ^[ai/SCHEMA.md]

SOUL.md requires checking Hermes behavior before documenting it here, in rules or skills,
or proposing a fix based on it: use a safe test or read the installed source unless
documentation covers the exact case. Anything unchecked must be labeled unverified.
^[_config-backup/SOUL.md]

## Vaults and the inbox

- **ai** is the only vault so far, covering AI and machine learning plus general technology
  (computers, phones, software, coding, networks and the internet), with open evidence scope.
  Planned, created when needed: pharmacy (closed), politics, music, forex, philosophy
  (with religion and biblical scholarship) and personal. Vaults never nest.
  ^[AGENTS.md] ^[ai/AGENTS.md]
- **inbox** holds captures waiting for triage, `_scratchpad.md` for ideas with no vault
  yet, `_idea-images\` for their images, and `pdf-tests\` (git-ignored) for staging and
  experiments. ^[AGENTS.md]
- **Four words:** capture (to the inbox), convert (a source into one Markdown file in a
  vault's `raw\`), ingest (build wiki pages), triage (sort and convert inbox items).
  Conversion, ingestion and triage wait for Brian's request. ^[AGENTS.md]
- **Ideas:** offer to file new ideas in a vault's `_ideas.md` or the inbox scratchpad;
  save only with Brian's OK. Check that vault's wiki (all vaults for scratchpad ideas),
  link related pages and tell Brian. Relevant ingests link their sources back under the
  idea; moving a scratchpad idea into a vault also needs his OK. ^[AGENTS.md]
- **Idea images:** dated, short-title files go in `_idea-images\` beside the idea file,
  embedded under the idea with a one-line description. Ideas and images stay outside the
  wiki until Brian requests ingestion; images move with the idea and go to `raw\assets\`
  on ingest. ^[AGENTS.md] ^[ai/SCHEMA.md]
- **Moving pages between vaults** needs Brian's OK. Copy cited sources and all referenced
  images from anywhere in `raw\`, including a paper's own `-assets` folder, preserving
  the folder layout; update `sources:` and image links, then repair navigation and lint
  both vaults. ^[AGENTS.md]

### Answers and sources

- **Use model knowledge for general questions:** no web lookup just because no wiki
  covers them. For vault topics, start with wiki pages, including approved cross-vault
  evidence the vault's scope allows. Open stored sources only for gaps or unclear points.
  ^[AGENTS.md]
- **Use the web when needed:** for current information, possibly outdated stored sources,
  or when Brian asks. A quick check is fine; a research project needs his request. Say
  whether the answer used the wiki, a stored source, model knowledge or the web, and cite
  only material actually opened. ^[AGENTS.md]
- **Answers stay in chat.** Do not file them in `queries\` or save web pages into `raw\`
  just to support an answer unless Brian asks. Tutoring still tracks demonstrated mastery
  and confusion in `_understanding.md`. ^[AGENTS.md]
- **Wiki improvements need approval:** finish the answer first, then propose any
  correction, missing detail or connection for the existing page it belongs on, with its
  source. Add it only when Brian says yes. ^[AGENTS.md]

## Skills

Load each skill once per conversation; reuse its text while it remains in context.
^[AGENTS.md]

- **llm-wiki** (v2.2.0, from Nous's skill catalog): builds and maintains each vault's
  wiki. Catalog skills don't update with `hermes update`: use the small **Update
  installed** button at the top of Capabilities → Skills (it updates every catalog skill
  at once), or the command line. ^[Brian, 2026-12-07]
- **paper-intake** (v1.4.0, Brian's own): brings papers into `raw\papers\`. TeX source
  first, otherwise PyMuPDF4LLM plus the lean fix. Never web_extract for papers. With no
  compiled bibliography, it keeps only the BibTeX entries the paper cites. It leaves the
  PDF alone when it is already the same file in `raw\papers\`. For arXiv papers it checks
  for a newer version and warns in its report if there is one; it never blocks.
  ^[_config-backup/skills/research/paper-intake/SKILL.md]
- **camofox-maintenance** (v1.0.0, Brian's own): checks the local service and browser
  when requested or when the plugin, service or tab fails. Routine step 5B and a single
  website refusing access don't call for it.
  ^[C:/Users/Hermes/AppData/Local/hermes/skills/web/camofox-maintenance/SKILL.md]
- **browser-ctrl-f-patch** (v1.3.0, Brian's own): maintains the local Desktop Browser
  search patch, release-by-release ports and reapply/remove procedures. Stable release updates replace the
  modified checkout, so the patch needs reapplying. The working patch and installers are
  in `C:\Users\Hermes\Projects\hermes-browser-find-data\install\`; identical copies sit in
  the skill's `assets\` and `scripts\`, so the nightly backup carries them to GitHub.
  ^[C:/Users/Hermes/AppData/Local/hermes/skills/software-development/browser-ctrl-f-patch/SKILL.md]
  ^[C:/Users/Hermes/AppData/Local/hermes/skills/software-development/browser-ctrl-f-patch/]
  ^[C:/Users/Hermes/Projects/hermes-browser-find-data/install/Install-Browser-CtrlF.cmd]
  ^[C:/Users/Hermes/AppData/Local/hermes/hermes-agent/hermes_cli/update_cmd.py]
- **Built-ins** (46 skills in all), including pdf and hermes-agent, stay as Nous ships
  them so updates keep arriving. Lessons about Brian's workflows go into
  his own skills. Every skill edit and memory write needs Brian's approval.
  ^[_config-backup/config.yaml] ^[_config-backup/SOUL.md]

## Scheduled jobs

- **Heartbeat:** 9 AM daily, script `heartbeat.py`, posts "Hermes still awake" with the
  time to `#reports`. When skill edits or memory notes are waiting for approval, it adds a
  "Waiting for your OK" line with the count and how to see them. It also copies waiting
  proposals into the proposals archive (see Backups). It waits up to three minutes for the
  network after the laptop wakes. ^[_config-backup/cron-jobs.json]
  ^[_config-backup/scripts/heartbeat.py]
- **Nightly backup:** 11 PM, script `vault-backup.py`, working folder `C:\vaults`. It
  mirrors config, SOUL.md, memories, scripts and skills into `_config-backup\` (never
  secrets), writes `cron-jobs.json` and `pdf-list.md`, then commits and pushes if anything
  changed. It also copies waiting proposals into the proposals archive. While the Browser
  Ctrl+F patch is installed, it first downloads new Hermes release tags so update checks
  still work (see Desktop Browser search). It posts to `#reports` after a push or a failure
  and stays quiet otherwise.
  ^[_config-backup/scripts/vault-backup.py]
- **Approval queue digest (paused):** does not run or post while paused. Its saved
  schedule is Sundays at 11 AM Eastern, with delivery to Discord's home channel
  `#reports` and the Desktop/Web sidebar Inbox, never Discord's `#inbox`. Its pre-run
  script, `pending_review.py`, unpacks every waiting skill edit and memory note, says who
  owns each skill (built-in, catalog, Brian's own, or new) and adds the rule files
  (SOUL.md, `C:\vaults\AGENTS.md`, each vault's AGENTS.md and SCHEMA.md). With nothing
  waiting it prints nothing and the AI run is skipped. When enabled, Hermes explains each item in
  plain English, says whether the rule files already cover it, flags edits to built-in
  skills (they stop getting Nous's updates) and recommends approve or reject. It reports
  only and never applies anything. Agent-backed, file tools only, no model pin. Text
  fields over 12,000 characters are cut with a notice.
  ^[C:/Users/Hermes/AppData/Local/hermes/cron/jobs.json]
  ^[_config-backup/scripts/pending_review.py]
- **Historical proposal review:** Brian starts it himself when enough proposals pile up;
  it isn't scheduled. It compares the saved archive with current rules and skills to
  spot repetition, overlap and ideas worth acting on. ^[Brian, 2026-12-14]
- **Setup page check:** daily at 10:30 PM Eastern, working folder `C:\vaults\ai`.
  `setup_check.py` compares settings, jobs, rules, prompts, scripts, skills and plugins
  with the last completed check. Hermes updates only this page and `ai/log.md`, keeps
  the diagram in step, and leaves the git commit to Nightly backup. It posts a short
  summary to `#reports`; no page change means no post. An unchanged setup prints nothing:
  the AI does not run and nothing posts.
  Agent-backed, llm-wiki skill, file tools only, no model pin. ^[Brian, 2026-12-08]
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
- **Proposals archive:** `_config-backup\proposals\` keeps dated copies of skill edits
  and memory notes waiting when the heartbeat or nightly backup runs. Approving or
  rejecting clears the live queue only; it leaves the archive untouched. One created
  and resolved between those runs isn't captured. ^[_config-backup/scripts/proposal_archive.py]

## Web services

- **Search:** OpenAI's built-in search, used by the main model. When a tool-side search
  is needed instead, Hermes falls back to free public services.
  ^[_config-backup/config.yaml]
- **Extract** (reading web pages): Firecrawl's free tier. Good for
  articles, not papers. ^[_config-backup/config.yaml]
- **Blocked public pages:** the built-in `blocked-page-recovery` skill checks for copies
  or another format. At step 5 (a real browser), `SOUL.md` sets the order: standard browser
  first, then Camofox if bot detection still blocks important information. An old copy won't
  do for current facts. Tell Brian if Camofox is unavailable.
  ^[_config-backup/skills/web/blocked-page-recovery/SKILL.md] ^[C:/Users/Hermes/AppData/Local/hermes/SOUL.md]
- **Logins:** when Brian is available, he signs in through the Desktop in-app browser.
  Never send private or login-protected links to third-party archives or readers. A saved
  Camofox login for recurring or unattended work needs Brian's explicit approval. Separate
  browser identities for scheduled jobs are off. ^[Brian, 2026-12-13]
  ^[C:/Users/Hermes/AppData/Local/hermes/SOUL.md] ^[C:/Users/Hermes/AppData/Local/hermes/plugins/camofox/README.md]

## Safety

- Command approvals are in smart mode: Hermes asks first only for commands it judges
  risky. Scheduled jobs never wait for an approval; a risky command in a job is refused.
  ^[_config-backup/config.yaml] ^[Brian, 2026-12-07]
- No action on money, accounts or identity without Brian. Secrets live only in Hermes's
  `.env`. The Webapp is private (Tailscale) and password-protected.
  ^[_config-backup/SOUL.md] ^[AGENTS.md]

## Not set up yet

Honcho (memory plugin), GBrain and Graphify, other model
API keys, an AI council, the nightly news job, the remaining vaults, the
PDF converter bake-off (MinerU, Docling, Marker balanced), the Desktop from Brian's own
account, and possibly a small always-on server. Update this page as each one lands.
^[Brian, 2026-12-03]

Related: [[index]], [[SCHEMA]], [[log]], [[concepts/agent-harnesses]],
[[summaries/harness-zero-2609-24974v1]] (research relevant to possible guided review;
not an installed feature).
