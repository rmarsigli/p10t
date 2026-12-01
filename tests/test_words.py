"""Tests for p10t_text: the one word count, scene-budget, and wordcount.

Every density in the system divides by this count, so the tests pin both the
rules (what is a word, what is prose) and the agreement between tools: the
exporter, scene-budget and wordcount must report the same figure for the
same chapter, or a revision's before → after compares two different rulers.
"""
import io
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))

from p10t_export.chapters import find_chapters
from p10t_export.parse import parse_chapter
from p10t_text import scenes, wordcount
from p10t_text.words import (CHAPTER, PIECE, PROSE, SCENE, count_prose,
                             count_words, is_satellite, iter_lines)
from tests import fixtures


def _collect(main, argv):
    lines, errors = [], []
    code = main(argv, out=lines.append, err=errors.append)
    return code, lines, errors


class TestCountWords(unittest.TestCase):
    def test_a_bare_dialogue_dash_is_not_a_word(self):
        self.assertEqual(count_words("— Você leu?"), 2)
        self.assertEqual(count_words("– Li."), 1)

    def test_punctuation_and_symbols_are_not_words(self):
        self.assertEqual(count_words("Wait … & — 🚀 then go"), 3)

    def test_accented_single_letter_words_count(self):
        # "é" is among the commonest words in Portuguese.
        self.assertEqual(count_words("É isso, e é tudo."), 5)

    def test_numbers_and_hashtags_count(self):
        self.assertEqual(count_words("3 km, #produtividade"), 3)


class TestChapterMode(unittest.TestCase):
    def test_headings_never_count(self):
        text = "# 3\n\nOne two.\n\n## 1 - Arrival - 300\n\nThree.\n\n### note\n"
        self.assertEqual(count_prose(text, CHAPTER), 3)

    def test_scene_headers_are_reported_as_scenes(self):
        kinds = [k for k, _ in iter_lines("## 1 - A - 10\nx\n", CHAPTER)]
        self.assertEqual(kinds, [SCENE, PROSE])

    def test_html_comment_blocks_never_count(self):
        text = "One.\n<!-- a note\nspanning lines -->\nTwo.\n<!-- inline --> x y\n"
        self.assertEqual(count_prose(text, CHAPTER), 2)

    def test_leading_epigraph_does_not_count(self):
        text = "# 1\n\n> Words of someone else.\n\nThe chapter starts.\n"
        self.assertEqual(count_prose(text, CHAPTER), 3)

    def test_a_quote_after_the_prose_starts_counts(self):
        text = "The chapter starts.\n\n> A letter she read.\n"
        self.assertEqual(count_prose(text, CHAPTER), 7)

    def test_frontmatter_is_prose_in_a_chapter(self):
        # Chapters have no frontmatter convention; nothing is skipped silently.
        self.assertEqual(count_prose("---\nx\n---\nOne.\n", CHAPTER), 2)


class TestPieceMode(unittest.TestCase):
    def test_headings_count_in_a_piece(self):
        text = "# Seven ways to fail\n\n## First\n\nYou start.\n"
        self.assertEqual(count_prose(text, PIECE), 7)

    def test_frontmatter_never_counts(self):
        text = "---\ntype: social\npurpose: \"x y z\"\n---\nOne two.\n"
        self.assertEqual(count_prose(text, PIECE), 2)

    def test_an_unclosed_frontmatter_is_prose(self):
        self.assertEqual(count_prose("---\nOne two.\n", PIECE), 2)

    def test_mode_is_validated(self):
        with self.assertRaises(ValueError):
            list(iter_lines("x", "novel"))


class TestSatellites(unittest.TestCase):
    def test_any_underscore_is_a_chapter_satellite(self):
        self.assertTrue(is_satellite("01.01_outline.md"))
        self.assertFalse(is_satellite("01.01.md"))

    def test_pieces_may_carry_underscores(self):
        self.assertFalse(is_satellite("2026-11_launch.md", PIECE))
        self.assertTrue(is_satellite("2026-11_launch_critique.md", PIECE))
        self.assertTrue(is_satellite("post_analysis.md", PIECE))
        self.assertTrue(is_satellite("_collection_analysis.md", PIECE))


class TestOneCountEverywhere(unittest.TestCase):
    def test_exporter_and_wordcount_agree_on_every_accepted_chapter(self):
        found = find_chapters(fixtures.BOOK_MANUSCRIPT, "chapter",
                              fixtures.NAMING)
        checked = 0
        for chapter in found:
            parsed = parse_chapter(chapter)
            if not parsed.accepted:
                continue
            text = pathlib.Path(chapter.path).read_text(encoding="utf-8")
            self.assertEqual(parsed.words, count_prose(text, CHAPTER),
                             chapter.chapter_id)
            checked += 1
        self.assertGreater(checked, 1)

    def test_scene_budget_total_is_the_wordcount(self):
        path = fixtures.BOOK_MANUSCRIPT / "01.04" / "01.04.md"
        code, lines, _ = _collect(scenes.main, [str(path)])
        self.assertEqual(code, 0)
        total = next(l for l in lines if l.strip().startswith("TOTAL"))
        loose = next((l for l in lines if "before first" in l), None)
        reported = int(total.split()[2]) + (int(loose.split()[-2]) if loose else 0)
        text = path.read_text(encoding="utf-8")
        self.assertEqual(reported, count_prose(text, CHAPTER))


