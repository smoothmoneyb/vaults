#!/usr/bin/env python3
"""paper-intake helper. Each step is one command:

  convert   PDF --name NAME [--arxiv ID] [--source-url URL] [--staging DIR]
            PyMuPDF4LLM conversion (HTML tables, page images, page markers) into a
            staging folder, plus report.json listing the pages worth checking.

  tex       [ARXIV_ID] --name NAME [--pdf PDF] [--source-file ARCHIVE] [--source-url URL] [--staging DIR]
            TeX route. With an arXiv ID: downloads the source for that exact version (and
            the PDF if none is given) and checks the PDF's arXiv stamp matches. Without
            one: uses --source-file and --pdf (TeX from anywhere else). Then merges every
            \\input/\\include and the bibliography into one LaTeX block inside NAME.md,
            and copies figures (PDF figures rendered to PNG) into NAME-assets.

  pages     NAME N [N2]
            Renders one or two PDF pages to PNG (staging/NAME/pages/) for checking.

  finalize  NAME --vault DIR [--move-pdf] [--accept] [--staging DIR] [--converted-with NAME]
            Checks the fixed copy against the untouched one, then writes the Markdown
            (with raw-source frontmatter and body sha256), its assets and the PDF into
            DIR/raw/papers. Never overwrites anything already there.

Prints one JSON summary. Exit codes: 0 ok, 1 error, 2 differences need review (finalize).
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

DEFAULT_STAGING = r"C:\vaults\inbox\pdf-tests"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9.\-]*$")
TABLE_RE = re.compile(r"<table\b.*?</table>", re.S | re.I)
PIPE_ROW_RE = re.compile(r"^\|.*\|[ \t]*$", re.M)
DISPLAY_RE = re.compile(r"\$\$.*?\$\$", re.S)
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)[^)]*\)")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
TAG_RE = re.compile(r"<[^>]+>")
WORD_RE = re.compile(r"\w+")
NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")


def out(obj, code=0):
    print(json.dumps(obj, indent=2, ensure_ascii=True))
    sys.exit(code)


def fail(msg):
    out({"ok": False, "error": msg}, 1)


# ---------------------------------------------------------------- convert
def convert(a):
    import pymupdf
    import pymupdf4llm

    pdf = Path(a.pdf).resolve()
    if not pdf.is_file():
        fail(f"no such PDF: {pdf}")
    if not NAME_RE.match(a.name):
        fail("name must use lowercase letters, digits, dots and hyphens (e.g. 2609.24974v1 or smith-2026-short-title)")
    stage = Path(a.staging) / a.name
    if stage.exists() and any(stage.iterdir()):
        fail(f"staging folder already in use: {stage} (finish or clear it first)")
    stage.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(str(pdf))
    pages = doc.page_count
    text_chars = sum(len(p.get_text()) for p in doc)
    doc.close()

    assets = f"{a.name}-assets"
    kw = dict(page_chunks=True, write_images=True, image_path=assets, image_format="png", force_text=True)
    cwd = os.getcwd()
    os.chdir(stage)  # so image links come out relative to the Markdown file
    try:
        try:
            chunks = pymupdf4llm.to_markdown(str(pdf), table_output="html", **kw)
            html_tables = True
        except TypeError:
            chunks = pymupdf4llm.to_markdown(str(pdf), **kw)
            html_tables = False
    finally:
        os.chdir(cwd)

    parts, flagged = [], []
    totals = Counter()
    for i, ch in enumerate(chunks, 1):
        md = ch.get("metadata") or {}
        page = md.get("page") or md.get("page_number") or i
        text = (ch.get("text") or "").strip()
        parts.append(f"<!-- page {page} -->\n\n{text}\n")
        f = {
            "tables": len(re.findall(r"<table\b", text, re.I)) + (1 if PIPE_ROW_RE.search(text) else 0),
            "images": len(IMG_RE.findall(text)),
            "garbled": text.count("\ufffd"),
        }
        totals.update(f)
        if any(f.values()):
            flagged.append({"page": page, **f})
    md_text = "\n".join(parts)

    for name in (f"{a.name}.md", "native.md"):
        (stage / name).write_text(md_text, encoding="utf-8", newline="\n")
    meta = {
        "name": a.name, "pdf": str(pdf), "arxiv": a.arxiv, "source_url": a.source_url,
        "converted_with": "pymupdf4llm", "converter_version": getattr(pymupdf4llm, "__version__", "?"),
        "html_tables": html_tables, "pages": pages, "converted": datetime.date.today().isoformat(),
    }
    (stage / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    report = {
        "ok": True, "staging": str(stage), "working_copy": str(stage / f"{a.name}.md"),
        "pages": pages, "text_chars": text_chars,
        "looks_scanned": text_chars < 200 * pages,
        "html_tables": html_tables, "totals": dict(totals),
        "pages_to_check": flagged,
        "note": "Fix only what the lean fix allows, in the working copy. native.md stays untouched.",
    }
    (stage / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    out(report)



# ---------------------------------------------------------------- tex
ARXIV_RE = re.compile(r"^(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/\d{7})v(\d+)$")
INPUT_RE = re.compile(r"\\(input|include|subfile)\s*\{([^}]+)\}")
LISTING_RE = re.compile(r"\\(?:lstinputlisting\s*(?:\[[^\]]*\])?|verbatiminput|inputminted\s*(?:\[[^\]]*\])?\s*\{[^}]*\})\s*\{([^}]+)\}")
BIB_RE = re.compile(r"\\bibliography\s*\{[^}]*\}|\\printbibliography(?:\[[^\]]*\])?")
GRAPHIC_RE = re.compile(r"\\includegraphics\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
TITLE_RE = re.compile(r"\\title\s*(?:\[[^\]]*\])?\s*\{(.+?)\}\s*$", re.M)
STAMP_RE = re.compile(r"arXiv:\s*(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/\d{7})v(\d+)")
FIG_EXTS = ("", ".pdf", ".png", ".jpg", ".jpeg", ".eps")


def _uncommented(line):
    """The part of a TeX line before an unescaped %."""
    m = re.search(r"(?<!\\)%", line)
    return line if m is None else line[:m.start()]


def _download(url, target):
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "hermes-paper-intake/1.0 (personal research use)"})
    with urllib.request.urlopen(req, timeout=120) as r, open(target, "wb") as f:
        shutil.copyfileobj(r, f)


def _newer_arxiv_version(arxiv_id):
    """Ask arXiv's API for the paper's latest version. Returns (latest_id, date) when it is
    newer than arxiv_id, None when it isn't. Raises when arXiv can't be checked.
    (Newer-version check added by Claude, 2026-12-07.)"""
    import urllib.request
    import xml.etree.ElementTree as ET
    m = ARXIV_RE.match(arxiv_id)
    base, version = m.group(1), int(m.group(2))
    req = urllib.request.Request(f"https://export.arxiv.org/api/query?id_list={base}&max_results=1",
                                 headers={"User-Agent": "hermes-paper-intake/1.0 (personal research use)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entry = root.find("a:entry", ns)
    if entry is None:
        raise ValueError("arXiv returned no entry")
    latest = (entry.findtext("a:id", default="", namespaces=ns) or "").strip().rsplit("/abs/", 1)[-1]
    lm = ARXIV_RE.match(latest)
    if not lm or lm.group(1) != base:
        raise ValueError(f"unexpected arXiv answer: {latest!r}")
    if int(lm.group(2)) <= version:
        return None
    return latest, (entry.findtext("a:updated", default="", namespaces=ns) or "")[:10]


def _unpack(archive, dest):
    """Unpack an arXiv e-print (gzipped tar, plain tar, gzipped single file or bare .tex). Returns a message."""
    import gzip
    import tarfile
    raw = Path(archive).read_bytes()
    if raw[:4] == b"%PDF":
        fail("arXiv has no TeX source for this paper (it sent a PDF): use convert instead")
    data = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    import io
    try:
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            root = dest.resolve()
            for m in tf.getmembers():
                target = (dest / m.name).resolve()
                if not (target == root or root in target.parents) or m.issym() or m.islnk():
                    fail(f"unsafe path in archive: {m.name}")
            try:
                tf.extractall(dest, filter="data")
            except TypeError:  # Python before 3.12
                tf.extractall(dest)
        return "tar"
    except tarfile.ReadError:
        (dest / "main.tex").write_bytes(data)
        return "single file"


def _find_main(src):
    cands = [p for p in src.rglob("*.tex") if "\\documentclass" in p.read_text(encoding="utf-8", errors="replace")]
    if not cands:
        fail("no .tex file with \\documentclass in the source")
    readme = src / "00README.json"
    if readme.is_file():
        try:
            for s in json.loads(readme.read_text(encoding="utf-8")).get("sources", []):
                if s.get("usage") == "toplevel" and (src / s["filename"]).is_file():
                    return src / s["filename"]
        except (ValueError, KeyError):
            pass
    for pref in ("main.tex", "ms.tex", "paper.tex"):
        for c in cands:
            if c.name == pref:
                return c
    return max(cands, key=lambda p: p.stat().st_size)


def _merge(path, src, seen, warnings, depth=0):
    if depth > 12:
        warnings.append(f"inputs nested too deep at {path.name}")
        return ""
    out = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        live = _uncommented(line)
        lm = LISTING_RE.search(live)
        if lm:  # a file shown as literal text (code, prompts): paste it after the command
            out.append(line)
            lf = next((c for c in ((path.parent / lm.group(1).strip()).resolve(), (src / lm.group(1).strip()).resolve())
                       if c.is_file() and src.resolve() in c.parents), None)
            if lf is None:
                warnings.append(f"listing file not found: {lm.group(1)}")
            else:
                rel = lf.relative_to(src.resolve()).as_posix()
                out += [f"% ---- begin listing {rel} (literal text) ----",
                        lf.read_text(encoding="utf-8", errors="replace").rstrip("\n"),
                        f"% ---- end listing {rel} ----"]
            continue
        m = INPUT_RE.search(live)
        if not m:
            out.append(line)
            continue
        name = m.group(2).strip()
        target = None
        for base in (path.parent, src):
            for ext in ("", ".tex"):
                cand = (base / (name + ext)).resolve()
                if cand.is_file() and src.resolve() in cand.parents:
                    target = cand
                    break
            if target:
                break
        if target is None or target in seen:
            warnings.append(f"could not merge \\{m.group(1)}{{{name}}}" + (" (already merged)" if target else " (file not found)"))
            out.append(line)
            continue
        seen.add(target)
        rel = target.relative_to(src.resolve()).as_posix()
        before, after = live[:m.start()], live[m.end():]
        if before.strip():
            out.append(before.rstrip())
        out.append(f"% ---- begin {rel} ----")
        out.append(_merge(target, src, seen, warnings, depth + 1))
        out.append(f"% ---- end {rel} ----")
        if after.strip():
            out.append(after)
    return "\n".join(out)



def _bibtex_blocks(text, filename, warnings):
    """Read balanced BibTeX blocks, retaining each block's exact source text."""
    blocks, pos = [], 0
    header = re.compile(r"@([A-Za-z]+)\s*([({])")
    while pos < len(text):
        if text[pos] == "%":
            end = text.find("\n", pos)
            pos = len(text) if end < 0 else end + 1
            continue
        match = header.match(text, pos)
        if not match:
            pos += 1
            continue
        start, body_start = pos, match.end()
        closing = "}" if match.group(2) == "{" else ")"
        braces, quoted = 0, False
        pos = body_start
        while pos < len(text):
            char = text[pos]
            if char == "\\":
                pos += 2
                continue
            if char == '"' and braces == 0:
                quoted = not quoted
            elif char == "{":
                braces += 1
            elif char == "}" and braces:
                braces -= 1
            elif char == closing and not braces and not quoted:
                break
            pos += 1
        if pos >= len(text):
            warnings.append(f"unterminated BibTeX block in {filename}")
            break
        payload = text[body_start:pos]
        blocks.append((match.group(1).lower(), payload.split(",", 1)[0].strip(),
                       text[start:pos + 1], payload))
        pos += 1
    return blocks



