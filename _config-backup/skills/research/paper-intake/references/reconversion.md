# Re-convert a paper without losing the first attempt

Use only when Brian explicitly requests a re-conversion. Otherwise the normal
existing-source check still stops the task.

## 1. Check the existing attempt before moving anything

- Confirm the exact paper/version, published Markdown, assets, original PDF and
  staging folder. Check that the proposed archive destination does not exist;
  never overwrite an earlier archive.
- Keep the original PDF in `raw/papers/` when requested. Record its hash and
  modification time so an in-place re-conversion can demonstrate it was untouched.
- Inspect the installed finalizer's existing-file behavior before running it. Its
  same-file exception must use actual file identity, not merely matching names or
  contents; a different existing PDF must still be rejected.

## 2. Archive both staging and published output

1. Rename `inbox/pdf-tests/<name>/` to `inbox/pdf-tests/<name>-first-try/`, or to
   another explicitly approved unused archive name.
2. Resolve collisions inside that archive before moving published files into it.
   Keep the staged `<name>.md` as `<name>-working.md` and the staged
   `<name>-assets/` as `<name>-staging-assets/` if those names would collide.
3. Move `raw/papers/<name>.md` and `raw/papers/<name>-assets/` into the archive
   under their original names. This preserves the published Markdown's asset links.
4. Leave the PDF in `raw/papers/`. Verify the archived output was preserved rather
   than overwritten; do not delete duplicate staging files merely to clear names.

## 3. Re-run the converter against the retained PDF

Use the skill's converter Python and `scripts/paper_intake.py` with these arguments:

```text
tex <id>v<n> --name <name> --pdf "C:/vaults/<vault>/raw/papers/<name>.pdf"
finalize <name> --vault "C:/vaults/<vault>"
```

Omit `--move-pdf`. Do not temporarily remove the retained PDF or weaken the
no-overwrite rule to make finalization pass. When source and destination are the
same file, the finalizer skips the PDF transfer and still creates the new Markdown
and assets. A normal automatic bibliography fallback belongs in both the working
copy and `native.md`, so it must not require `--accept`.

## 4. Check the requested invariants on the actual result

- Count emitted reference entries, excluding `@string` definitions, and compare
  included keys with cited keys. Report the actual included and missing counts;
  never hard-code a count from another paper.
- For a bibliography-only re-conversion, compare the LaTeX block byte-for-byte
  with the archived published attempt. Do not compare entire Markdown files:
  frontmatter and the references section are expected to differ.
- Equality between the new working copy and new `native.md` is a separate check;
  it does not prove the old paper text was preserved.
- Confirm that the retained PDF's contents and modification time are unchanged,
  and that the new image links resolve.

## 5. Finish with a short, grounded report

Log that the paper was re-converted and why, identify the archived attempt, report
both reference coverage and LaTeX identity, and commit the requested vault changes.
State any remaining approval separately from completed conversion work. Do not
turn the re-conversion into ingestion or a new audit/test framework.
