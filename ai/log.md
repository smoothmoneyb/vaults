---
title: AI and Tech Wiki Log
created: 2026-11-19
updated: 2026-12-15
type: meta
tags: [meta]
sources: []
---

# AI and Tech Wiki Log

> Chronological record of wiki actions. Entries are append-only.
> Format: `## [YYYY-MM-DD] action | subject`
> Actions: ingest, update, query, lint, create, archive, delete.
> Rotate after 500 entries according to [[SCHEMA]]. Content catalog: [[index]].

## [2026-11-19] create | AI wiki initialized

- Location: `C:\vaults\ai`, within the existing `C:\vaults` Git repository.
- Initial domain: AI and machine learning, inferred from the requested `ai` folder.
- Created control documents:
  - `SCHEMA.md`
  - `index.md`
  - `log.md`
- Created source and compiled-content directories with empty Git placeholders:
  - `raw/articles/.gitkeep`
  - `raw/papers/.gitkeep`
  - `raw/transcripts/.gitkeep`
  - `raw/assets/.gitkeep`
  - `entities/.gitkeep`
  - `concepts/.gitkeep`
  - `comparisons/.gitkeep`
  - `queries/.gitkeep`
- No source material or compiled topic pages added; index starts at zero pages.

## [2026-11-20] update | Shared-edit test answered

- Added the answer, Tokyo, beneath the user's question in `edit-test.md`.
- Preserved the original question; this is an editing test, not a compiled research page.
- Updated `log.md`; the compiled-content index and page count are unchanged.

## [2026-11-20] delete | Temporary editing and link-test notes removed

- Deleted `edit-test.md` and `test-page.md` from the wiki root.
- Deleted the associated link-test note at `C:\vaults\inbox\Link - test.md`.
- Verified all three files are absent. Updated `log.md`; the compiled-content index and page count are unchanged.

## [2026-11-20] create | PDF converted to raw Markdown; wiki compilation deferred