def _tex_group(text, pos):
    """Read a braced/optional argument without splitting nested groups."""
    if pos >= len(text) or text[pos] not in "{[":
        return None, pos
    opening = text[pos]
    closing = "}" if opening == "{" else "]"
    start = pos + 1
    braces, brackets = 0, 0
    pos = start
    while pos < len(text):
        char = text[pos]
        if char == "\\":
            pos += 2
            continue
        if char == "{":
            braces += 1
        elif char == "}" and braces:
            braces -= 1
        elif opening == "[" and char == "[" and not braces:
            brackets += 1
        elif char == closing and not braces:
            if brackets:
                brackets -= 1
            else:
                return text[start:pos], pos + 1
        pos += 1
    return None, pos



def _tex_live(text):
    """Ignore comments and literal code when finding bibliography commands."""
    live, pos = [], 0
    token = re.compile(r"%|\\([A-Za-z]+|.)", re.S)
    literal_envs = {"verbatim", "verbatim*", "Verbatim", "BVerbatim", "LVerbatim", "lstlisting", "minted", "comment"}
    while match := token.search(text, pos):
        live.append(text[pos:match.start()])
        if match.group() == "%":
            end = text.find("\n", match.end())
            pos = len(text) if end < 0 else end
            continue
        end = match.end()
        if match.group(1) == "begin":
            argument_pos = end
            while argument_pos < len(text) and text[argument_pos].isspace():
                argument_pos += 1
            environment, body_start = _tex_group(text, argument_pos)
            if environment in literal_envs:
                closing = "\\end{" + environment + "}"
                literal_end = text.find(closing, body_start)
                if literal_end >= 0:
                    pos = literal_end + len(closing)
                    continue
        elif match.group(1) == "verb":
            delimiter_pos = end + (text[end:end + 1] == "*")
            if delimiter_pos < len(text) and not (text[delimiter_pos].isalpha() or text[delimiter_pos].isspace()):
                literal_end = text.find(text[delimiter_pos], delimiter_pos + 1)
                if literal_end >= 0:
                    pos = literal_end + 1
                    continue
        live.append(match.group())
        pos = end
    live.append(text[pos:])
    return "".join(live)


