---
title: <Subject> Wiki Schema
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
type: meta
tags: [meta]
sources: []
---

# <Subject> Wiki Schema

<!--
Starter SCHEMA.md for a new vault. To use it: copy this file into the new vault
as SCHEMA.md, replace everything in <angle brackets>, delete the options that
don't apply, and delete this comment. The ai vault's SCHEMA.md is a filled-in example.
-->

## Domain and location

<What this vault covers, in a sentence or two.> Refine this initial scope as sources
arrive.

- Wiki root: `C:\vaults\<vault>`.
- Git repository: `C:\vaults`; the repository root is not the wiki root.
- All paths below are relative to the wiki root.
- Explicitly select this wiki when using the llm-wiki skill; if setting a task-local
  `WIKI_PATH`, use `C:/vaults/<vault>`. Do not move files to a default wiki location.
- When to read this schema, [[index]] and [[log]] is set in `C:\vaults\AGENTS.md` (Working in a vault).

## Structure and ownership

```text
<vault>/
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
|-- <extra>/              Layer 2: <optional folder this vault needs, e.g. experiments/ or songs/>
|-- queries/              Layer 2: substantial saved answers
`-- _archive/             Retired pages, kept at their old relative paths
```

The compiled wiki is the Layer 2 folders: the standard five plus any extra folder
listed above. Lint, the index and the page count cover all of them; lint skips
`_archive/`. Files marked "not part of the wiki" are never
indexed, linted or cited as evidence.

The schema is Layer 3: it governs the agent-maintained compiled wiki.
Empty leaf directories contain `.gitkeep` files so Git preserves the structure.
These placeholders are not sources or wiki pages.

## Conventions

- Content filenames: lowercase, hyphen-separated, no spaces.
  `SCHEMA.md` is the fixed control-file exception.
- Compiled pages and control documents begin with YAML frontmatter.
- Use path-qualified `[[wikilinks]]`, relative to the wiki root and without `.md`,
  such as `[[concepts/example-topic]]`. Control links are [[index]],
  [[SCHEMA]], and [[log]].
- Each compiled page must have at least two valid outbound wikilinks. During
  bootstrapping, link to relevant control documents rather than nonexistent pages.
- Check existing pages before creating a new one. Add useful backlinks.
- Bump `updated` when editing a page; retain its original `created` date.
- Add every compiled page to the correct index section, alphabetically, with a
  one-line summary. Count only pages in the Layer 2 directories.
- Append an entry to the log for every wiki action, listing files created or changed.
  Log entries are append-only; its frontmatter date may be refreshed.
- End every substantive paragraph of a compiled page with a provenance marker
  naming its source, such as `^[raw/papers/source-file.md]`, even when the page has
  only one source. Summary pages are the exception: they cover one source, so their
  `sources:` line is enough. A paragraph that rests on one of Brian's ideas from
  `raw/notes/` starts with "**Brian's idea:**" and cites the note, so it never reads
  as evidence.
- Never fabricate facts, citations, source snapshots, or placeholder topic pages.

## Compiled-page frontmatter

```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | summary <| extra type>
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

- <Theme>: `<tag>`, `<tag>`, `<tag>`.
- <Theme>: `<tag>`, `<tag>`, `<tag>`.
- Analysis and maintenance: `comparison`, `meta`.

<Aim for 10 to 20 tags in a few themed groups. Start small; it's easier to add a
tag later than to clean up one that was never needed.>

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
- <Extra page type, if any: one line on what each page holds.>
- Split pages exceeding about 200 lines into linked subtopics.
- Archive fully superseded pages under `_archive/`, preserving their relative paths;
  remove them from the index, repair inbound links, and log the action.

## Summary templates

<Keep the templates that fit this subject and delete the rest. Add any others it
needs, such as a book or argument template for politics or philosophy. Choose a
closing section if every summary should end the same way; the ai vault ends with
"Implications for my setup".>

Use the clinical template for clinical studies and the technical template for
research papers.

**Technical template**, sections in this order:

1. **Citation:** authors, year, venue or arXiv ID with version, and a link; say
   whether it's peer reviewed or a preprint.
2. **In plain English:** two or three sentences on what they did and why it matters.
3. **Problem:** the gap it addresses.
4. **Method:** how it works, with jargon explained.
5. **Results:** the key numbers, what they're compared against, and who ran the
   evaluation.
6. **Limitations:** the authors' own plus any you spot, and whether data and code
   were released.
7. **How it connects:** links to related pages, and where it agrees or disagrees
   with them.
8. **<Closing section, if any.>**

**Clinical template**, sections in this order:

1. **Citation:** authors, year, journal or preprint server, and a DOI or link; peer
   reviewed or not.
2. **Bottom line:** two or three sentences in plain English.
3. **Design:** the study type and its place in the evidence hierarchy, plus
   registration and funding.
4. **PICO:** population, intervention, comparison and outcomes. Primary outcome
   first; flag surrogate endpoints.
5. **Results:** absolute numbers with confidence intervals. For treatments, absolute
   risk reduction and NNT; for diagnostic tests, sensitivity, specificity and
   predictive values at a realistic prevalence.
6. **Bias and limitations:** risk of bias, conflicts of interest and dropouts.
7. **Applicability:** who it does and doesn't apply to.
8. **How it connects.**
9. **<Closing section, if any.>**

## Updates and contradictions

1. Compare source dates and evidentiary quality; newer alone does not mean correct.
2. Preserve genuinely conflicting positions with dates and source references.
3. Set `contested: true`; add `contradictions` paths when separate pages disagree.
4. Flag unresolved disagreements for user review rather than silently resolving them.
5. Confirm scope before an ingest would modify ten or more existing pages.

## Navigation and maintenance

- Index sections: Entities, Concepts, Comparisons, Summaries, Queries<, plus one
  for any extra folder>.
- Split a section after 50 entries. After 200 total entries, add `_meta/topic-map.md`.
- Lint for broken links, orphans, missing index entries, invalid frontmatter or tags,
  source hash drift, low confidence, contradictions, stale content, and large pages.
- Review content whose `updated` date trails a relevant newer source by over 90 days.
- After 500 log entries, rotate to `log-YYYY.md`, preserving older rotations without
  overwriting, and start a new log linked to the previous one.
- Raw snapshots and control documents are excluded from the compiled-page total.
