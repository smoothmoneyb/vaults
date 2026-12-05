"""Offline end-to-end bibliography tests; temporary files stay in scratch."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest

import pymupdf

SCRIPT = Path(os.environ.get("PAPER_INTAKE_SCRIPT", Path(__file__).with_name("paper_intake.py")))


class BibliographyTests(unittest.TestCase):
    def setUp(self):
        local_appdata = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        tmp_root = local_appdata / "hermes" / "cache" / "scratch" / "paper-intake-tests"
        tmp_root.mkdir(exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=tmp_root)
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_tex(self, tex, files):
        archive = self.root / "source.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            for name, text in {"main.tex": "\\documentclass{article}\n" + tex, **files}.items():
                data = text if isinstance(text, bytes) else text.encode("utf-8")
                item = tarfile.TarInfo(name)
                item.size = len(data)
                tar.addfile(item, io.BytesIO(data))
        pdf = self.root / "input.pdf"
        with pymupdf.open() as doc:
            doc.new_page().insert_text((72, 72), "Offline bibliography test")
            doc.save(pdf)
        self.staging = self.root / "staging"
        result = subprocess.run([sys.executable, str(SCRIPT), "tex", "--name", "test", "--source-file", str(archive), "--pdf", str(pdf), "--staging", str(self.staging)], text=True, capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.stage = self.staging / "test"
        self.assertEqual(report, json.loads((self.stage / "report.json").read_text(encoding="utf-8")))
        md = (self.stage / "test.md").read_text(encoding="utf-8")
        self.assertEqual(md, (self.stage / "native.md").read_text(encoding="utf-8"))
        return md, report

    def test_named_bibliography_is_cited_only_in_database_order(self):
        a = '@article{alpha,\n  title = {Alpha {nested} title},\n  year = 2026\n}'
        b = '@book{beta, title = "Beta", year = 2025}'
        unused = '@misc{unused, title = {Not cited}}'
        md, report = self.run_tex(r"\citep{beta,alpha}\bibliography{main}", {"main.bib": a + "\n\n" + unused + "\n\n" + b})
        heading = "## References (BibTeX, cited entries only)"
        self.assertIn(heading, md)
        refs = md.split(heading, 1)[1]
        self.assertIn(a, refs)
        self.assertIn(b, refs)
        self.assertNotIn(unused, refs)
        self.assertLess(refs.index(a), refs.index(b))
        self.assertEqual(report["bibliography"], "main.bib (2 of 3 entries, cited only)")
        vault = self.root / "vault"
        vault.mkdir()
        (vault / "SCHEMA.md").write_text("# Test vault\n", encoding="utf-8")
        finalized = subprocess.run([sys.executable, str(SCRIPT), "finalize", "test", "--vault", str(vault), "--staging", str(self.staging)], text=True, capture_output=True, timeout=60)
        self.assertEqual(finalized.returncode, 0, finalized.stdout + finalized.stderr)
        self.assertEqual(json.loads(finalized.stdout)["differences"], [])

    def test_all_requested_citation_variants_stars_options_and_comma_lists(self):
        commands = ['cite', 'citet', 'citep', 'citeauthor', 'citeyear', 'citealp', 'Citet', 'textcite', 'parencite', 'autocite', 'nocite']
        citations, entries = [], []
        for index, command in enumerate(commands):
            for star in ['', '*']:
                key = f'key{index}{"s" if star else "n"}'
                citations.append('\\' + command + star + ' [see {nested [note]}][p. 7] {' + key + ', shared}')
                entries.append('@misc{' + key + ', title={Requested citation}}')
        entries.append('@misc{shared, title={Shared reference}}')
        md, report = self.run_tex('\\input{section}\n\\bibliography{main}', {'section.tex': '\n'.join(citations), 'main.bib': '\n\n'.join(entries) + '\n@misc{unused, title={Unused}}'})
        refs = md.split('## References (BibTeX, cited entries only)', 1)[1] if '## References' in md else ''
        for entry in entries:
            self.assertIn(entry, refs)
        self.assertNotIn('@misc{unused,', refs)
        self.assertEqual(report['bibliography'], 'main.bib (23 of 24 entries, cited only)')


    def test_nocite_star_includes_every_entry_from_every_named_bib(self):
        a = '@misc{a, title={A}}'
        b = '@misc{b, title={B}}'
        md, report = self.run_tex(r'\nocite{*}\bibliography{first,second.bib}', {'first.bib': a, 'second.bib': b})
        self.assertIn(a, md)
        self.assertIn(b, md)
        self.assertLess(md.index(a), md.index(b))
        self.assertIn('first.bib (1 of 1 entries', report['bibliography'])
        self.assertIn('second.bib (1 of 1 entries', report['bibliography'])


    def test_used_string_definitions_are_kept_verbatim_with_transitive_dependencies(self):
        base = '@STRING{base = {Publisher}}'
        used = '@string{journalName = BASE # " Review"}'
        unused = '@string{unused = {Must not be included}}'
        entry = '@article{keep, title = {literal unused}, journal = journalName}'
        other = '@misc{drop, publisher=unused}'
        md, report = self.run_tex(r'\cite{keep}\bibliography{main}', {'main.bib': '\n'.join([base, used, unused, entry, other])})
        refs = md.split('## References (BibTeX, cited entries only)', 1)[1]
        self.assertIn(base, refs)
        self.assertIn(used, refs)
        self.assertIn(entry, refs)
        self.assertNotIn(unused, refs)
        self.assertNotIn(other, refs)
        self.assertLess(refs.index(base), refs.index(used))
        self.assertEqual(report['bibliography'], 'main.bib (1 of 2 entries, cited only)')


    def test_missing_cited_keys_are_reported_once_without_inventing_entries(self):
        entry = '@misc{known, title={Known}}'
        md, report = self.run_tex(r'\cite{known,lost}\citeyear*[p. 2]{lost,MissingCase}\bibliography{main}', {'main.bib': entry})
        warnings = '\n'.join(report['warnings'])
        self.assertIn('cited bibliography key not found: lost', warnings)
        self.assertIn('cited bibliography key not found: MissingCase', warnings)
        self.assertEqual(warnings.count('cited bibliography key not found: lost'), 1)
        self.assertEqual(report['bibliography'], 'main.bib (1 of 1 entries, cited only)')
        self.assertNotIn('@misc{lost,', md)


    def test_comments_verbatim_and_escaped_backslashes_are_not_citations(self):
        tex = '\n'.join([
            r'\cite{keep} % \cite{commented}',
            r'\verb|\cite{inline}|',
            r'\begin{verbatim}\cite{block}\end{verbatim}',
            r'\begin{lstlisting}\nocite{*}\end{lstlisting}',
            r'\\cite{escaped}',
            r'\\% \cite{aftercomment}',
            r'\% \cite{keep2}',
            r'\bibliography{main}',
        ])
        entries = ['@misc{' + k + ', title={Example}}' for k in ['keep', 'keep2', 'commented', 'inline', 'block', 'escaped', 'aftercomment']]
        md, report = self.run_tex(tex, {'main.bib': '\n'.join(entries)})
        refs = md.split('## References (BibTeX, cited entries only)', 1)[1]
        self.assertIn(entries[0], refs)
        self.assertIn(entries[1], refs)
        for entry in entries[2:]:
            self.assertNotIn(entry, refs)
        self.assertEqual(report['bibliography'], 'main.bib (2 of 7 entries, cited only)')


    def test_commented_verbatim_delimiters_do_not_hide_live_citation(self):
        entry = '@misc{keep, title={Live citation}}'
        tex = '\n'.join([
            r'% \begin{verbatim}',
            r'\cite{keep}',
            r'% \end{verbatim}',
            r'\bibliography{main}',
        ])
        md, report = self.run_tex(tex, {'main.bib': entry})
        self.assertIn(entry, md)
        self.assertEqual(report['bibliography'], 'main.bib (1 of 1 entries, cited only)')
        self.assertEqual(report['warnings'], [])


    def test_only_archive_bib_is_used_when_tex_names_none(self):
        entry = '@misc{keep, title={Only database}}'
        md, report = self.run_tex(r'\cite{keep}', {'references.bib': entry})
        self.assertIn(entry, md)
        self.assertEqual(report['bibliography'], 'references.bib (1 of 1 entries, cited only)')


    def test_escaped_bibliography_command_uses_the_only_archive_bib(self):
        entry = '@misc{keep, title={Only database}}'
        md, report = self.run_tex(r'\cite{keep}\\bibliography{missing}', {'references.bib': entry})
        self.assertIn(entry, md)
        self.assertEqual(report['bibliography'], 'references.bib (1 of 1 entries, cited only)')
        self.assertFalse(any('missing.bib' in warning for warning in report['warnings']))
        self.assertEqual(report['warnings'], [])


    def test_existing_bbl_is_preferred_without_bibtex_fallback(self):
        bbl = '\\begin{thebibliography}{1}\n\\bibitem{keep} Formatted reference.\n\\end{thebibliography}'
        md, report = self.run_tex(r'\cite{keep}\bibliography{main}', {'main.bbl': bbl, 'main.bib': '@misc{keep, title={Raw entry}}'})
        self.assertIn(bbl, md)
        self.assertNotIn('## References (BibTeX, cited entries only)', md)
        self.assertEqual(report['bibliography'], 'main.bbl')
        self.assertEqual(report['warnings'], [])

    def test_reference_fence_is_longer_than_any_embedded_backticks(self):
        entry = '@misc{keep, title={Includes `````` embedded backticks}}'
        md, _ = self.run_tex(r'\cite{keep}\bibliography{main}', {'main.bib': entry})
        refs = md.split('## References (BibTeX, cited entries only)\n\n', 1)[1]
        self.assertTrue(refs.startswith('```````bibtex\n'))
        self.assertTrue(refs.endswith('\n```````\n'))
        self.assertIn(entry, refs)

    def test_empty_bibliography_declaration_uses_the_only_bib(self):
        entry = '@misc{keep, title={Only source}}'
        md, report = self.run_tex(r'\cite{keep}\bibliography{}', {'nested/only.bib': entry})
        self.assertIn(entry, md)
        self.assertEqual(report['bibliography'], 'nested/only.bib (1 of 1 entries, cited only)')

    def test_multiple_unnamed_bibs_warn_instead_of_guessing(self):
        md, report = self.run_tex(r'\cite{keep}\bibliography{}', {'one.bib': '@misc{keep, title={One}}', 'two.bib': '@misc{other, title={Two}}'})
        self.assertNotIn('## References (BibTeX, cited entries only)', md)
        self.assertTrue(any('unambiguous .bib' in w for w in report['warnings']))
        self.assertTrue(any('cited bibliography key not found: keep' in w for w in report['warnings']))

    def test_missing_named_bib_is_not_replaced_with_an_unrelated_database(self):
        entry = '@misc{keep, title={Wrong database}}'
        md, report = self.run_tex(r'\cite{keep}\bibliography{missing}', {'other.bib': entry})
        self.assertNotIn(entry, md)
        self.assertTrue(any('missing.bib' in w for w in report['warnings']))

    def test_bibliography_paths_cannot_read_outside_source_archive(self):
        outside = '@misc{keep, title={Outside archive}}'
        (self.root / 'outside.bib').write_text(outside, encoding='utf-8')
        md, report = self.run_tex(r'\cite{keep}\bibliography{../../../outside}', {})
        self.assertNotIn(outside, md)
        self.assertTrue(any('inside source archive' in w for w in report['warnings']))

    def test_parenthesized_and_braced_entries_are_copied_verbatim(self):
        a = '@article(parent,\n title = "A ) quote {and braces}",\n author={Müller, A.}\n)'
        b = '@misc{braced, title={A nested {title} with @article{not-an-entry}}, note="A } literal"}'
        md, report = self.run_tex(r'\cite{braced,parent}\bibliography{main}', {'main.bib': '% @misc{commented, title={Ignored}}\n' + a + '\n' + b})
        refs = md.split('## References (BibTeX, cited entries only)', 1)[1]
        self.assertIn(a, refs)
        self.assertIn(b, refs)
        self.assertLess(refs.index(a), refs.index(b))
        self.assertEqual(report['bibliography'], 'main.bib (2 of 2 entries, cited only)')

    def test_string_dependencies_work_across_named_files(self):
        definition = '@string{publisher = {Original publisher}}'
        entry = '@misc{keep, publisher=PUBLISHER}'
        md, report = self.run_tex(r'\cite{keep}\bibliography{strings,entries}', {'strings.bib': definition, 'entries.bib': entry})
        self.assertIn(definition, md)
        self.assertIn(entry, md)
        self.assertEqual(report['warnings'], [])

    def test_cyclic_string_definitions_do_not_loop_or_duplicate(self):
        first, second = '@string{a = b}', '@string{b = a}'
        md, _ = self.run_tex(r'\cite{keep}\bibliography{main}', {'main.bib': '\n'.join([first, second, '@misc{keep, publisher=a}'])})
        self.assertEqual(md.count(first), 1)
        self.assertEqual(md.count(second), 1)

    def test_uncited_database_produces_no_reference_entries(self):
        entry = '@misc{unused, title={Not used}}'
        md, report = self.run_tex(r'\bibliography{main}', {'main.bib': entry})
        self.assertNotIn(entry, md)
        self.assertNotIn('## References (BibTeX, cited entries only)', md)
        self.assertEqual(report['bibliography'], 'main.bib (0 of 1 entries, cited only)')


    def test_unreadable_bibliography_encoding_warns_instead_of_crashing(self):
        md, report = self.run_tex(r'\cite{keep}\bibliography{main}', {'main.bib': b'@misc{keep, title={' + bytes([255]) + b'}}'})
        self.assertTrue(any('could not read bibliography file main.bib' in w for w in report['warnings']))
        self.assertTrue(any('cited bibliography key not found: keep' in w for w in report['warnings']))
        self.assertNotIn('## References (BibTeX, cited entries only)', md)


    def test_unterminated_bibtex_block_with_trailing_escape_is_not_emitted(self):
        md, report = self.run_tex(r'\cite{broken}\bibliography{main}', {'main.bib': '@misc{broken, title={Bad}' + chr(92)})
        self.assertTrue(any('unterminated BibTeX block' in w for w in report['warnings']))
        self.assertTrue(any('cited bibliography key not found: broken' in w for w in report['warnings']))
        self.assertNotIn('## References (BibTeX, cited entries only)', md)


if __name__ == "__main__":
    unittest.main(verbosity=2)