def _citation_keys(live):
    keys, include_all = set(), False
    commands = re.compile(r"cite[A-Za-z]*|(?:text|paren|auto)cite|nocite", re.I)
    for match in re.finditer(r"\\([A-Za-z]+|.)", live, re.S):
        command = match.group(1)
        if not commands.fullmatch(command) or command.lower() in ("citetext", "citestyle", "citereset"):
            continue
        pos = match.end()
        if pos < len(live) and live[pos] == "*":
            pos += 1
        while True:
            while pos < len(live) and live[pos].isspace():
                pos += 1
            if pos >= len(live) or live[pos] != "[":
                break
            argument, pos = _tex_group(live, pos)
            if argument is None:
                break
        argument, _ = _tex_group(live, pos)
        if argument is not None:
            values = {key.strip() for key in argument.split(",") if key.strip()}
            if command.lower() == "nocite" and "*" in values:
                include_all = True
                values.discard("*")
            keys.update(values)
    return keys, include_all



def _bib_value_names(text):
    """Find string macros in values, not field names or quoted/braced literals."""
    names, pos = set(), 0
    identifier = re.compile(r"[A-Za-z][A-Za-z0-9_:./-]*")
    while pos < len(text):
        char = text[pos]
        if char == "%":
            end = text.find("\n", pos)
            pos = len(text) if end < 0 else end + 1
        elif char == "{":
            _, pos = _tex_group(text, pos)
        elif char == '"':
            pos += 1
            while pos < len(text):
                if text[pos] == "\\":
                    pos += 2
                elif text[pos] == "{":
                    _, pos = _tex_group(text, pos)
                elif text[pos] == '"':
                    pos += 1
                    break
                else:
                    pos += 1
        else:
            match = identifier.match(text, pos)
            if not match:
                pos += 1
                continue
            pos = match.end()
            rest = text[pos:].lstrip()
            if not rest.startswith("="):
                names.add(match.group().lower())
    return names


