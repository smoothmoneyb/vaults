---
title: AI Wiki Schema
created: 2026-11-19
updated: 2026-11-19
type: summary
tags: [meta]
sources: []
---

# AI Wiki Schema

## Domain and location

AI and machine learning: research, models, agents, techniques, evaluations,
organizations, and practical applications. Refine this initial scope as sources arrive.

- Wiki root: `C:\vaults\ai`.
- Git repository: `C:\vaults`; the repository root is not the wiki root.
- All paths below are relative to the wiki root.
- Explicitly select this wiki when using the llm-wiki skill; if setting a task-local
  `WIKI_PATH`, use `C:/vaults/ai`. Do not move files to a default wiki location.
- Start each session by reading this schema, [[index]], and recent entries in [[log]].

## Structure and ownership

```text
ai/
|-- SCHEMA.md             Conventions, domain, and tag taxonomy
|-- index.md              Sectioned catalog of compiled pages
|-- log.md                Chronological action log
|-- raw/                  Layer 1: immutable source snapshots
|   |-- articles/         Articles and web clippings
|   |-- papers/           Research papers and PDFs
|   |-- transcripts/      Talks, interviews, and meeting notes
|   `-- assets/           Images and other source attachments
|-- entities/             Layer 2: people, organizations, products, and models
|-- concepts/             Layer 2: techniques and topics
|-- comparisons/          Layer 2: side-by-side analyses
`-- queries/              Layer 2: substantial saved answers
```

The schema is Layer 3: it governs the agent-maintained compiled wiki.
Empty leaf directories contain `.gitkeep` files so Git preserves the structure.
These placeholders are not sources or wiki pages.

## Conventions

- Content filenames: lowercase, hyphen-separated, no spaces.
  `SCHEMA.md` is the fixed control-file exception.
- Compiled pages and control documents begin with YAML frontmatter.
- Use path-qualified `[[wikilinks]]`, relative to the wiki root and without `.md`,
  such as `[[concepts/transformer-architecture]]`. Control links are [[index]],
  [[SCHEMA]], and [[log]].
- Each compiled page must have at least two valid outbound wikilinks. During
  bootstrapping, link to relevant control documents rather than nonexistent pages.
- Check existing pages before creating a new one. Add useful backlinks.
- Bump `updated` when editing a page; retain its original `created` date.
- Add every compiled page to the correct index section, alphabetically, with a
  one-line summary. Count only pages in the four compiled-content directories.
- Append an entry to the log for every wiki action, listing files created or changed.
  Log entries are append-only; its frontmatter date may be refreshed.
- On pages synthesizing three or more sources, append provenance markers such as
  `^[raw/articles/source-file.md]` to source-specific paragraphs. Single-source
  pages may rely on their `sources` frontmatter.
- Never fabricate facts, citations, source snapshots, or placeholder topic pages.

## Compiled-page frontmatter

```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | summary
tags: [from the taxonomy below]
sources: [raw/articles/source-name.md]
confidence: medium
# Optional when unresolved disagreements exist:
# contested: true
# contradictions: [concepts/other-page]
---
```

Required fields: `title`, `created`, `updated`, `type`, `tags`, and `sources`.
Use the type matching the directory; `summary` is also used by control documents.
An empty `sources: []` is appropriate for control documents, not factual research
pages. `confidence` is `high`, `medium`, or `low`; prefer medium or low for
single-source, fast-moving, or opinion-heavy claims. High requires corroboration.

## Raw-source capture and immutability

Keep source snapshots unchanged after capture. For a changed upstream source,
retain the old snapshot and capture a separately named version; do not overwrite it.
Corrections and synthesis belong in compiled pages.

Text snapshots begin with:

```yaml
---
source_url: https://example.com/source
ingested: YYYY-MM-DD
sha256: <SHA-256 of the body after the closing frontmatter delimiter>
---
```

Omit `source_url` for local or pasted material with no original URL. Compute hashes
with a tool over the saved body's exact bytes, excluding frontmatter. Compare the
URL and body hash on re-ingest: skip identical content and flag changed content.
For binary sources, preserve the original bytes and use a neighboring Markdown
record containing provenance and the binary file's SHA-256; label that hash scope.

## Tag taxonomy

Add a tag here before using it. The initial vocabulary is:

- Models and systems: `model`, `architecture`, `training`, `inference`, `agent`.
- Techniques and inputs: `optimization`, `fine-tuning`, `data`, `retrieval`, `multimodal`.
- Evaluation and responsibility: `benchmark`, `evaluation`, `alignment`, `safety`.
- People and organizations: `person`, `company`, `lab`, `open-source`.
- Analysis and maintenance: `comparison`, `meta`.

## Page thresholds and page shapes

- Create a page when its subject is central to one source or appears in at least
  two sources. Add to an existing page when the subject is already covered.
- Do not create pages for passing mentions or out-of-domain subjects.
- Entity pages: overview, dated facts, relationships, and sources.
- Concept pages: definition, supported knowledge, open questions, and related topics.
- Comparison pages: scope, dimensions in a table, qualified synthesis, and sources.
- Query pages: the question, a reusable answer, limitations, related pages, and sources.
- Split pages exceeding about 200 lines into linked subtopics.
- Archive fully superseded pages under `_archive/`, preserving their relative paths;
  remove them from the index, repair inbound links, and log the action.

## Updates and contradictions

1. Compare source dates and evidentiary quality; newer alone does not mean correct.
2. Preserve genuinely conflicting positions with dates and source references.
3. Set `contested: true`; add `contradictions` paths when separate pages disagree.
4. Flag unresolved disagreements for user review rather than silently resolving them.
5. Confirm scope before an ingest would modify ten or more existing pages.

## Navigation and maintenance

- Index sections: Entities, Concepts, Comparisons, Queries.
- Split a section after 50 entries. After 200 total entries, add `_meta/topic-map.md`.
- Lint for broken links, orphans, missing index entries, invalid frontmatter or tags,
  source hash drift, low confidence, contradictions, stale content, and large pages.
- Review content whose `updated` date trails a relevant newer source by over 90 days.
- After 500 log entries, rotate to `log-YYYY.md`, preserving older rotations without
  overwriting, and start a new log linked to the previous one.
- Raw snapshots and control documents are excluded from the compiled-page total.