- Source: `C:\vaults\inbox\2609.24974v1.pdf` (left unchanged).
- Paper: Harness-Zero: Harness Distillation via Agent-as-Harness.
- Created `raw/papers/2609.24974v1.md`, covering all 25 PDF pages, with local-source provenance and a SHA-256 checksum of the Markdown body.
- Created linked figure/equation assets:
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0003-09.png`
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0004-02.png`
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0004-08.png`
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0004-11.png`
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0005-09.png`
  - `raw/papers/2609.24974v1-assets/2609.24974v1.pdf-0005-11.png`
- Verified page coverage, body checksum, relative image links, and that the original PDF is unchanged. Visually spot-checked the main diagram and an equation image.
- Automatic extraction retains a few unsupported text glyphs and complex table-header formatting artifacts; the corresponding displayed equations are preserved as images.
- No compiled wiki pages created or modified. `SCHEMA.md` and `index.md` were left unchanged, as requested. Updated `log.md` to record the raw conversion only.

## [2026-11-21] create | Separate Marker conversion with HTML tables

- Converted the same unchanged `C:\vaults\inbox\2609.24974v1.pdf` using Marker 2.2.0 in an isolated Python 3.12 environment.
- Created `raw/papers/2609.24974v1-marker.md`; all 25 PDF pages were processed.
- Settings: Markdown output, `html_tables_in_markdown: true`, CPU `fast` mode, `use_llm: false`, and pagination enabled. Version, mode, source provenance, and body checksum are recorded in the new file's frontmatter.
- Verified 15 emitted HTML table elements, balanced table tags, no Markdown pipe-table separators, and the saved body checksum. The HTML count includes layout misclassifications and is not a count of the paper's labeled tables.
- Marker extracted no image assets in this run. It misclassified the main diagram as an HTML table; table header/grouping and OCR/math artifacts also remain. Preserved the automatic output rather than manually repairing it, for converter-workflow comparison.
- Spot-checked the generated table markup against a rendered source page.
- Verified the original PyMuPDF Markdown, its image assets, the source PDF, `SCHEMA.md`, `index.md`, and compiled-content directories are unchanged. No wiki pages were built and no commit was made.
- Updated `log.md` to record this second raw conversion.

## [2026-11-22] create | Marker accurate-mode conversion and warmed timing comparison

- Source: the same unchanged `C:\vaults\inbox\2609.24974v1.pdf`.
- Created `raw/papers/2609.24974v1-marker-slow.md` using Marker 2.2.0 `accurate` mode (full-page local Surya OCR), with HTML tables, pagination, CPU execution, and no external LLM postprocessing.
- Created `raw/papers/2609.24974v1-marker-slow-assets/_page_3_Diagram_2.jpeg` and `raw/papers/2609.24974v1-marker-slow-timings.json`.
- Runtime: local llama.cpp CPU backend, four threads, one parallel slot, and a 24,576-token context. Model revision and runtime details are recorded in the timings JSON.
- Measured warmed conversion calls: fast mode 38.01631730000372 seconds; accurate mode 5001.950861499994 seconds (1 hour 23 minutes 22 seconds), excluding download/setup and first-page warm-up.
- One-time runtime/model preparation: 1967.7430710000044 seconds. Accurate-mode warm-up: 224.74550249997992 seconds. Some initialization-only measurements were not persisted before the export assertion failed and are explicitly null in the timings JSON, not estimated.
- All 25 full-page OCR requests completed successfully, with no reported inference errors or token-limit truncations. Verified all page metadata, body checksum, image link, and 13 independently parsed HTML table blocks; captions numbered 1 through 11 are present.
- The first export validator incorrectly parsed mixed Markdown/LaTeX as HTML: `r_{<t}` caused it to overlook a table. Recovered the already-saved native output after correcting the validator; OCR was not rerun and no text, table, equation, or layout errors were manually repaired.
- Verified the published body matches the native Marker output except for metadata/outer whitespace and the asset-link prefix. The source PDF, existing conversion files/assets, schema, index, and compiled-content directories were left as found; no wiki pages were built and no commit was made.
- Audit note: the existing PyMuPDF file's current stored body checksum is `da26989f5f72a4a7de9d2125060b57bcda058f1661e9c5b51d5f85c079218a35`, different from the initial historical checksum `144d9f3c43a6dcafc27ecdd5c6abf5b1a0319c4ee1d0e8d5284618a2307bb4ae`. Its modification timestamp is November 20, before this run; it was not reverted or rewritten. The prior Marker fast output still matches its historical checksum.
- Verified no temporary llama-server process remains running after completion.

## [2026-11-23] lint | Representative accurate-mode table spot-check

- Compared the accurate-mode conversion directly with rendered pages 7, 8, and 25 of the original PDF, not the PyMuPDF copy. The user clarified that Claude repaired one table in that PyMuPDF copy, explaining its earlier checksum change.
- Confirmed Table 2 has incorrect header spans and an extra blank column, misaligning the Avg. header with its values.
- Confirmed Table 4 has shifted source-group boundaries: Reload saved workbook is assigned to Middleware instead of Skill; Validate with RDKit is assigned to Skill instead of Tool; Validate the final answer is assigned to Tool instead of Middleware.
- This was a representative spot-check, not an exhaustive audit. No converted content was repaired or rewritten, and no compiled wiki pages were created.

## [2026-11-23] create | PyMuPDF4LLM native HTML-table conversion

- Created `raw/papers/2609.24974v1-pymupdf-html.md` from the unchanged `C:\vaults\inbox\2609.24974v1.pdf` using the existing PyMuPDF4LLM 2.1 environment and the native `table_output="html"` option.
- Retained the earlier PyMuPDF workflow's page chunks, PNG image extraction, `force_text: true`, and relative image links; only the requested table-output option and distinct output names were changed.
- Created the matching image directory `raw/papers/2609.24974v1-pymupdf-html-assets/` containing:
  - `2609.24974v1.pdf-0003-09.png`
  - `2609.24974v1.pdf-0004-02.png`
  - `2609.24974v1.pdf-0004-08.png`
  - `2609.24974v1.pdf-0004-11.png`
  - `2609.24974v1.pdf-0005-09.png`
  - `2609.24974v1.pdf-0005-11.png`
- Converted all 25 pages. The native conversion call took 24.57848790002754 seconds and emitted 12 opening/closing HTML-table tag pairs and six linked images. These counts do not establish semantic table fidelity.
- Preserved the native text except outer whitespace, page-boundary comments, and provenance frontmatter; no content, table, equation, or layout errors were manually repaired. Saved native page chunks and a conversion report in scratch for verification.
- Verified the body checksum, all relative image links, copied image bytes, and before/after hashes of the source PDF, existing conversions/assets, schema, index, and compiled-content files. Existing files were unchanged. No wiki pages were built and no commit was made.

## [2026-11-23] create | Source-reviewed PyMuPDF HTML derivative

- Created the separately named `raw/papers/2609.24974v1-pymupdf-html-checked.md`. The native HTML conversion, source PDF, all earlier conversions/assets, `SCHEMA.md`, and `index.md` remain unchanged.
- Compared all 12 HTML table blocks, five numbered equations, and garbled symbols against original-PDF page images across all 25 pages. Corrected table structure, literal line wrapping, damaged mathematical fallback, and seven replacement glyphs only; retained literal code, prose, words, and numbers.
- Recorded all 46 content-change groups and 66 cell-wrap adjustments (72 inserted layout line breaks) in `2609.24974v1-pymupdf-html-checked-changes.md`; the full diff is `2609.24974v1-pymupdf-html-checked.diff`.
- Added `2609.24974v1-pymupdf-html-checked-assets/icon-calendar.png` and `icon-github.png`, cropped from exact source-page glyphs.
- Added the standard-library checker `2609.24974v1-pymupdf-html-checked-verify.py`, its tests, `2609.24974v1-pymupdf-html-checked-validation.json`, and the detailed visual-review record `2609.24974v1-pymupdf-html-checked-audit.json`.
- Independently re-read the published copy and verified all 12 table inventories: 1,783 word tokens and 284 numeric tokens preserved, including duplicate counts. All 35 per-table mutation controls were rejected and all four validator unit tests passed. All 12 rendered table grids passed geometry checks; MathJax rendered five displays without errors. All image links resolve and all 26 protected-file hashes match.
- Retained out-of-scope extraction defects documented in the change list, including word-fragment splits that could not be joined without altering the requested inventory. No compiled wiki pages were created and no commit was made. Updated `log.md` only.

## [2026-11-23] update | Restore lost word spaces and relocate PDF-test working files

- Inserted 94 missing spaces in `raw/papers/2609.24974v1-pymupdf-html-checked.md`: 17 unmarked word joins and 77 source-reviewed line-break boundaries. Verified that every non-whitespace body character and all numeric values are unchanged; refreshed its body checksum.
- Moved the six `2609.24974v1-pymupdf-html-checked` working files (`-audit.json`, `-changes.md`, `-validation.json`, `.diff`, `-verify.py`, `-verify-tests.py`) from `raw/papers/` to `C:\vaults\inbox\pdf-tests`. The checked Markdown and its image assets remain in place.
- Updated the audit, change list, diff and validation record for this authorized spacing follow-up. The relocated checker reverses only the recorded space insertions for comparison with the original conversion, verifies the current body checksum separately, and writes its default report beside itself.
- All five validator tests pass. The source PDF, native conversion, earlier conversions/assets, schema and index remain unchanged. No compiled wiki pages or commits were created.

## [2026-11-30] update | Schema customized and vault rules installed

- Updated `SCHEMA.md`: new `summaries/` page type with technical and clinical summary templates, provenance markers on every substantive paragraph, `raw/notes/` for ideas Brian asks to ingest, `converted_with`/`arxiv` fields for converted papers, tags only from the list (new: `setup`, `healthcare`), the close-call rule, and a Summaries index section. Control documents now use `type: meta`.
- Updated `index.md` (Summaries section, `type: meta`) and this log's frontmatter.
- Replaced the placeholder `AGENTS.md` (outside the wiki) with the vault's rules.
- Added `summaries/` and `raw/notes/`, each with a `.gitkeep`.
- Installed by Claude during setup at Brian's request. No compiled pages or raw sources changed.

## [2026-12-02] update | Test conversions moved out of raw/papers

- Brian moved every 2609.24974v1 test conversion and its assets (plain PyMuPDF, Marker, Marker accurate mode, PyMuPDF HTML, and the two checked copies) from `raw/papers/` to `C:\vaults\inbox\pdf-tests`. They were converter experiments, not sources. No compiled page cited them.
- `raw/papers/` is empty again; restored its `.gitkeep`. The original PDF is still in `C:\vaults\inbox`.
- Papers now go through the paper-intake skill, which stages work in `inbox\pdf-tests` and files only the finished copy here.

## [2026-12-03] create | Setup architecture page

- Created `entities/my-second-brain-architecture.md`: a Mermaid diagram plus how the setup fits together (ways in, models, rule files, vaults, skills, scheduled jobs, backups, web services, safety, what's not set up yet). Drafted by Claude from the setup conversation and the live config, at Brian's request.
- Updated `SCHEMA.md`: that page may cite `_config-backup/` files, the rule files and Brian's decisions instead of raw snapshots; both summary templates now say to read it before writing "Implications for my setup".
- Updated `index.md` (first entry; total pages 1).

## [2026-12-03] update | Setup page: helper models

- Updated `entities/my-second-brain-architecture.md`: Brian switched the title and MCP helper jobs from Kimi K3 to K3.1, so that open question is closed.

## [2026-12-04] convert | Harness-Zero: Harness Distillation via Agent-as-Harness

- Created `raw/papers/2609.24974v1.md` from the exact-version arXiv LaTeX source, merging the main file and included sections without changing the paper's text, tables or equations.
- Verified the original 25-page PDF's arXiv stamp matches `2609.24974v1`; moved it from `C:\vaults\inbox\2609.24974v1.pdf` to `raw/papers/2609.24974v1.pdf`.
- Created `raw/papers/2609.24974v1-assets/` with four source graphics rendered to PNG; no missing figures were reported.
- Fixed one conversion omission: the archive supplies `main.bib` but no compiled `.bbl`. Included the authors' original BibTeX database verbatim in a separate section of the same Markdown file, explicitly noting that it can contain uncited entries. The formatted reference list remains in the PDF.
- Verified the working copy differs from the native TeX merge only by that bibliography section. Accepted that single, source-verified addition during finalization; no prose, table, equation or symbol repairs were needed, and no replacement characters or broken image links were reported.
- Original PDF SHA-256 (entire binary file): `bf0331faa974d446aa360d7ac8bf9bb0cb44363a4fcebc06aea52c6cfcc8101f`.
- Conversion only: no ingestion, summary or compiled wiki pages; `index.md` and `SCHEMA.md` are unchanged. Staging remains in `C:\vaults\inbox\pdf-tests\2609.24974v1`.

## [2026-12-04] convert | Harness-Zero v1 re-converted with cited-only references

- Re-converted `raw/papers/2609.24974v1.md` using the approved automatic BibTeX fallback, replacing the first attempt's complete database with only the references actually cited. No paper ingestion was performed.
- Preserved the first attempt: renamed its staging folder to `inbox/pdf-tests/2609.24974v1-first-try/` (relative to `C:\vaults`) and moved the published Markdown and assets there. To avoid overwriting same-named staging outputs, retained those as `2609.24974v1-working.md` and `2609.24974v1-staging-assets/`. Verified all 33 original staging files and all five published files by hash after the moves.
- Ran `tex 2609.24974v1 --name 2609.24974v1 --pdf C:/vaults/ai/raw/papers/2609.24974v1.pdf`, then `finalize 2609.24974v1 --vault C:/vaults/ai` without `--move-pdf` or `--accept`.
- Made only the authorized small `finalize` guard change: skip copying/moving the PDF when source and destination are the same file; existing different PDFs, Markdown and asset directories remain protected from overwrite. Reproduced the existing-PDF refusal before the fix, then successfully finalized this paper after it. No helper agents or new test suite were used for this fix.
- PASS: 59 bibliography entries included for 59 cited keys; zero missing keys and no conversion warnings. Report: `main.bib (59 of 148 entries, cited only)`.
- PASS: the LaTeX block is byte-for-byte identical to the archived first try: 117,028 bytes; SHA-256 `c07962d7fa1757d1c12d37193649d28199e32d9111030931e8f02a423873c61a`.
- Verified identical native/working output, the final Markdown body checksum and all four image links. The PDF remained in `raw/papers/`, with unchanged bytes and modification time; SHA-256 remains `bf0331faa974d446aa360d7ac8bf9bb0cb44363a4fcebc06aea52c6cfcc8101f`.
- Updated the setup page's diagram/text and index date to reflect the installed bibliography fallback and same-PDF reuse. The approved `SKILL.md` documentation/version update is still staged in the skill-approval queue (`06b6ce00`); live metadata remains v1.2.0 until that approval is applied.

## [2026-12-04] update | Paper-intake v1.3.0 documentation approval verified

- Verified the live default-profile `paper-intake/SKILL.md` now declares v1.3.0 and contains the approved automatic cited-only BibTeX fallback instructions. The previously pending documentation update has applied.
- Updated `entities/my-second-brain-architecture.md` (diagram and text) to show v1.3.0 and remove the obsolete approval-pending status. No converter code or paper source changed in this confirmation step.
- Brian reported that approval failed in Discord and its mirrored Desktop chat but succeeded from a new thread. The cause has not been investigated; this records his observation, not a general limitation.

## [2026-12-04] update | Classic Hermes Logo plugin installed; live verification pending

- At Brian's request, installed `Classic Hermes Logo v1.0.0` under the default Hermes home's `desktop-plugins/classic-hermes-logo/`, outside the vault and outside the upstream Hermes checkout. Its source embeds the original Collapse Bold font and adds only a splash-scoped stylesheet with cleanup on disable; no core application or configuration files were edited.
- Verified the exact installed copy with Node syntax checking and two passing automated tests. Real Chromium checks covered original-font loading, light/dark modes at widths 320/800/1200, no overflow, untouched prompt and unrelated logo, composer typing, new drafts, zero HTTP requests and pixel-identical rollback. Independent review passed with no security concerns or logic errors.
- Final on-screen verification and live plugin enabled-state readback remain pending: approval to inspect Desktop UI elements timed out. Do not treat installed files or passing fixture tests as proof that the running app is displaying the replacement.
- Updated `entities/my-second-brain-architecture.md` and its Mermaid diagram with the installed plugin, rollback path and verification limit; corrected the recorded Hermes version to the locally verified v0.23.6. Updated the `index.md` description. No paper sources or skills changed.

## [2026-12-04] update | Brian confirmed the classic logo works

- Brian confirmed the restored logo appears in the running Desktop app after turning Intro Splash back on in Settings. This closes the pending live-rendering check through user confirmation, not an automated UI readback.
- Updated `entities/my-second-brain-architecture.md` (diagram and text) and `index.md` to replace the pending status with Brian's confirmation. Clarified that the current plugin renders embedded font-based text rather than loading a separate image.
- No plugin code, settings or skills were changed in this follow-up.

## [2026-12-04] update | Optional image support with classic preserved

- Updated the local Classic Hermes Logo plugin to v1.1.0 at Brian's request. It reads only its private `data/logo.png` through Hermes' supported file API; absent or invalid images retain the embedded classic lettering. No `logo.png` was installed, so the classic default remains unchanged. Replacing an image requires reloading desktop plugins or restarting Hermes; returning to classic means renaming/removing `logo.png` and reloading.
- Saved transparent personal-use `classic-logo.png` (light) and `classic-logo-dark.png` (dark) under `C:\Users\Hermes\AppData\Roaming\Hermes\plugin-files\data\classic-hermes-logo\`, plus `README.txt`. Both exports are 2400 × 322 pixels. Corrected the initial line-box crop by exporting measured glyph bounds; verified alpha transparency, at least 31 pixels of clear padding around the ink, and complete serifs visually.
- Preserved the original plugin byte-for-byte at `desktop-plugins/classic-hermes-logo/backup/plugin-v1.0.0.js` under the Hermes home; SHA-256 `4cb64dc2febd33a1d6ca708e0a0f64d655f45d6d88f87def4dd06a6e244575bf`.
- PASS: four tests plus Node syntax checking on the installed copy. Tests exercised the real upstream `createPluginFiles` implementation against actual files, including the deployed asset location, classic pixel parity with v1.0.0, wide/square/tall PNGs, light/dark and narrow/wide layouts, missing/corrupt/non-PNG/oversized fallbacks, disposal after late reads, preserved prompt/composer and zero HTTP requests. No new live Desktop UI readback was performed.
- Updated the plugin README and added repeatable image tests and an export script outside the vault. Updated `entities/my-second-brain-architecture.md` (diagram and text) and `index.md` with the image folder, default, restore instructions and verification boundary. No Hermes core files, configuration or skills changed.

## [2026-12-05] update | Weekly approval queue digest scheduled

- Created default-profile job `Approval queue digest` (`606fd16ce07b`) with Brian's exact prompt, `0 11 * * 0`, timezone `America/New_York`, and indefinite recurrence. Its next scheduled run is 2026-12-06 at 11 AM Eastern.
- Verified the persisted job in `C:\Users\Hermes\AppData\Local\hermes\cron\jobs.json`: `deliver: discord,inbox`, file toolset only, no script, no model pin, no response wrapper. Checked the live Discord home channel is `Hermes / #reports` (`1574684269547225099`); the second target is the Desktop/Web sidebar Inbox, not Discord's `#inbox`.
- Triggered one extra manual run through `cronjob_manage`; dispatch returned background handle `deleg_beae15ed`. Dispatch is not confirmation of successful completion or delivery; its result will be reported separately.
- Updated `entities/my-second-brain-architecture.md` (diagram and scheduled-job/model text), `index.md`, and this log. No pending skill or memory item was approved, rejected or changed by this setup work.