def _bibtex_fallback(merged, src, main, warnings):
    """Return cited BibTeX entries when no compiled bibliography is available."""
    live = _tex_live(merged)
    cited, include_all = _citation_keys(live)
    names, has_bibliography = [], False
    for match in re.finditer(r"\\([A-Za-z]+|.)", live, re.S):
        command = match.group(1)
        if command == "printbibliography":
            has_bibliography = True
        elif command == "bibliography":
            pos = match.end()
            while pos < len(live) and live[pos].isspace():
                pos += 1
            if live[pos:pos + 1] != "{":
                continue
            argument, _ = _tex_group(live, pos)
            if argument is not None:
                has_bibliography = True
                names.extend(name.strip() for name in argument.split(",") if name.strip())
    if not cited and not include_all and not has_bibliography:
        return "", None
    files, root = [], src.resolve()
    if names:
        for name in dict.fromkeys(names):
            name = name if name.lower().endswith(".bib") else name + ".bib"
            candidates = [(base / name).resolve() for base in (main.parent, src)]
            found = next((p for p in candidates if root in p.parents and p.is_file()), None)
            if found is None:
                warnings.append(f"bibliography file not found inside source archive: {name}")
            elif found not in files:
                files.append(found)
    else:
        available = sorted(src.rglob("*.bib"))
        if len(available) == 1:
            files = available
        else:
            warnings.append("no .bbl and no unambiguous .bib file in the source archive")
    databases, definitions, needed = [], {}, set()
    for path in files:
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"could not read bibliography file {rel}: {exc}")
            continue
        blocks = _bibtex_blocks(text, rel, warnings)
        entries = [b for b in blocks if b[0] not in ("string", "preamble", "comment")]
        selected = [b for b in entries if include_all or b[1] in cited]
        databases.append((rel, blocks, entries, selected))
        for block in blocks:
            if block[0] == "string":
                name, _, value = block[3].partition("=")
                definitions.setdefault(name.strip().lower(), []).append(value)
        for block in selected:
            needed.update(_bib_value_names(block[3].partition(",")[2]))
    pending = list(needed)
    while pending:
        name = pending.pop()
        for value in definitions.get(name, []):
            dependencies = _bib_value_names(value) - needed
            needed.update(dependencies)
            pending.extend(dependencies)
    available_keys = {block[1] for _, _, entries, _ in databases for block in entries}
    for key in sorted(cited - available_keys):
        warnings.append(f"cited bibliography key not found: {key}")
    kept, labels = [], []
    for rel, blocks, entries, selected in databases:
        for block in blocks:
            is_string = block[0] == "string" and block[3].partition("=")[0].strip().lower() in needed
            if block in selected or is_string:
                kept.append(block[2])
        labels.append(f"{rel} ({len(selected)} of {len(entries)} entries, cited only)")
    return "\n\n".join(kept), "; ".join(labels) or None


