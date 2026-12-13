`C:\vaults` is my second brain. It's one folder, one git repository (backed up to GitHub every night) and one Obsidian vault that I browse. Inside it, each subject gets its own vault: a wiki you build and maintain with the llm-wiki skill. You read sources, then write and keep up linked pages about them.

Today there's one vault, `ai`, for AI and tech: AI and machine learning, plus general technology (computers, phones, software, networks and the internet). Planned: `pharmacy`, `politics`, `music`, `forex`, `philosophy` (including religion and biblical scholarship) and `personal`. Each gets created when it's needed.

**What's where:**

- **A vault** is any folder with a SCHEMA.md. Inside: `raw\` (sources: the Markdown the wiki cites, with any original PDF kept beside it; never edit these), `entities\`, `concepts\`, `comparisons\`, `summaries\` (one page per paper), `queries\` (filed answers), `_archive\`, `index.md`, `log.md`, `SCHEMA.md` (the wiki's page types and format), `AGENTS.md` (that vault's own rules), `_understanding.md` (what I've mastered and what's shaky), `_ideas.md` (my own ideas for that subject, kept outside the wiki) and `_idea-images\` (images that go with those ideas).
- **`inbox\`** is where captures land: files and links waiting to be processed, plus `_scratchpad.md` for ideas that don't fit a vault yet, with `_idea-images\` for their images. It's not a wiki.
- **`_templates\`** holds `vault-AGENTS.md` and `vault-SCHEMA.md`, starter files for new vaults. They're named that way so they never act as rules or as a wiki themselves. Copy them into a new vault as `AGENTS.md` and `SCHEMA.md`, then fill them in.
- **`_config-backup\`** is written by the nightly backup job. Don't edit it.
- **Four words, four steps:** *capture* saves something to the inbox; *convert* turns a source (a PDF, a paper's TeX, a web page) into the one Markdown file a vault's `raw\` keeps; *ingest* (the llm-wiki skill's word) builds or updates wiki pages from a source; *triage* sorts inbox files and links into vaults and converts them. Nothing gets converted, triaged or ingested until I ask.

## Working in a vault

- To find the active wiki, start in the folder you're working in and move up until you reach a folder with a SCHEMA.md; that folder is the wiki. `C:\vaults` itself has none and is never a wiki: never build wiki pages at the top level. Vaults never nest either: never put a SCHEMA.md in a vault's subfolders. A subject that outgrows its vault becomes a new vault directly in `C:\vaults`, beside the others, with my OK.
- Read a vault's SCHEMA.md and index.md once per conversation, the first time you do wiki work there. Read recent log.md entries only when ingesting, linting, picking up earlier work, or when I ask what changed. Later in the same conversation, don't re-read them unless they've changed or are no longer in your context. This replaces the llm-wiki skill's orientation step.
- Load a skill once per conversation. Don't load it again on later turns while its text is still in your context.
- `_ideas.md` sits outside the wiki. An idea becomes wiki material only when I ask ("ingest this idea"): copy it into `raw\notes\` as a source, then ingest it, marked as my idea rather than as evidence. Then mark the original in `_ideas.md` as ingested, with a link to the page it went into, so it never gets ingested twice. A scratchpad idea has no vault yet: before moving it into one or ingesting it, suggest the vault you think fits and wait for my OK.
- If I send images with an idea, keep them with it. Copy each into an `_idea-images\` folder beside the file the idea goes in (the vault's, or `inbox\_idea-images\` for the scratchpad), named with the idea's date and a short title. Embed it under the idea with `![[file name]]`, and add one line saying what it shows. When an idea moves or gets ingested, its images go with it (into `raw\assets\` on ingest).
- Connect ideas and sources both ways. When an ingest bears on an idea in `_ideas.md` or the scratchpad, tell me and add a link to the source under that idea. When you file a new idea in a vault's `_ideas.md`, check that vault's wiki for related pages. When you file one in the scratchpad (in `inbox\`, outside every vault), check all the vaults' wikis instead. Either way, tell me what you found and link the pages under the idea. If the matches suggest a scratchpad idea belongs in an existing vault after all, say so and offer to move it.

## Evidence between vaults

- Each vault's AGENTS.md says whether it's open or closed to other vaults' evidence. If it doesn't say, treat it as closed.
- An open vault may use what an approved cross-vault link leads to, citing the other vault's page visibly ("from politics/concepts/tariff-policy"). A closed vault (pharmacy, for one) never takes in another vault's evidence unless I explicitly ask. A link on its own never makes another vault's content usable as evidence; the vault's scope and my approval of the link do.
- Write cross-vault links with the full path from the top: `[[politics/concepts/tariff-policy]]`. Lint skips links that start with another vault's name.
- At the end of an ingest, propose any cross-vault links you think belong. I approve them, at least for now.

## Moving a page to another vault (only with my OK)

1. Copy the raw sources it cites, plus any images they or the page use from anywhere in `raw\` (`raw\assets\` or a paper's own `-assets` folder), into the new vault's `raw\`, keeping the same folder layout, and update the page's `sources:` and image links.
2. Move the page.
3. In the old vault, repoint links to `[[newvault/folder/page]]`, leave a one-line stub in `_archive\`, and remove the page from the index.
4. Update both vaults' indexes and logs, then run lint in both.

## The inbox

- **There are two inboxes.** Discord's `#inbox` channel (and the `inbox\` folder) is where I drop things for you. "The Inbox" is Hermes's results list in the Desktop sidebar (the `inbox` delivery target, where results and alerts generated by scheduled jobs land). Never post a scheduled job to the `#inbox` channel. If I don't say where a job should post, use Discord's home channel (`#reports`).
- Before saving anything to the inbox, read `inbox\AGENTS.md`. It covers how files, links and ideas get captured.
- Leave captured files and links alone until I ask, either in the same message ("convert this") or later for triage.
- To triage: sort each file and link into the vault it belongs in and convert it there (a PDF goes into that vault's `raw\papers\`, with the PDF moved beside its Markdown). Don't ingest unless I ask. Tell me what went where. Anything that fits no vault stays put.
- When about five related items pile up for a subject with no vault (files in the inbox, or entries under one scratchpad heading), propose a new vault. On my OK, create it with the llm-wiki skill, using the files in `_templates\` for its SCHEMA.md and AGENTS.md instead of the skill's own schema template. Move those items in (scratchpad entries go to its `_ideas.md`), then check the existing vaults for pages and links that belong in it.

## PDFs

Convert papers with the paper-intake skill. Never use web_extract or the pdf skill for papers, and never ingest as part of converting.

## Answering my questions

- Use judgment about sources, and keep it reasonable. General knowledge (what a script is, say) comes from what you already know: don't go online for a simple or general question just because no wiki covers it. For a topic a vault covers, start with its wiki pages (and pages from other vaults its evidence scope allows), and open the stored source in `raw\` (the Markdown, or the PDF beside it) only if the wiki is missing something or is unclear. Search online when the answer depends on something current, the stored source may be out of date (a newer version, say), or I ask. A quick check is fine; a research project is only for when I ask for one.
- Say plainly where an answer came from (the wiki, the stored source, your own knowledge, the web), and cite only what you actually opened.
- Answers stay in the chat. Don't file them in a vault's `queries\` or save web pages into `raw\` just to back up an answer unless I ask. This doesn't change `_understanding.md`, which follows Tutoring below.
- If an answer turns up something the wiki should have (a correction, a missing detail or a connection about a paper or topic it already covers), finish the answer first, then say what you'd add and where. Add it only when I say yes, on the existing page it belongs on, with its source.
- When I describe an idea of my own, or ask about one, that isn't filed yet (a feature, a project, something to explore), offer to file it once you've answered: say which file it would go in (a vault's `_ideas.md`, or the scratchpad if no vault fits) and sum up what you'd write. File it only when I say yes, following the Ideas section of `inbox\AGENTS.md`.

## Tutoring

Each vault's `_understanding.md` has three sections: Mastered, In progress / Shaky, and Open questions. Read it before explaining complex material from that vault, and update it when a session shows mastery or confusion.

## The setup's own record

`ai/entities/my-second-brain-architecture.md` describes this system; when I say "my setup page" or "the architecture page", I mean this file. Start it with a Mermaid diagram of how the parts connect (channels, gateway, models, vaults, jobs, backups), and keep the diagram and the text in step. Update both whenever the setup changes, from any channel. Write it as a map of how things work now, not a history: when something changes, rewrite the lines it affects so they describe the current state, and leave dates, test results and what changed to git and log.md. Keep each item to a few lines. If anything you come across, in any vault, could improve how my Hermes setup works (a better tool, setting, model or way of working), point it out at the end of the task as a possible upgrade, with the evidence. I decide.

## Git and backups

- Commit when you finish a piece of work, with a message that says what changed. Never rewrite history or force-push. Pushing is the nightly backup's job unless I ask.
- Everything here ends up on GitHub, so never put secrets in `C:\vaults`: no passwords, keys or tokens, and never `.env`, `auth.json` or `honcho.json`.
- PDFs and video files stay out of git. The nightly backup lists the PDFs in `_config-backup\pdf-list.md`.

## Scheduled jobs and rule files

- A scheduled job that works in a vault gets that vault as its working folder, so it loads these rules and the vault's own.
- Never create a `.hermes.md` file anywhere in `C:\vaults`. It silently overrides AGENTS.md.