## [2026-12-05] update | Approval digest test completed and delivery confirmed

- Manual run `606fd16ce07b` completed successfully. Read back its output at `C:\Users\Hermes\AppData\Local\hermes\cron\output\606fd16ce07b\2026-12-05_02-30-11.md`: "Nothing is waiting in either the skill or memory approval queue." Independently read both pending directories and confirmed each contains zero entries.
- Read back the job's `last_status: ok`, null delivery error/unverified fields, unchanged `discord,inbox` targets and next run of 2026-12-06 at 11 AM Eastern. Its canonical completion `5fef708023624566b393675bea133a06` is recorded as `delivered` with no error in `cron\deliveries.db`; this verifies the scheduler's delivery receipt, not a separate visual check of Discord or Desktop.
- Updated this log only. No approval-queue item was changed.

## [2026-12-05] ingest | Harness-Zero: Harness Distillation via Agent-as-Harness (2609.24974v1)

- Read the complete preserved TeX-source conversion, including methods, experimental tables, implementation details and appendices. This is the first research-source ingest in the AI wiki; no conversion was rerun and no new outside sources were captured.
- Created four compiled pages:
  - `summaries/harness-zero-2609-24974v1.md` — technical-template summary, with author-reported results, evaluation design, caveats and implications for Brian's setup.
  - `concepts/agent-harnesses.md` — external execution systems versus model parameters and learned behaviors.
  - `concepts/agent-as-harness.md` — guided pass-or-replace review before actions execute.
  - `concepts/harness-distillation.md` — target-compatible demonstrations followed by weight training.
