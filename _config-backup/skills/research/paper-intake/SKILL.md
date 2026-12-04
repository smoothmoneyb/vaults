---
name: paper-intake
description: "Bring a research paper (a PDF file or an arXiv link) into a vault's raw/papers folder as one clean source file: the arXiv TeX source when there is one, otherwise PyMuPDF4LLM plus the lean fix for tables, equations and symbols. Use this, not the pdf skill or web_extract, for any paper headed into a vault."
version: 1.2.0
author: Brian (written with Claude, 2026-12-02)
platforms: [windows]
metadata:
  hermes:
    tags: [papers, pdf, arxiv, conversion, pymupdf4llm, vault, raw-sources]
    category: research
    related_skills: [llm-wiki, pdf]
---

# Paper intake

Turns a paper into one trustworthy source file in a vault's `raw/papers/`, with the
original PDF beside it, ready for the llm-wiki skill to ingest. Two routes:

- **TeX first:** whenever the paper's LaTeX source is available (almost every arXiv paper,
  sometimes elsewhere), use it: the authors' own text, tables and equations. Nothing is
  reworded; the files are just merged into one.
- **Otherwise:** PyMuPDF4LLM, then the lean fix.

This skill converts; it never ingests. Ingesting happens only when Brian asks.

## When to use

- Brian says "convert this" with a paper, or triage moves a paper into a vault
  (see `C:\vaults\AGENTS.md`).
- Any PDF of a paper, report or long technical document headed for a vault.
- Not for web articles (the llm-wiki skill captures those) and not for making or
  editing PDFs (the pdf skill).
- Never use web_extract for papers. Tested 2026-12-01 on 2609.24974v1: plain text,
  flattened tables, no equations, and it stopped at 50,000 characters, halfway in.

## Before you start

1. **Pick the vault and a name.** arXiv paper: its ID with version (`2609.24974v1`).
   Anything else: lowercase with hyphens, `firstauthor-year-short-title`.
2. **Check `raw/papers/`** for the same name or arXiv ID. If it's there, stop and tell Brian.
3. **arXiv paper:** find the ID and version (from the link, the file name, or the stamp on
   the PDF's first page). Go to Step 1a.
4. **Run each step below as one command**, so Brian gets one approval prompt, not ten.

The converter's Python, built and reused by Hermes (PowerShell):

```powershell
$PY = hermes pm environment pdf-pymupdf --requirement "pymupdf>=1.26,<3" --requirement "pymupdf4llm>=0.2,<3"
$S  = "$env:LOCALAPPDATA\hermes\skills\research\paper-intake\scripts\paper_intake.py"
```

## Step 1a: TeX first

```powershell
& $PY $S tex <id>v<n> --name <id>v<n> [--pdf "C:\vaults\inbox\<file>.pdf"]
```

This downloads the TeX source for that exact version (and the PDF too, if you don't pass
one). If Brian's PDF carries a different version, it stops: tell Brian and ask which
version he wants. It merges the main file, every `\input`/`\include`, any listing files
and the bibliography into one LaTeX block in `<name>.md` (each piece marked
`% ---- begin/end <file> ----`), and turns the figures into PNGs in `<name>-assets\`,
listed at the end. Custom commands stay defined near the top: look them up there.

**TeX from somewhere else** (an author's site, a journal supplement, a zip Brian gives you):

```powershell
& $PY $S tex --name <name> --source-file "<archive or .tex>" --pdf "<file>.pdf" [--source-url <url>]
```

There's no version stamp to check outside arXiv, so make sure yourself that the source and
the PDF are the same version.

No lean fix is needed. Skim `report.json` (warnings, missing figures), then go to Step 3.
If arXiv has no TeX source for the paper, it says so: use Step 1b with the PDF instead.

## Step 1b: Any other PDF

For a PDF without TeX source, download it first if needed
(`https://arxiv.org/pdf/<id>v<n>` for arXiv). Then:

```powershell
& $PY $S convert "C:\vaults\inbox\<file>.pdf" --name <name> [--arxiv <id>v<n>] [--source-url <url>]
```

This writes a staging folder, `C:\vaults\inbox\pdf-tests\<name>\` (git ignores it):
the working copy `<name>.md`, an untouched `native.md`, the images in `<name>-assets\`,
and `report.json`, which lists the pages with tables, equation images or garbled
characters (`pages_to_check`). Pages are marked `<!-- page N -->`.

If the report says `looks_scanned: true`, stop and use the scanned route below.

## Step 2: The lean fix (Step 1b only)

Fix only what would mislead a reader, in the working copy only. The original PDF is
the reference; never another conversion.

- **Look only at flagged pages**, one or two at a time:
  `& $PY $S pages <name> <n> [<n2>]` renders them to `pages\` in the staging folder.
- **Fix only these three things:**
  - **Tables** whose structure is wrong: merged or split cells, values under the wrong
    label or row, side-by-side tables glued into one. Keep them as plain HTML tables.
  - **Numbered display equations:** replace the equation image and its garbled text with
    one LaTeX display (`$$ ... $$`), keeping the equation number. Remove the broken
    version, so there are never two.
  - **Garbled symbols** (U+FFFD or wrong glyphs): use the PDF's actual character.
- **Never change** prose, code, words or numbers, except joining a word that a line break
  split, when the PDF confirms it. Leave tables that are already right alone.
- **Be proportionate.** No test suites, audits or verifier scripts unless Brian asks for
  a full audit.

## Step 3: Finalize

```powershell
& $PY $S finalize <name> --vault C:\vaults\<vault> [--move-pdf]
```

This compares the working copy with `native.md`: prose words outside tables and
equations must be unchanged, and each table must keep the same numbers. Then it writes
`raw/papers/<name>.md` with the raw-source frontmatter (`source_url`, `ingested`,
`sha256`, `converted_with`, `arxiv`, `source_pdf`), copies the images, and puts the PDF
beside it. It refuses to overwrite anything. Use `--move-pdf` when the PDF came from the
inbox, so it moves instead of being copied.

If it lists differences (exit code 2), check each against the PDF. Fix real mistakes in
the working copy. If every remaining difference is a correct fix (a joined word, an
equation's old garbled text, a split table), rerun with `--accept` and list them in
your report.

Then append to the vault's `log.md`:

```markdown
## [YYYY-MM-DD] convert | <paper title>

- Created `raw/papers/<name>.md`, its assets and PDF (TeX source, or pymupdf4llm + lean fix).
- Fixed: <tables on pages …; n equations; n symbols>, or "nothing needed fixing".
```

Commit, following the top-level rules. The staging folder stays until Brian clears it.

## Step 4: Report

A few lines: where it went, what you fixed, anything you left and why, and anything that
looks wrong but you couldn't check. Don't ingest unless Brian asked.

## Scanned PDFs

Scanned PDFs (no real text layer) are rare and slow. Stop and tell Brian first; go ahead
only when he says so. Then use Marker in accurate mode, following
`references/scanned-pdfs.md`: the Windows setup that works (a separate Python 3.12
sandbox), the settings for HTML tables, and how accurate mode runs on this laptop's CPU.
Warn him before any large model download. Do the lean fix and the final placement by
hand under the same rules: `converted_with: marker` in the frontmatter, the PDF beside
the Markdown, a log entry and a short report.

## Not yet

- Other converters (MinerU, Docling, Marker balanced) are on Brian's later test list.