class TestSceneBudget(unittest.TestCase):
    def test_header_forms(self):
        self.assertEqual(scenes.parse_header("## 2 - The six minutes - 900"),
                         ("2 - The six minutes", 900))
        self.assertEqual(scenes.parse_header("## 1 — Chegada — 1.100"),
                         ("1 - Chegada", 1100))
        self.assertEqual(scenes.parse_header("## 3 · Fim · 300 · SET PIECE"),
                         ("3 - Fim", 300))

    def test_segment_one_is_never_the_budget(self):
        self.assertEqual(scenes.parse_header("## 3 - Not separating"),
                         ("3 - Not separating", 0))

    def test_a_chapter_id_in_a_title_is_not_a_budget(self):
        self.assertEqual(scenes.parse_header("## `01.03` - The vest"),
                         ("`01.03` - The vest", 0))

    def test_report_with_scenes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "01.01.md"
            path.write_text(
                "# 1\n\nLoose words here.\n\n## 1 — Chegada — 1.100\n\n"
                "— Você leu?\n\n— Li.\n\n## 2 - Sem orçamento\n\nUma frase só aqui.\n",
                encoding="utf-8")
            code, lines, _ = _collect(scenes.main, [str(path)])
        self.assertEqual(code, 0)
        rows = {l.split("  ")[1].strip(): l for l in lines if l.startswith("  1 -")
                or l.startswith("  2 -")}
        self.assertTrue(rows["1 - Chegada"].rstrip().endswith("1100        3    -1097"))
        self.assertIn("Sem orçamento", lines[4])
        self.assertTrue(any("before first scene header" in l and " 3 " in l
                            for l in lines))

    def test_no_headers_is_a_plain_count_never_a_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "01.01.md"
            path.write_text("# 1\n\nStraight through, as written.\n", encoding="utf-8")
            code, lines, errors = _collect(scenes.main, [str(path)])
        self.assertEqual(code, 0)
        self.assertEqual(lines[1], "  4 words, no scene headers")
        self.assertEqual(errors, [])

    def test_satellites_skipped_when_globbing_honoured_when_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            chapter = pathlib.Path(tmp) / "01.01.md"
            outline = pathlib.Path(tmp) / "01.01_outline.md"
            chapter.write_text("One.\n", encoding="utf-8")
            outline.write_text("## Obligations\n\nTwo words.\n", encoding="utf-8")
            _, both, _ = _collect(scenes.main, [str(chapter), str(outline)])
            _, alone, _ = _collect(scenes.main, [str(outline)])
        self.assertFalse(any("outline" in l for l in both))
        self.assertTrue(alone[0].endswith("01.01_outline.md"))

    def test_exit_codes(self):
        self.assertEqual(_collect(scenes.main, [])[0], 2)
        self.assertEqual(_collect(scenes.main, ["/no/such/file.md"])[0], 1)
        self.assertEqual(_collect(scenes.main, ["--help"])[0], 0)


class TestWordcount(unittest.TestCase):
    def test_one_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "01.01.md"
            path.write_text("# 1\n\n— Você leu?\n", encoding="utf-8")
            code, lines, _ = _collect(wordcount.main, [str(path)])
        self.assertEqual(code, 0)
        self.assertEqual(lines, ["%8d  %s" % (2, path)])

    def test_several_files_have_a_total_and_skip_satellites(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = pathlib.Path(tmp) / "01.01.md"
            b = pathlib.Path(tmp) / "01.02.md"
            s = pathlib.Path(tmp) / "01.01_analysis.md"
            a.write_text("One two.\n", encoding="utf-8")
            b.write_text("Three.\n", encoding="utf-8")
            s.write_text("Not counted at all.\n", encoding="utf-8")
            _, lines, _ = _collect(wordcount.main, [str(a), str(b), str(s)])
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[-1], "%8d  total" % 3)

    def test_piece_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "post.md"
            path.write_text('---\ntype: social\npurpose: "one two three"\n---\n'
                            "# A title\n\nBody.\n", encoding="utf-8")
            _, chapter, _ = _collect(wordcount.main, [str(path)])
            _, piece, _ = _collect(wordcount.main, ["--piece", str(path)])
        # Chapter: frontmatter is prose, the heading is not.
        self.assertEqual(chapter[0].split()[0], "7")
        # Piece: the heading is prose, the frontmatter is not.
        self.assertEqual(piece[0].split()[0], "3")

    def test_stdin(self):
        lines = []
        old = sys.stdin
        sys.stdin = io.StringIO("— Você leu?\n\n— Li.\n")
        try:
            code = wordcount.main(["-"], out=lines.append, err=lambda m: None)
        finally:
            sys.stdin = old
        self.assertEqual((code, lines), (0, ["%8d  -" % 3]))

    def test_usage_errors(self):
        self.assertEqual(_collect(wordcount.main, [])[0], 2)
        self.assertEqual(_collect(wordcount.main, ["--words", "x.md"])[0], 2)
        self.assertEqual(_collect(wordcount.main, ["/no/such.md"])[0], 1)

    def test_help_goes_to_standard_output(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = wordcount.main(["--help"])
        self.assertEqual(code, 0)
        self.assertIn("--piece", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