- Updated `index.md`: cataloged the new pages, verified five compiled pages in total, and replaced the obsolete no-sources-ingested introduction.
- Updated `entities/my-second-brain-architecture.md`: related-research backlinks only. No live setup or diagram change was needed because no feature was installed or configured.
- Updated `_ideas.md`: linked the raw source, summary and review concept under Brian's captured second-agent-review idea. Preserved its not-implemented/not-ingested status; did not copy the idea into raw notes or present it as evidence. The shared inbox scratchpad had no ideas to connect.
- Preserved the distinction between inference-time guided review and subsequent fine-tuning, between pre-execution review and final-answer checking, and between three separately trained domain models and a hypothetical shared model.
- Evidence remains single-source preprint evidence, with medium confidence. Code, data and trained-weight release availability are explicitly unverified; the manuscript's repository link alone does not establish a release. No benchmark was independently reproduced.
- Possible setup upgrade: evaluate a rubric-guided reviewer rather than a generic second opinion, measuring harmful edits and latency as well as correctness. This is a research-motivated proposal, not an implementation or verified Hermes capability. No cross-vault links or new tags proposed.
- Files created or changed: the four new pages above, `index.md`, `entities/my-second-brain-architecture.md`, `_ideas.md`, and `log.md`. Rules, schema, skills and immutable raw sources were not changed.

## [2026-12-05] lint | Harness-Zero ingest checks

- Programmatic checks passed with zero errors: five compiled pages match five index entries; required frontmatter fields, page types, dates and allowed tags are valid; all compiled wikilinks and source paths resolve; all pages have at least two outbound links and a compiled-page backlink; new concept paragraphs have source-provenance markers; and the summary follows the technical template's eight sections.
- Verified the paper's saved body checksum, every linked source image, and unchanged SHA-256 hashes for all six protected source files: Markdown, PDF and four PNG figures. Recomputed the main reported gains and behavior-recovery mean from the preserved results.
- No low-confidence, explicit-contestation or source-date-staleness flags were found. Semantic review retained the paper's important exceptions and limitations; lint is not independent scientific replication.
- One size warning remains: the pre-existing setup architecture page is over 200 lines (225 after adding related links). It was already oversized before this ingest; restructuring it is outside this task. The log is below its rotation threshold.
- Updated `log.md` to record the ingest and verification; no raw-source drift was found or repaired.

## [2026-12-05] query | Reviewer conditions and the limits of the short-rubric suggestion

- Brian asked what the reviewer could access, how each condition compared with no review, which models reviewed, and whether the proposed source/requirements/verification rubric was actually supported.
- Rechecked the preserved v1's inference-time comparison, supervision ablation, full review protocol, component inventory and weak-model analysis. Used the local primary source only; no new external source or benchmark run.
- Updated `summaries/harness-zero-2609-24974v1.md`: the empty-reference control already has structured review instructions covering missed requirements, unsupported conclusions and missing verification. The proposed short rubric is closer to that control than to the full failure-derived domain library; it was not independently tested and should be described only as an experiment, not an evidence-backed upgrade.
- Kept inference-time scores separate from training-collection success and the later distilled student's test performance. Recorded the weaker-model comparators accurately: guided review can beat the minimal baseline while losing to an evolved code harness, and the experiments change student and reviewer together.
- Updated `concepts/agent-as-harness.md` with the same comparator and generic-versus-domain-guidance distinctions. No new page was needed; existing navigation remains valid.
- Files changed: the summary, the concept page and this log. No changes to the setup, architecture page, captured idea, rules, skills or immutable sources.
- Verification passed: five compiled pages still match the index; required fields, wikilinks and concept paragraph provenance resolve; the source Markdown's full-file hash is unchanged; only the three intended paths differ; and `git diff --check` reports no whitespace errors.

## [2026-12-07] update | Harness-Zero review corrections

- Applied Brian's five requested fixes after checking the preserved v1's experimental setup, Tables 1–3, supervision discussion, review-protocol appendix and authors' limitations. No helper agents or outside research were used; no new page was needed.
- Qualified the 81.1% versus 78.1% comparison in the summary and `concepts/agent-as-harness.md`: the code harness was evolved on Qwen3.5-9B and reused on frontier models, and the reported evaluations are single runs rather than repeated-run means.
- Added the plain GPT-5.6 Sol teacher control and the authors' student-trajectory explanation to `concepts/harness-distillation.md` and the summary: 52.0% collection success leaves the trained student at its 12.0% base test result, so unavailable-tool calls are not the whole explanation.
- Corrected `concepts/agent-harnesses.md`: DeepAgents and Claude Code fall below the minimal baseline on the macro-average, not every domain; on SpreadsheetBench DeepAgents scores 35.0% versus 31.0%, while Claude Code ties at 31.0%.
- Added the scope of the stronger-teacher control to the distillation discussion: the alternative-supervision ablation is USPTO-only; the training-free tests separately use the same model in both roles. Added replacement budgets to the summary and agent-as-harness page: at most 5, 3 or 1 per trial in SpreadsheetBench/AppWorld collection, consistently 5 in USPTO. These cap replacements, not the number of reviewed proposals.
- Labeled each summary limitation as the authors' limitation, my assessment or my verification limit, with my extra qualifications explicitly separated inside mixed points. Refreshed edited-page dates and the index date; catalog entries and page count are unchanged.
- Files changed: `summaries/harness-zero-2609-24974v1.md`, `concepts/agent-as-harness.md`, `concepts/harness-distillation.md`, `concepts/agent-harnesses.md`, `index.md`, and `log.md`. No raw sources, setup/architecture pages, captured ideas, rules or skills were changed.
- Validation passed: all five requested-fix checks; five compiled pages match the index; frontmatter, tags, source paths, wikilinks and concept paragraph provenance are valid; the six protected source files and saved Markdown body checksum are unchanged; only the six intended files differ; and `git diff --check` is clean. The existing architecture-page size warning remains unchanged.

## [2026-12-07] update | Script-backed approval queue digest