def tex(a):
    if a.arxiv_id and not ARXIV_RE.match(a.arxiv_id):
        fail("give the arXiv ID with its version, e.g. 2609.24974v1")
    if not a.arxiv_id and not (a.source_file and a.pdf):
        fail("without an arXiv ID, give both --source-file (the TeX archive or .tex) and --pdf")
    if not NAME_RE.match(a.name):
        fail("name must use lowercase letters, digits, dots and hyphens")
    stage = Path(a.staging) / a.name
    if stage.exists() and any(stage.iterdir()):
        fail(f"staging folder already in use: {stage} (finish or clear it first)")
    src = stage / "source"
    src.mkdir(parents=True, exist_ok=True)

    # The PDF: Brian's copy if given, else this exact version from arXiv.
    if a.pdf:
        pdf = Path(a.pdf).resolve()
        if not pdf.is_file():
            fail(f"no such PDF: {pdf}")
    else:  # only reachable with an arXiv ID
        pdf = (stage / f"{a.name}.pdf").resolve()
        _download(f"https://arxiv.org/pdf/{a.arxiv_id}", pdf)
    import pymupdf
    doc = pymupdf.open(str(pdf))
    stamp = STAMP_RE.search(doc[0].get_text()) if doc.page_count and a.arxiv_id else None
    version_check = "no arXiv stamp on the PDF's first page" if a.arxiv_id else "not an arXiv paper: check the PDF and source are the same version yourself"
    if stamp:
        found = f"{stamp.group(1)}v{stamp.group(2)}"
        if found != a.arxiv_id:
            fail(f"version mismatch: the PDF is {found}, the requested source is {a.arxiv_id}. Tell Brian before going on.")
        version_check = f"PDF stamp matches {found}"

    archive = stage / "source.bin"
    if a.source_file:
        shutil.copy2(a.source_file, archive)
    else:
        _download(f"https://arxiv.org/e-print/{a.arxiv_id}", archive)
    kind = _unpack(archive, src)
    main = _find_main(src)
    warnings = []
    merged = _merge(main, src, {main.resolve()}, warnings)

    # Is there a newer version on arXiv? Report it; never block the conversion.
    newer = None
    if a.arxiv_id:
        try:
            found_newer = _newer_arxiv_version(a.arxiv_id)
        except Exception:
            warnings.append("could not check arXiv for a newer version")
        else:
            if found_newer:
                newer = f"{found_newer[0]} (updated {found_newer[1]})" if found_newer[1] else found_newer[0]
                warnings.append(f"arXiv has a newer version: {newer}. This conversion is {a.arxiv_id}, "
                                "the version requested. Ask Brian whether he wants the newer one.")

    bibtex, bibliography = "", None
    bbl = main.with_suffix(".bbl")
    if not bbl.is_file():
        bbls = list(src.rglob("*.bbl"))
        bbl = bbls[0] if len(bbls) == 1 else None
    if bbl is not None and BIB_RE.search(merged):
        bibliography = bbl.name
        bib_text = bbl.read_text(encoding="utf-8", errors="replace")
        merged = BIB_RE.sub(lambda _m: f"% ---- bibliography from {bbl.name} ----\n" + bib_text, merged, count=1)
    elif bbl is None:
        bibtex, bibliography = _bibtex_fallback(merged, src, main, warnings)

    # Figures: copy into NAME-assets; render PDF figures to PNG so Obsidian and vision can show them.
    assets = stage / f"{a.name}-assets"
    figs, missing_figs = [], []
    for g in dict.fromkeys(GRAPHIC_RE.findall(merged)):
        found = None
        for base in (main.parent, src):
            for ext in FIG_EXTS:
                cand = (base / (g.strip() + ext))
                if cand.is_file():
                    found = cand
                    break
            if found:
                break
        if found is None:
            missing_figs.append(g)
            continue
        assets.mkdir(exist_ok=True)
        flat = found.relative_to(src).as_posix().replace("/", "_")
        if found.suffix.lower() == ".pdf":
            out_png = assets / (Path(flat).stem + ".png")
            fd = pymupdf.open(str(found))
            fd[0].get_pixmap(dpi=150).save(str(out_png))
            fd.close()
        elif found.suffix.lower() in (".png", ".jpg", ".jpeg"):
            out_png = assets / flat
            shutil.copy2(found, out_png)
        else:
            missing_figs.append(f"{g} (format {found.suffix} not shown)")
            continue
        figs.append((g, f"{a.name}-assets/{out_png.name}"))

    title = TITLE_RE.search(merged)
    longest = max((len(r) for r in re.findall(r"`+", merged)), default=0)
    fence = "`" * max(4, longest + 1)  # longer than any backtick run inside, so the block can't break
    label = f"arXiv:{a.arxiv_id}" if a.arxiv_id else a.name
    lines = [f"# {label} (LaTeX source)", "",
             f"Merged LaTeX source of {label}: main file `{main.relative_to(src).as_posix()}`, "
             f"every \\input/\\include pasted in place (marked `% ---- begin/end ... ----`)"
             + (f", bibliography from `{bbl.name}`" if bbl is not None else "") + ". "
             "Custom commands are defined near the top. Figures are listed at the end.", "",
             fence + "latex", merged.strip("\n"), fence, ""]
    if bibtex:
        bib_fence = "`" * max(4, max((len(r) for r in re.findall(r"`+", bibtex)), default=0) + 1)
        lines += ["## References (BibTeX, cited entries only)", "", bib_fence + "bibtex", bibtex, bib_fence, ""]
    if figs:
        lines += ["## Figures", ""] + [f"- `{g}`: ![{Path(g).name}]({link})" for g, link in figs] + [""]
    md_text = "\n".join(lines)
    for name in (f"{a.name}.md", "native.md"):
        (stage / name).write_text(md_text, encoding="utf-8", newline="\n")
    meta = {"name": a.name, "pdf": str(pdf), "arxiv": a.arxiv_id,
            "source_url": a.source_url or (f"https://arxiv.org/abs/{a.arxiv_id}" if a.arxiv_id else None),
            "converted_with": "tex-source", "converter_version": "merge-1", "pages": doc.page_count,
            "converted": datetime.date.today().isoformat()}
    doc.close()
    (stage / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    report = {"ok": True, "staging": str(stage), "working_copy": str(stage / f"{a.name}.md"),
              "archive": kind, "main_file": main.relative_to(src).as_posix(), "version_check": version_check,
              "bibliography": bibliography, "newer_version": newer, "chars": len(merged),
              "figures": len(figs), "figures_missing": missing_figs, "warnings": warnings,
              "note": "No lean fix needed for TeX. Skim the warnings, then finalize."}
    (stage / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    out(report)


# ---------------------------------------------------------------- pages
def pages(a):
    import pymupdf

    stage = Path(a.staging) / a.name
    if not (stage / "meta.json").is_file():
        fail(f"nothing staged under {stage}")
    if not 1 <= len(a.numbers) <= 2:
        fail("render one or two pages at a time")
    meta = json.loads((stage / "meta.json").read_text(encoding="utf-8"))
    doc = pymupdf.open(meta["pdf"])
    (stage / "pages").mkdir(exist_ok=True)
    made = []
    for n in a.numbers:
        if not 1 <= n <= doc.page_count:
            fail(f"page {n} is outside 1-{doc.page_count}")
        target = stage / "pages" / f"page-{n:03d}.png"
        doc[n - 1].get_pixmap(dpi=150).save(str(target))
        made.append(str(target))
    out({"ok": True, "images": made})


# ---------------------------------------------------------------- finalize
def _prose_tokens(text):
    text = TABLE_RE.sub(" ", text)
    text = DISPLAY_RE.sub(" ", text)
    text = IMG_RE.sub(" ", text)
    text = COMMENT_RE.sub(" ", text)
    return WORD_RE.findall(text)


def _table_numbers(table):
    return Counter(NUM_RE.findall(TAG_RE.sub(" ", table)))


def compare(native, work):
    diffs = []
    # 1. Prose outside tables, display equations and images must be unchanged.
    a, b = _prose_tokens(native), _prose_tokens(work)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        diffs.append({
            "where": "prose", "change": op,
            "before": " ".join(a[max(i1 - 4, 0):i2 + 4])[:300],
            "removed": " ".join(a[i1:i2])[:300], "added": " ".join(b[j1:j2])[:300],
        })
    # 2. Each table keeps its numbers (same values, same counts).
    nt, wt = TABLE_RE.findall(native), TABLE_RE.findall(work)
    if len(nt) != len(wt):
        diffs.append({"where": "tables", "change": f"table count {len(nt)} -> {len(wt)}",
                      "note": "fine if side-by-side tables were split; check all numbers survived"})
        before = sum((_table_numbers(t) for t in nt), Counter())
        after = sum((_table_numbers(t) for t in wt), Counter())
        if before != after:
            diffs.append({"where": "tables (all)", "change": "numbers differ",
                          "lost": dict(before - after), "gained": dict(after - before)})
    else:
        for i, (t1, t2) in enumerate(zip(nt, wt), 1):
            c1, c2 = _table_numbers(t1), _table_numbers(t2)
            if c1 != c2:
                diffs.append({"where": f"table {i}", "change": "numbers differ",
                              "lost": dict(c1 - c2), "gained": dict(c2 - c1)})
    return diffs


def finalize(a):
    stage = Path(a.staging) / a.name
    if not (stage / "meta.json").is_file():
        fail(f"nothing staged under {stage}")
    meta = json.loads((stage / "meta.json").read_text(encoding="utf-8"))
    work = (stage / f"{a.name}.md").read_text(encoding="utf-8")
    native = (stage / "native.md").read_text(encoding="utf-8")

    vault = Path(a.vault)
    if not (vault / "SCHEMA.md").is_file():
        fail(f"{vault} is not a vault (no SCHEMA.md)")
    papers = vault / "raw" / "papers"
    papers.mkdir(parents=True, exist_ok=True)
    dest_md = papers / f"{a.name}.md"
    dest_assets = papers / f"{a.name}-assets"
    dest_pdf = papers / f"{a.name}.pdf"
    src_pdf = Path(meta["pdf"])
    same_pdf = dest_pdf.is_file() and src_pdf.is_file() and dest_pdf.samefile(src_pdf)
    for p in (dest_md, dest_assets, dest_pdf):
        if p.exists() and not (p == dest_pdf and same_pdf):
            fail(f"already exists, raw sources are never overwritten: {p}")
    if not src_pdf.is_file():
        fail(f"original PDF has moved or gone: {src_pdf}")

    diffs = compare(native, work)
    missing = [l for l in IMG_RE.findall(work) if not (stage / l).is_file()]
    garbled = work.count("\ufffd")
    summary = {"differences": diffs, "missing_images": missing, "garbled_left": garbled}
    if (diffs or missing) and not a.accept:
        out({"ok": False, "needs_review": True, **summary,
             "next": "Check each difference against the PDF. Fix mistakes in the working copy; "
                     "if every remaining difference is a correct fix, rerun with --accept and list them in your report."}, 2)

    body = "\n" + work.strip() + "\n"
    fm = ["---"]
    if meta.get("source_url"):
        fm.append(f"source_url: {meta['source_url']}")
    fm += [f"ingested: {datetime.date.today().isoformat()}",
           f"sha256: {hashlib.sha256(body.encode('utf-8')).hexdigest()}",
           f"converted_with: {a.converted_with or meta.get('converted_with', 'pymupdf4llm')}"]
    if meta.get("arxiv"):
        fm.append(f"arxiv: {meta['arxiv']}")
    fm += [f"source_pdf: {a.name}.pdf", "---"]
    dest_md.write_text("\n".join(fm) + "\n" + body, encoding="utf-8", newline="\n")

    if (stage / f"{a.name}-assets").is_dir():
        shutil.copytree(stage / f"{a.name}-assets", dest_assets)
    if a.move_pdf and not same_pdf:
        shutil.move(str(src_pdf), str(dest_pdf))
    elif not same_pdf:
        shutil.copy2(src_pdf, dest_pdf)

    out({"ok": True, "markdown": str(dest_md), "pdf": str(dest_pdf),
         "assets": str(dest_assets) if dest_assets.exists() else None,
         "pdf_moved": bool(a.move_pdf and not same_pdf), **summary,
         "staging_left_in_place": str(stage)})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("convert")
    c.add_argument("pdf")
    c.add_argument("--name", required=True)
    c.add_argument("--arxiv")
    c.add_argument("--source-url")
    c.add_argument("--staging", default=DEFAULT_STAGING)
    t = sub.add_parser("tex")
    t.add_argument("arxiv_id", nargs="?")
    t.add_argument("--name", required=True)
    t.add_argument("--pdf")
    t.add_argument("--source-file")
    t.add_argument("--source-url")
    t.add_argument("--staging", default=DEFAULT_STAGING)
    g = sub.add_parser("pages")
    g.add_argument("name")
    g.add_argument("numbers", nargs="+", type=int)
    g.add_argument("--staging", default=DEFAULT_STAGING)
    f = sub.add_parser("finalize")
    f.add_argument("name")
    f.add_argument("--vault", required=True)
    f.add_argument("--move-pdf", action="store_true")
    f.add_argument("--accept", action="store_true")
    f.add_argument("--staging", default=DEFAULT_STAGING)
    f.add_argument("--converted-with")
    a = p.parse_args()
    {"convert": convert, "tex": tex, "pages": pages, "finalize": finalize}[a.cmd](a)


if __name__ == "__main__":
    main()
