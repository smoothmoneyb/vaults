---
title: AI and Tech Wiki Schema
created: 2026-11-19
updated: 2026-12-12
type: meta
tags: [meta]
sources: []
---

# AI and Tech Wiki Schema

## Domain and location

AI and tech. AI and machine learning: research, models, agents, techniques, evaluations,
organizations, and practical applications. General technology: computers, phones,
software, networks and the internet. Refine this scope as sources arrive.

- Wiki root: `C:\vaults\ai`.
- Git repository: `C:\vaults`; the repository root is not the wiki root.
- All paths below are relative to the wiki root.
- Explicitly select this wiki when using the llm-wiki skill; if setting a task-local
  `WIKI_PATH`, use `C:/vaults/ai`. Do not move files to a default wiki location.
- When to read this schema, [[index]] and [[log]] is set in `C:\vaults\AGENTS.md` (Working in a vault).

## Structure and ownership

```text
ai/
|-- SCHEMA.md             Conventions, domain, and tag taxonomy
|-- index.md              Sectioned catalog of compiled pages
|-- log.md                Chronological action log
|-- AGENTS.md             This vault's behavior rules (not part of the wiki)
|-- _understanding.md     What Brian has mastered and what's shaky (not part of the wiki)
|-- _ideas.md             Brian's ideas for this subject (outside the wiki until he asks to ingest one)
|-- _idea-images/         Images that go with Brian's ideas (not part of the wiki)
|-- raw/                  Layer 1: immutable source snapshots
|   |-- articles/         Articles and web clippings
|   |-- papers/           Papers as Markdown, each original PDF beside it
|   |-- transcripts/      Talks, interviews, and meeting notes
|   |-- notes/            Brian's ideas, copied here only when he asks to ingest one
|   `-- assets/           Images and other source attachments
|-- entities/             Layer 2: people, organizations, products, and models
|-- concepts/             Layer 2: techniques and topics
|-- comparisons/          Layer 2: side-by-side analyses
|-- summaries/            Layer 2: one page per paper or other long source
|-- queries/              Layer 2: substantial saved answers
`-- _archive/             Retired pages, kept at their old relative paths
```

The compiled wiki is the five Layer 2 folders. Lint, the index and the page count
cover all five; lint skips `_archive/`. Files marked "not part of the wiki" are never
indexed, linted or cited as evidence.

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
  one-line summary. Count only pages in the five compiled-content directories.
- Append an entry to the log for every wiki action, listing files created or changed.
  Log entries are append-only; its frontmatter date may be refreshed.
- End every substantive paragraph of a compiled page with a provenance marker
  naming its source, such as `^[raw/papers/source-file.md]`, even when the page has
  only one source. Summary pages are the exception: they cover one source, so their
  `sources:` line is enough. A paragraph that rests on one of Brian's ideas from
  `raw/notes/` starts with "**Brian's idea:**" and cites the note, so it never reads
  as evidence.