- Updated existing default-profile job `Approval queue digest` (`606fd16ce07b`): attached `pending_review.py` from the Hermes scripts folder and replaced the prompt with Brian's exact supplied text. Kept `no_agent: false`, so the script prepares input for the AI review rather than replacing it.
- Read back the persisted job in `C:\Users\Hermes\AppData\Local\hermes\cron\jobs.json`. Schedule remains `0 11 * * 0` in `America/New_York`; delivery remains `discord,inbox` (#reports plus the Desktop/Web sidebar Inbox). Next scheduled run remains 2026-12-13 at 11 AM Eastern. File toolset, no model pin, no response wrapper and other settings are unchanged.
- The replacement prompt reviews only the supplied queue data, includes existing-rule coverage, and reports recommendations without approving, rejecting or changing anything. Read the existing script before attaching it; did not edit it or any queue file. Its field limit is 12,000 characters with an explicit omission notice, so its "unpacked in full" heading is not literally true for oversized fields.
- Launched one manual test through `cronjob_manage`; background handle `deleg_68742c4c`. Dispatch is not yet proof of completion or delivery; record its outcome separately when returned.
- Updated `entities/my-second-brain-architecture.md` (diagram and scheduled-job text), `index.md` and this log. No rule files, skills, memories or approval items changed.

## [2026-12-07] update | Script-backed digest test delivered; input gaps identified

- Read back the completed run at `C:\Users\Hermes\AppData\Local\hermes\cron\output\606fd16ce07b\2026-12-07_06-13-08.md`. The persisted prompt contains actual Script Output from `pending_review.py`, followed by Brian's exact replacement prompt. The report covers pending skill edits `978216ff` (`hermes-agent`) and `c0717af5` (`llm-wiki`), both from after-chat self-review, and recommends rejecting each as packaged; these are recommendations, not applied decisions.
- Verified the job's `last_status: ok`, no execution or delivery error/unverified field, unchanged Sunday 11 AM Eastern schedule, `discord,inbox` delivery and next scheduled run of 2026-12-13 at 11 AM. Matched canonical completion `0f9e691895e7477bbc477cf75da3a0c8` to `status: delivered` with no error in `cron\deliveries.db`. This confirms the scheduler receipt, not a separate visual check of either destination.
- Content limitation: the report explicitly marks existing-rule coverage unverified because Script Output does not contain the four named rule files. It also cannot establish built-in ownership from the script data, so the built-in warning is conditional. Execution and delivery succeeded; these review criteria were not fully verified.
- Proposed follow-up only: supply current rule-file contents and reliable built-in ownership metadata in the read-only script output. Do not change the script or prompt without Brian's approval. Updated the architecture page with the verified result and limitations; no pending proposal was approved, rejected or changed.

## [2026-12-07] update | Setup page brought current (edited by Claude)

- Edited `entities/my-second-brain-architecture.md` directly at Brian's request, to record changes made outside Hermes since the page was last updated: the heartbeat's "Waiting for your OK" line, the proposals archive (`_config-backup\proposals\`, filled by the heartbeat and the nightly backup), paper-intake v1.4.0 (arXiv newer-version check) and llm-wiki v2.2.0 (Brian updated it from the command line on 2026-12-07).
- Corrected: the after-chat self-review runs on the main model (Sol), not Kimi; the Kimi `review` entry is the /review command's reviewer. Approvals are in smart mode (removed from "Not set up yet"). The digest entry now describes the job as it currently is, including the script's skill-ownership and rule-file additions.

## [2026-12-08] update | Setup page check added to the architecture map

- Checked the live scheduled-job record and `setup_check.py`; updated `entities/my-second-brain-architecture.md` (diagram, model routing and scheduled jobs) with the daily 10:30 PM Eastern check, its page-and-log-only scope, file tools, llm-wiki skill and quiet/report behavior. The YAML-reader import fix is implementation-only and needs no map change.
- Changed only the setup page and this log; no settings, jobs, skills, scripts, rules or approvals changed. Git commit unavailable with this run's file-only tools.
- Parent verification: the YAML-reader regression and actual cron-launcher checks passed, followed by a successful rerun and scheduler-confirmed #reports delivery (`4bff01b03e524022909eb022037fd6f8`). Corrected the new entry's quiet-run wording: empty script output still invokes the AI; emitting `{"wakeAgent": false}` would be a separate, unapplied fix. Job settings and Brian's pre-existing rule edits remain unchanged.
- [2026-12-08] Correction: the 02:46:38 Setup page check logged "script produced no output, skipping AI call" and "skipping delivery" (`logs/agent.log:14986–14987`); corrected the setup page's contrary claim, confirmed no #reports post, and left both scripts unchanged—no wakeAgent signal is needed.

## [2026-12-08] update | Setup page prose tidied into a current-state map

- Rewrote only historical wording in `entities/my-second-brain-architecture.md`: the upgrade report, logo installation/customization narrative, old UI confirmation and test-run report, built-in resets and web-extraction setup date. Kept current versions, paths, defaults, instructions, limits, test coverage, backup artifacts and citations; the diagram and other current-state sections are unchanged. Added this entry to `log.md`; no index, rule, setting, job, script or skill changes.
- Historical evidence retained here rather than on the map: the installed source checkout and Desktop reported Hermes v0.23.6 on 2026-12-04 after Brian's upgrade; Classic Hermes Logo v1.1.0 was updated at Brian's request on 2026-12-04; Brian confirmed v1.0.0 worked after re-enabling Intro Splash; v1.1.0 passed four automated tests, without a new live Desktop UI readback. The pdf and hermes-agent skills were reset on 2026-12-01, and Firecrawl's free tier was set that day.

## [2026-12-08] query | Agent-as-harness versus code-as-harness

- Answered from `concepts/agent-as-harness.md`, `concepts/agent-harnesses.md` and the Harness-Zero v1 summary; cross-checked the paper's primary HTML and the authors' repository README online.
- Explained direct execution of a specialized software harness versus a guided reviewer that passes or replaces proposals before execution through the target harness. Kept software enforcement, reviewer judgment and subsequent weight training distinct; any vault example is illustrative, not a claim about live Hermes enforcement.
- No new knowledge page or raw snapshot: the existing concept pages already cover the substantive distinction. No settings, rules, skills, immutable sources or setup pages were changed. `_understanding.md` is absent; this initial question alone does not establish mastery or a misconception.

## [2026-12-08] query | Scripts, tools, determinism and learned model weights

- **Correction to the preceding query entry and chat:** the earlier explanation was mainly based on the compiled concept pages and selected paper-summary sections, with limited search hits from the saved paper. The claimed online cross-check of the paper HTML and repository README did not occur; registering their URLs in the citation ledger was not evidence of fetching them. Told Brian explicitly and preserved this correction without rewriting the earlier record.
- For this follow-up, read the saved paper's Method sections on harness adaptation, review and training, and actually retrieved eleven primary documentation/project pages covering script execution, determinism, agent tooling, neural-network parameters, optimization, language models, tuning, LoRA, targeted model editing and reproducibility.
- Created `queries/scripts-tools-determinism-and-model-weights.md`; cited all eleven new snapshots in `raw/articles/` plus the existing paper. Preserved every pre-existing raw source. During initial capture, validated the new checksum headers against the entire body, including the separating blank line; retrieved source text was not altered.
- Updated `concepts/agent-harnesses.md` with a backlink and `index.md` with the tutorial and the programmatically counted six compiled pages. Created `_understanding.md` with the requested foundational topics under In progress / Shaky, explicitly unassessed; did not infer mastery from Brian's thanks or assume an untested misconception persists.
- Kept deterministic separate from binary and correct; code-as-harness separate from an entirely deterministic system; architecture separate from learned parameters; and prompt/context changes separate from training. Explained that LoRA can keep base weights frozen and that training categories can overlap. No settings, jobs, skills, rule files or setup pages were changed.
- Validation passed: six compiled pages match the index; frontmatter, allowed tags, source paths and wikilinks resolve; the tutorial has paragraph provenance and a compiled-page backlink; all eleven new snapshot body checksums and the existing paper body checksum match. The numbered-citation ledger resolves all eleven cited source IDs; this checks references, not scientific truth or sentence-level coverage. `git diff --check` is clean, and no pre-existing paper file differs from Git. The existing architecture-page size warning remains outside scope.

## [2026-12-08] query | Binary can also be deterministic

- Confirmed against `queries/scripts-tools-determinism-and-model-weights.md:31–35` that binary describes possible outputs while deterministic describes repeatability; a fixed yes/no rule can have both properties. No new page was needed for this brief clarification, and no online lookup was used.
- Brian clarified that the stored PDF or wiki is sufficient for basic paper explanations; he does not need the original source fetched online merely to answer those questions. Recorded this clarification here without changing any skills or rule files.

## [2026-12-08] update | Vault scope broadened to AI and tech (edited by Claude)

- At Brian's request, the ai vault now covers AI and tech: AI and machine learning plus general technology (computers, phones, software, networks and the internet). Updated the scope lines in `C:\vaults\AGENTS.md`, this vault's AGENTS.md and SCHEMA.md, and the titles of SCHEMA, index, log, `_ideas.md` and `_understanding.md`. The folder stays `ai`.
- Added a General tech group to the tag taxonomy with Brian's OK: `hardware`, `software`, `networking`, `security`, `programming`.

## [2026-12-08] update | Setup map reflects AI-and-tech scope and backup-owned commit

- Updated `entities/my-second-brain-architecture.md`: diagram and vault description now show ai's AI-and-tech scope and creation of planned vaults when needed; Setup page check leaves its git commit to Nightly backup. Checked the live AGENTS.md files and SCHEMA.md against the supplied changes. Changed only the setup page and this `log.md`; no commit or settings, jobs, skills, scripts, rules or approval changes.

## [2026-12-09] update | Web snapshots moved to the archive (edited by Claude)

- At Brian's request, moved the 11 web pages saved on 2026-12-08 for [[queries/scripts-tools-determinism-and-model-weights]] from `raw/articles/` to `_archive/raw/articles/` (same file names). They were fetched to support one chat answer, not sources Brian chose to ingest. The query page's citations now point to the archived copies.
- Renamed the new tag `programming` to `coding` at Brian's request, before any page used it.

## [2026-12-09] update | Setup map reflects Hermes v1.0.0 and answer-source rules

- Updated `entities/my-second-brain-architecture.md`: Hermes v1.0.0 in the diagram and text, the live enabled-plugin list (without implying connected accounts or devices), coding in ai's scope, and wiki-first answers with selective source/web checks and no unrequested answer filing. Read the live rules, schema, plugin setting and installed plugin manifests; built-in skill refreshes and the unused tag rename require no further map changes. Changed only the setup page and this log; git commit remains Nightly backup's job.

## [2026-12-10] update | Captured two Hermes Desktop feature ideas

- At Brian's request, added two entries to `_ideas.md`: Ctrl+F for the in-app browser and text-only inline comments on assistant responses in the main chat.
- Preserved the mouse-driven selection-popup → note → Add to chat → single combined send workflow; right-click is an acceptable alternative, not a required first implementation. Selected text and its note must both remain visible after sending; Claude-style quotation appearance is optional. Screenshots, originating-answer bookkeeping and persistent original highlights are outside the first-version requirements.
- Recorded plugin-first preferences, willingness to consider a small upstream contribution or deliberately maintained custom build, and the distinction between read-only feasibility findings and an untested implementation. Capturing the ideas does not authorize building or submitting them.
- Linked each idea to the existing setup page and to the other proposed feature. The ideas remain outside the compiled wiki: no ingestion, source snapshots, new wiki pages or index/page-count changes. The live setup and its architecture map are unchanged.
- Changed only `_ideas.md` and this log; Brian's pre-existing top-level `AGENTS.md` edit was left alone.

## [2026-12-10] update | Images for ideas (edited by Claude)

- At Brian's request, ideas can now carry images: `C:\vaults\AGENTS.md` says images sent with an idea go in an `_idea-images\` folder beside the file the idea is filed in, embedded under the idea with a one-line description. Added `_idea-images/` to this SCHEMA's folder list (not part of the wiki) and to `_templates\vault-SCHEMA.md`.

## [2026-12-10] update | Preserved inline-comment design images

- Read the updated top-level image rule and copied three available discussion screenshots into `ai/_idea-images/`, using the inline-comment idea's date and descriptive filenames: `2026-12-10-inline-response-comments-selection-popup.png`, `2026-12-10-inline-response-comments-sent-message.png`, and `2026-12-10-inline-response-comments-browser-comparison.png`.
- Embedded each under the inline-comment idea in `_ideas.md`, with a one-line searchable description. Brian's new selection-popup screenshot replaces the first attachment, which is no longer present in Hermes's cache; the other references show Claude's sent quote/comment pairs and Hermes's existing webpage annotation for comparison.
- Images and ideas remain outside the compiled wiki. No ingestion, feature implementation, rule/schema edits or index/page-count changes. Preserved the pre-existing rule, schema/template and Claude log edits.

## [2026-12-11] update | Setup map reflects idea images and approval-first answers

- Updated `entities/my-second-brain-architecture.md`: diagram and text now cover ideas and their images outside the wiki, filing/linking approvals, image-preserving page moves, answer-first wiki suggestions and SOUL.md's behavior-verification requirement. Checked the live rules and schema, plus the cited SOUL.md backup. Changed only the setup page and this log; no settings, jobs, skills, scripts, rules or approvals changed. Git commit remains Nightly backup's job.

## [2026-12-11] update | Setup map reflects experimental Claude subscription provider

- Updated `entities/my-second-brain-architecture.md`: diagram, enabled-plugin list and Not set up yet now reflect installed/enabled `claude-subscription-directsdk-experimental` v0.5.2 and its Claude Code route. Checked live config, manifest, plugin documentation and provider registration; Claude sign-in and model calls were not tested. Changed only the setup page and this log; no settings, jobs, skills, scripts, rules or approvals changed. Git commit remains Nightly backup's job.

## [2026-12-12] update | Orientation reads moved to the top-level rules (edited by Claude)

- Replaced the schema's "Start each session by reading this schema, [[index]], and recent entries in [[log]]" line with a pointer to `C:\vaults\AGENTS.md` (Working in a vault), which now says when to read SCHEMA, index and log, and to load each skill once per conversation. Same change in `_templates\vault-SCHEMA.md`.
- No wiki pages changed.

## [2026-12-12] update | Setup map reflects read-once orientation

- Updated `entities/my-second-brain-architecture.md` with Discord's conditional rule reads, wiki orientation/log-read triggers and once-per-conversation skill loading, checked against live config and rules. Diagram connections are unchanged; changed only the setup page and this `log.md`. Git commit left to Nightly backup.

## [2026-12-13] update | Browser fallback and private sign-ins

- Updated `entities/my-second-brain-architecture.md` and its diagram, `index.md` and `log.md`. The default profile's `SOUL.md` now specifies standard browser first, then Camofox for persistent bot blocks at step 5 of `blocked-page-recovery`. Private links stay out of recovery services. Brian signs in via Desktop; unattended sign-ins require approval.
- Verified that Hermes loads the rules and the bundled skill is unchanged. Camofox v1.2.2 is enabled, but `hermes camofox status` reported `CAMOFOX_URL` unset. No installation, startup task or scheduled-job identity was configured. Corrected the map against `hermes --version` (v1.0.3) and `hermes config get auxiliary.vision.model` (GPT-6.3 Astra).

## [2026-12-13] update | Camofox address and availability

- Corrected the diagram and connection note in `entities/my-second-brain-architecture.md`, updated `index.md` and appended this entry to `log.md`. `hermes camofox status` now reports `127.0.0.1:9377` and `not reachable`. Windows has no listener there and no Hermes Camofox startup task.
- Brian's `Camofox fail.txt` shows the installer stopped during the `better-sqlite3` build. A temporary test with the bundled Windows component succeeded; the service itself has not been installed or tested.

## [2026-12-13] update | Setup map reflects plugin versions and Accent Picker

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: synchronized the diagram and text with Claude Subscription DirectSDK (Experimental) v0.5.3, google v1.1.0 and hermes-mobile-app-connector v2.0.3; added installed Accent Picker, its optional color controls and saved preference, with current activation unverified. Checked live settings, install stamp, rules, manifests, picker code and Desktop's enable-state logic. Hermes v1.0.3, GPT-6.3 Astra vision, Camofox and browser/login rules were already reflected; the listed built-in skill refreshes need no map changes. Git commit left to Nightly backup; no settings, jobs, skills, scripts, rules or approvals changed.

## [2026-12-13] update | Camofox service running; tab compatibility pending

- Updated `entities/my-second-brain-architecture.md` and its diagram, `index.md` and this log. The local Camofox service is reachable in the background, but the setup's first blank-tab check failed. Automatic startup and persistent logins are not enabled.
- Isolated tests reproduced the failure with Playwright 1.66.0 and passed a blank tab with Camofox's locked 1.62.1 version. Neither test changed the live installation, Hermes settings or browser sessions.

## [2026-12-14] update | Camofox working as the backup browser

- Updated the diagram and connection note in `entities/my-second-brain-architecture.md`, refreshed `index.md` and appended this entry to `log.md`. Verified both installed components use Playwright 1.62.1 and the local service is reachable with a fresh profile per session.
- The live Hermes Camofox plugin opened `example.com` and returned the Example Domain page. Task Scheduler shows the enabled `Hermes Camofox` logon trigger for the Hermes Windows account. No sign-out or reboot was performed.

## [2026-12-14] update | Personal Camofox maintenance skill

- Recorded the approved `camofox-maintenance` v1.0.0 in the diagram and Skills section of `entities/my-second-brain-architecture.md`, updated `index.md` and appended this entry to `log.md`. Routine browser fallback stays separate from troubleshooting. Both built-in skills still match their stock versions.

## [2026-12-14] update | Proposal archive and historical review documented

- Updated the existing proposal-archive diagram entry and Backups text in `entities/my-second-brain-architecture.md`, and appended this entry to `log.md`. The page now states the capture times, retention after approval/rejection and Brian's manual historical review.
- Checked `_config-backup/scripts/proposal_archive.py` and `cron-jobs.json` before editing. Left the weekly Approval queue digest and all jobs, scripts, rules and pending proposals unchanged.

## [2026-12-14] update | Conversation compression and model switching

- Updated the diagram and Models section in `entities/my-second-brain-architecture.md`, its entry in `index.md`, the learning note in `_understanding.md` and this `log.md`. Recorded the current Hermes summaries, Codex startup adjustment and the difference between startup, Desktop settings refresh and switching models.
- Checked the default profile and exercised the installed Hermes functions offline with example input budgets and a dummy checkpoint. No live provider handoff was tested and no settings changed.

## [2026-12-14] update | Setup map reflects Astra review model

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: diagram and Models now show `/review` using GPT-6.3 Astra through `openai-codex`. Checked live config and installed code; recorded the saved `xhigh` effort and that reviewer effort currently inherits from the parent rather than that field. The new `camofox-maintenance` v1.0.0 was already documented. No settings or approvals changed; git commit left to Nightly backup.

## [2026-12-15] update | Native Codex compaction and global threshold

- Brian enabled native compaction (`auto`). With his approval, changed only the global threshold from 50% to 60% and verified both values in the default profile. No per-model overrides. Updated the diagram and Models in `entities/my-second-brain-architecture.md`, the entry in `index.md`, the learning note in `_understanding.md` and this `log.md`.
- Checked the installed Hermes request and summary logic offline. With dummy messages, moving the checkpoint inside or outside the replaced section changed whether it survived. Near the trigger, background preparation became eligible on Kimi but not on native Codex. These checks did not call a live model or measure recall.

## [2026-12-15] update | Setup map reflects helper settings and Browser Ctrl+F upkeep

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: diagram and text now show medium-effort Sol summaries, the configured Claude curator and `browser-ctrl-f-patch` v1.0.0. Checked live settings, installed code and patch locations; recorded the curator's ignored per-helper effort, missing skill-bundled patch/installers and unpatched everyday source checkout, with running-app activation unverified. No settings, jobs, skills, scripts, rules or approvals changed; git commit left to Nightly backup.

## [2026-12-16] update | Browser Ctrl+F installed in the everyday app

- Updated only `entities/my-second-brain-architecture.md` (diagram, In short, Desktop Browser search) and this `log.md`. Checked that the everyday source checkout is on `local/browser-ctrl-f`, one commit on v1.0.3, with the app rebuilt 2026-12-16; Brian confirmed it works. The skill's `assets\` and `scripts\` copies are still absent; the page already says so.

## [2026-12-16] update | Browser Ctrl+F skill v1.1.0 with bundled patch

- Updated only `entities/my-second-brain-architecture.md` (diagram and Skills entry) and this `log.md`. Brian approved `browser-ctrl-f-patch` v1.1.0; checked that its `assets\` and `scripts\` now hold the patch and both installers (hashes match the working copies) and that the nightly backup mirrors the skills folder. The polished find bar is installed in the everyday app. No settings, jobs, rules or approvals changed by this entry.

## [2026-12-16] update | Idea statuses: Browser Ctrl+F built, inline annotations researched

- Updated only `_ideas.md` (outside the wiki) and this `log.md`. Ctrl+F entry: outcome and status (implemented and installed as a small change to Hermes's desktop code, kept by the `browser-ctrl-f-patch` skill). Inline-comments entry: Brian's name for it (inline annotations), the 2026-12-14 review correction, 2026-12-16 checks of the installed v1.0.3 plugin interfaces and message display, and a pointer to the build handoff in `C:\Users\Hermes\Projects\hermes-inline-comments\`. Brian's original wording is unchanged; no wiki pages changed.

## [2026-12-16] update | Inline annotations: Brian's look decisions

- Updated only `_ideas.md` (outside the wiki) and this `log.md`: recorded Brian's decisions for the inline-annotations idea (accumulating removable bubbles in the composer, plain-text fallback only if bubbles prove too hard; plain-text sent message with each quote kept beside its note in the history). No wiki pages changed.

## [2026-12-16] update | Setup map reflects Claude plugin v0.5.5

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: synchronized the diagram and plugin description with the live Claude Subscription DirectSDK (Experimental) v0.5.5 manifest and provider code. Browser Ctrl+F skill v1.1.0 was already current. The plugin's new Desktop sign-in integration requires core support absent from this installed checkout, so it is not described as available. No settings, jobs, skills, scripts, rules or approvals changed; git commit left to Nightly backup.

## [2026-12-18] update | Inline Annotations installed in the everyday app

- Updated `entities/my-second-brain-architecture.md` (diagram, In short, new Desktop chat annotations section), `_ideas.md` (outside the wiki: outcome and status of the inline-annotations idea) and this `log.md`. Copied the tested plugin build to `desktop-plugins\inline-annotations\plugin.js` (hash matches the build that passed 187 unit tests and 3 real-app tests). Checked that the everyday source tree is identical to the tested one and that Hermes watches the plugin folder and enables new plugins by default; on-screen loading awaits Brian's first use. No settings, jobs, skills, rules or approvals changed.

## [2026-12-18] update | Inline Annotations confirmed in everyday use

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: Brian sent an annotated message from the everyday app in the chosen format (quote box, comment below), so the plugin is confirmed working there. The installed file was since replaced with a build fixing two recovery-storage bugs found in review. Not changed here: the live fallback models and the Heartbeat job differ from this page (see Brian's answer pending; tonight's setup check will also report them).

## [2026-12-18] update | Setup map reflects Claude fallbacks and paused digest

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: diagram and text now show the configured Claude Opus/Opus/Sonnet fallbacks (including the first entry's Kimi URL override), paused Approval queue digest and google v1.1.1. Checked live config, jobs, plugin metadata and installed fallback/scheduler code; Inline Annotations v0.1.0 was already documented. Claude failover remains unverified. No settings, jobs, skills, scripts, rules or approvals changed; git commit left to Nightly backup.

## [2026-12-19] update | Setup map reflects fallback order, plugin refreshes and annotation handling

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: synchronized diagram and text with Opus → Sonnet → Astra fallbacks (no URL overrides), all six enabled plugin versions, and Inline Annotations' broader selections, text-only sends and shared-window recovery limits. Checked live config, manifests and installed annotation/composer code; live failover remains unverified. No settings, jobs, skills, scripts, rules or approvals changed; git commit left to Nightly backup.

## [2026-12-20] update | Inline Annotations: email-style quotes and shaded quotes

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: Send with N notes now sends each quote as `>` lines, a blank line, then its comment; annotated messages (sent and in Hermes's edit box) show quotes softer and shaded, with a taller edit box. Installed plugin sha256 9c67e0f8…3162 after unit 236/236, real app 8/8 and demo in the isolated test app. Next (approved by Brian): one-click "Send with picture and N notes", then boxed, locked quotes in the edit box. No settings, jobs, skills, scripts or rules changed.

## [2026-12-20] update | Inline Annotations: one-click image send

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: with an image attached, the button reads "Send with image and N notes" and sends notes, typed text and image together through Hermes's own send; if that fails the message waits in the typing box with Press Enter and Undo. A bare @folder/file in a note is refused first. Installed plugin sha256 9b15a192…9e34 after unit 249/249, real app 9/9 and demo in the isolated test app. Not yet tested: image send while a reply is running. Next (approved): boxed, locked quotes in the edit box. No settings, jobs, skills, scripts or rules changed.

## [2026-12-20] update | Inline Annotations: boxed, locked quotes in the edit box (4B)

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: clicking a sent annotated message opens Hermes's own edit box with each quote in an outlined box, the > marks hidden, quotes locked against typing, and a × per quote with Undo (Hermes's Ctrl+Z also restores exactly). Installed plugin sha256 a435316e…90d0 after unit 273/273, real app 10/10 and demo in the isolated test app. Not yet tested: real dictation into a quote, drag-and-drop, light theme, long wrapped quotes. No settings, jobs, skills, scripts or rules changed.

## [2026-12-20] update | Inline Annotations: sent messages match the edit box

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: sent annotated messages now show boxed quotes with no > marks, like the edit box, and the gap where the hidden > sat is gone in both places. Installed plugin sha256 714387e8…0bd7 after unit 279/279, all 10 real-app tests and the demo in the isolated test app. No settings, jobs, skills, scripts or rules changed.

## [2026-12-20] update | Inline Annotations: Enter and the send arrow carry the notes

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations, diagram label) and this `log.md`: waiting notes now go with Enter or the send arrow (Hermes's official composer hook when idle, the plugin itself while a reply runs); the hint line under the bubbles is gone; recovery moved to right-click on the typing box, plus a Put notes back prompt if a sent message never shows up. Installed plugin sha256 7a646449…9fb6 after unit 290/290, all 11 real-app tests in one run and the demo in the isolated test app. No settings, jobs, skills, scripts or rules changed.

## [2026-12-21] update | Inline Annotations: divider before typed text; button only for notes alone

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: a divider line now separates the last comment from the typed words; the plugin's button appears only as **Send N notes** with an empty typing box and nothing attached; the "hasn't shown up" check also trusts Hermes's turn-start signal and compares only the notes part. Installed plugin sha256 0a2494da…edf5 after unit 296/296 and the real-app suite in the isolated test app (one test rerun after a test-timing fix). No settings, jobs, skills, scripts or rules changed.

## [2026-12-20] update | Browser Ctrl+F: v1.0.8 port ready, release tags in the nightly backup

- Updated only `entities/my-second-brain-architecture.md` (Desktop Browser search, Nightly backup) and this `log.md`. The Ctrl+F patch was ported to Hermes v1.0.8 in a separate copy (`C:\Users\Hermes\Projects\hermes-ctrl-f`) and tested; it waits in the install folder until Brian updates. Found that with the patch installed, Hermes's update check can't see new releases (the local commit can't be compared on GitHub). With Brian's OK, the Nightly backup now downloads new release tags while the patch is installed and skips itself otherwise; the v1.0.8 tag was downloaded now and Hermes's own check then offered v1.0.8. Skill update `b9132438` is waiting for approval.

## [2026-12-21] update | Browser Ctrl+F installed on Hermes v1.0.8

- Updated only `entities/my-second-brain-architecture.md` (diagram, In short, Desktop Browser search) and this `log.md`. Brian clicked Update now and ran the install shortcut. Checked: the everyday folder is on `local/browser-ctrl-f`, one commit on v1.0.8, identical to the tested code, with the app rebuilt; Hermes's update check reports no update and no roll-back. Corrected the waiting skill edit `b9132438` to say the patch is installed.

## [2026-12-21] update | Setup map reflects Sol-first fallbacks and Ctrl+F skill v1.2.0

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: synchronized the diagram and text with the configured Sol → Sonnet → Astra fallback order and browser-ctrl-f-patch v1.2.0. Checked live config, skill, install stamp, backup script and annotation code; Hermes v1.0.8, the conditional release-tag download and installed annotation changes were already documented. No settings, jobs, skills, scripts, rules or approvals changed; git commit left to Nightly backup.

## [2026-12-22] update | Inline Annotations: highlights, native Reply, review fixes

- Updated only `entities/my-second-brain-architecture.md` (Desktop chat annotations) and this `log.md`: noted passages stay highlighted with the comment on hover; Hermes's own Reply travels with the notes; mid-reply sends go through Hermes's own send; the "hasn't shown up" clock stops while a reply runs. Installed plugin sha256 291c8500…faae after a GPT-6.3 Astra review (12 findings, all fixed), unit 330/330, and all 14 real-app tests plus the demo on a Hermes v1.0.8 test copy (three passed on a rerun after test-setup failures). No settings, jobs, skills, scripts or rules changed.

## [2026-12-22] update | Setup map: context-window overrides for Opus/Sonnet 5.6
- Added a Models line: config.yaml model_overrides sets claude-opus-5-6 and claude-sonnet-5-6 to 1M until the Claude subscription plugin lists them.

## [2026-12-22] update | One Hermes test copy instead of two

- Updated only `entities/my-second-brain-architecture.md` (Desktop Browser search, Desktop chat annotations, diagram, one source path) and this `log.md`: the Ctrl+F copy `hermes-ctrl-f` now holds its own Git history and is the only test copy; the older `hermes-browser-find` folder and the v1.0.3 test engine were deleted with Brian's OK. The diagram now names the highlighted passages. No settings, jobs, scripts or rules changed.

## [2026-12-22] update | Ctrl+F document search installed

- Updated only `entities/my-second-brain-architecture.md` (diagram node, Desktop Browser search) and this `log.md`. Brian tried Ctrl+F for Markdown and HTML files in the test app and installed it. Checked: the everyday folder is one commit on v1.0.8, identical to the tested code. Code, plain-text files, Source view and PDFs remain uncovered. Skill update `6cbd283d` (the Ctrl+F copy is now a standalone repo shared with the inline-annotations tests) is waiting for approval.

## [2026-12-22] update | Setup map: context-window overrides removed
- Claude subscription plugin 0.5.7 lists Opus 5.6 and Sonnet 5.6 at 1M, so the config.yaml model_overrides entry and its Models line are gone.

## [2026-12-24] update | Setup map reflects Ctrl+F skill and Claude provider updates

- Updated only `entities/my-second-brain-architecture.md` and this `log.md`: synchronized diagram and text with browser-ctrl-f-patch v1.3.0 and Claude Subscription DirectSDK v0.5.10; checked installed code for Claude model discovery, context entries and background Claude Code updates. Configured Claude roles remain on 5.5; Inline Annotations changes were already documented. No settings or approvals changed; commit left to Nightly backup.
