
# My second brain (architecture)

The cognitive and technical map of Brian's Hermes setup: why it exists, how Hermes works
under the hood, what is live today, and what is planned. Read this before answering a
question about the setup or writing "Implications for my setup". When it disagrees with
live settings, live settings win: say so and fix this page.

<!-- Automated check rule: setup_check.py updates live-state sections only. Never delete
or rewrite "Purpose & design thesis" or "Planned architecture"; only promote a planned
item to live once installed. Detailed UI plugins, patches, and script specs live in
[[entities/hermes-ops-and-customizations]]. -->

## Purpose & design thesis

Frontier LLMs reason well inside a single chat, but they are stateless: they lack true
episodic memory, continual learning across weeks, and a cumulative model of the person
they work with. This system compensates for those limits by turning **living, human-readable
Markdown files** (`C:\vaults`) and layered memory into an external brain continuously
maintained by one unified agent.

- **One brain, many rooms:** A single Hermes profile holds one unified understanding of
  Brian across all life and research domains (`ai` live; `pharmacy`, `politics`, `music`,
  `forex`, `philosophy`, `personal` planned), separated by vault folders and explicit
  evidence-scope rules rather than siloed bots.
- **Compiled knowledge over raw RAG:** Rather than rediscovering facts from scratch on
  every query, the agent compiles papers, articles, and ideas into cited, interlinked
  wiki pages (`llm-wiki`), keeping raw sources immutable.
- **Continual improvement loop:** Recurring lessons become versioned skills; `_understanding.md`
  (and eventually Honcho) tracks what Brian has mastered vs. where he is shaky so summaries
  and explanations stay calibrated; incoming AI research is evaluated directly against this
  page to propose evidence-based upgrades.
- **Readable files, human gates:** Plain text in Git is always the source of truth.
  Structural changes, rule/skill/memory edits, and irreversible actions require Brian's OK.

```mermaid
flowchart TB
    subgraph interfaces["Interfaces (Same Agent & History)"]
        discord["Discord (#inbox · #ai · #reports)"]
        desk["Desktop & Webapp (Tailscale HTTPS · Projects)"]
        cli["PowerShell CLI"]
    end

    subgraph runtime["Hermes Agent v1.0.8 Runtime (Windows · Hermes Account)"]
        core["Core Agent Loop & Prompt Cache<br/>Main: GPT-6.1 Sol · Fallback: Sol → Sonnet 5.5 → Astra<br/>Helpers: Kimi K3.1 (titles/MCP) · Astra (vision/review)"]
        orch["Orchestration Primitives<br/>delegate_task (subagents) · /moa · Cron Scheduler<br/>[Planned: LLM Council · OpenRouter diversity]"]
        learn["Continual Learning & Safety<br/>Skills (llm-wiki · paper-intake · 46 built-ins)<br/>After-chat review + approval gates + proposals archive"]
    end

    subgraph memory["Memory & Knowledge Stack"]
        t1["Tier 1 — Always-On State<br/>SOUL.md · USER.md (1.3k) · MEMORY.md (2.2k)"]
        t2["Tier 2 — Episodic History<br/>SQLite state.db + FTS5 keyword session_search"]
        t3["Tier 3 — User Modeling [NOT INSTALLED]<br/>Honcho plugin (semantic + dialectic Theory of Mind)"]
        t4["Layer 4 — Compiled Knowledge (C:\vaults)<br/>Git repo + single Obsidian vault · inbox + domain wikis<br/>_understanding.md + _ideas.md outside wiki"]
        t5["Retrieval & Mapping [NOT INSTALLED]<br/>GBrain (hybrid semantic MCP) · Graphify (paper maps)"]
    end

    gh[("Private GitHub Backup<br/>Nightly commit & push")]

    interfaces --> core
    core <--> orch
    core <--> learn
    core <--> t1
    core <--> t2
    core -. planned .-> t3
    core <--> t4
    t4 -. planned .-> t5
    t4 --> gh
```

## How Hermes works out of the box (core runtime)

Hermes is an open-source agent runtime (not a foundation model) running natively on
Windows under its own standard user account (`Hermes`). Its gateway starts at login and
serves Discord, the Webapp, and scheduled jobs from one unified profile.

- **Tier 1 memory (guaranteed context):** `SOUL.md` (identity/rules), `USER.md` (1,375-char
  profile), and `MEMORY.md` (2,200-char durable notes) load as a fixed snapshot at session
  start to preserve prompt caching. At capacity, native memory refuses writes rather than
  silently dropping old entries; here, writes wait for Brian's approval.
- **Tier 2 memory (cross-session history):** Every CLI, Desktop, Webapp, and Discord
  conversation is stored locally in `state.db` (auto-pruning off). The `session_search`
  tool queries past messages on demand via **SQLite FTS5** (exact/keyword full-text search,
  not semantic vector search).
- **Context files & compaction:** Startup loads `AGENTS.md` from the Git root (`C:\vaults`)
  down to the working directory; touching a subfolder progressively injects its `AGENTS.md`.
  Long chats use OpenAI's native encrypted compaction first on Codex models, falling back
  to LLM summarization (Sol, medium effort) when needed or across model switches.
- **Skills & self-review:** Procedural workflows live in `SKILL.md` files loaded once on
  demand. After chats, `auxiliary.background_review` (and the skill curator) can propose
  skill or memory improvements—gated here by manual approval and archived before decision.
- **Multi-agent primitives:** `delegate_task` spawns isolated child subagents (separate
  context window and terminal) that return clean summaries without cluttering the main
  chat. Built-in `/moa` runs parallel thinker models into one aggregator. Built-in Agents
  View (Bot Mode) supports separate agent profiles and serial group chats, left unused here
  to keep one unified model of Brian.