- One exception: `entities/my-second-brain-architecture.md` describes Brian's live
  setup, so it cites the nightly copies in `C:\vaults\_config-backup\` and the rule
  files by their path from `C:\vaults` (for example `^[_config-backup/config.yaml]`), or
  Brian's own decisions as `^[Brian, YYYY-MM-DD]`, instead of raw snapshots. Lint
  doesn't flag those markers.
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
Use the type matching the directory; `summary` is only for pages in `summaries/`.
Control documents (SCHEMA, index, log) use `type: meta`.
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

A converted paper goes in `raw/papers/` as Markdown, with the original PDF beside it
under the same name. Its frontmatter adds `converted_with:` (`tex-source`,
`pymupdf4llm` or `marker`) and, for an arXiv paper, `arxiv:` with the ID and version.

`raw/notes/` holds copies of Brian's ideas, made only when he asks to ingest one.
Like every raw file, a note is never edited after capture.

## Tag taxonomy

Use only tags from this list. If none fits, propose a new tag at the end of the
ingest, and add it here only with Brian's OK. The vocabulary:

- Models and systems: `model`, `architecture`, `training`, `inference`, `agent`.
- Techniques and inputs: `optimization`, `fine-tuning`, `data`, `retrieval`, `multimodal`.
- Evaluation and responsibility: `benchmark`, `evaluation`, `alignment`, `safety`.
- People and organizations: `person`, `company`, `lab`, `open-source`.
- Analysis and maintenance: `comparison`, `meta`.
- General tech: `hardware` (computers, phones, devices), `software` (apps and operating
  systems), `networking` (the internet, Wi-Fi, home networks), `security` (privacy and
  cybersecurity), `coding` (programming, scripts and code).
- Personal relevance: `setup` (Brian's own second-brain setup and the tools in it),
  `healthcare` (AI in medicine and pharmacy).

## Page thresholds and page shapes

- Create a page when its subject is central to one source or appears in at least
  two sources. Add to an existing page when the subject is already covered.
- When it's a close call whether material deserves a new page or belongs on an
  existing one, ask Brian.
- Do not create pages for passing mentions or out-of-domain subjects.
- Entity pages: overview, dated facts, relationships, and sources.
- Concept pages: definition, supported knowledge, open questions, and related topics.
- Comparison pages: scope, dimensions in a table, qualified synthesis, and sources.
- Query pages: the question, a reusable answer, limitations, related pages, and sources.
- Summary pages: one per paper or other long source worth reading closely, built
  from a template below. Other pages link to the summary instead of repeating it.
- Split pages exceeding about 200 lines into linked subtopics.
- Archive fully superseded pages under `_archive/`, preserving their relative paths;
  remove them from the index, repair inbound links, and log the action.

## Summary templates

Use the clinical template for clinical studies, including AI tools tested on patients
or clinical data, and the technical template for everything else. Both end with
"Implications for my setup"; if there are none, say so in a line.

**Technical template**, sections in this order:

1. **Citation:** authors, year, venue or arXiv ID with version, and a link; say
   whether it's peer reviewed or a preprint.
2. **In plain English:** two or three sentences on what they did and why it matters.
3. **Problem:** the gap it addresses.
4. **Method:** how it works, with jargon explained.
5. **Results:** the key numbers, what they're compared against, and who ran the
   evaluation.
6. **Limitations:** the authors' own plus any you spot, and whether code and weights
   were released.
7. **How it connects:** links to related pages, and where it agrees or disagrees
   with them.
8. **Implications for my setup:** read `entities/my-second-brain-architecture.md` first.

**Clinical template**, sections in this order:

1. **Citation:** authors, year, journal or preprint server, and a DOI or link; peer
   reviewed or not.
2. **Bottom line:** two or three sentences in plain English.
3. **Design:** the study type and its place in the evidence hierarchy, plus
   registration and funding.
4. **PICO:** population, intervention (or the AI tool), comparison and outcomes.
   Primary outcome first; flag surrogate endpoints.
5. **Results:** absolute numbers with confidence intervals. For treatments, absolute
   risk reduction and NNT; for diagnostic tools, sensitivity, specificity and
   predictive values at a realistic prevalence.
6. **Bias and limitations:** risk of bias, conflicts of interest and dropouts; for AI
   tools, whether it was only tested on data much like what it was trained on.
7. **Applicability:** who it does and doesn't apply to; for AI tools, whether it was
   tested in real clinical work or only on past records.
8. **How it connects.**
9. **Implications for my setup:** read `entities/my-second-brain-architecture.md` first.

## Updates and contradictions

1. Compare source dates and evidentiary quality; newer alone does not mean correct.
2. Preserve genuinely conflicting positions with dates and source references.
3. Set `contested: true`; add `contradictions` paths when separate pages disagree.
4. Flag unresolved disagreements for user review rather than silently resolving them.
5. Confirm scope before an ingest would modify ten or more existing pages.

## Navigation and maintenance

- Index sections: Entities, Concepts, Comparisons, Summaries, Queries.
- Split a section after 50 entries. After 200 total entries, add `_meta/topic-map.md`.
- Lint for broken links, orphans, missing index entries, invalid frontmatter or tags,
  source hash drift, low confidence, contradictions, stale content, and large pages.
- Review content whose `updated` date trails a relevant newer source by over 90 days.
- After 500 log entries, rotate to `log-YYYY.md`, preserving older rotations without
  overwriting, and start a new log linked to the previous one.
- Raw snapshots and control documents are excluded from the compiled-page total.
