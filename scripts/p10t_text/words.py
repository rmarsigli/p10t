"""The one word count p10t uses.

Every density figure in the system divides by a word count, so the count has
to be one number, computed one way, by one piece of code. Before this module
there were three: the exporter skipped a bare dialogue dash, `scene-budget`
counted it as a word, and the analysis skills asked the model to count by
eye. On a dialogue-heavy chapter in Portuguese the first two disagreed by one
word per line of dialogue, and the third was never the same twice.

Two rules, both deliberate:

- **A word is a whitespace-separated token carrying at least one letter or
  digit.** A bare dash opening a line of dialogue, an ellipsis, a lone emoji
  or a stray `&` is punctuation, not a word.

- **Prose is what the reader reads as the text.** What counts as prose
  depends on what kind of file it is:

  chapter  Headings are scaffolding — the title, `## n - name - budget` scene
           headers, notes — and never count. A blockquote before the first
           paragraph is an epigraph and does not count either.
  piece    An article, post or newsletter. Headings are part of what the
           reader reads and count; YAML frontmatter is the piece's contract
           and does not.

  In both, HTML comment blocks are notes and never count: a line holding
  `<!--` and every line up to the one holding `-->` are skipped whole.
"""
from pathlib import Path

CHAPTER = "chapter"
PIECE = "piece"

#: Line kinds yielded by iter_lines.
PROSE = "prose"
SCENE = "scene"
SKIP = "skip"


def count_words(text):
    """Count tokens carrying at least one alphanumeric character."""
    return sum(1 for token in text.split()
               if any(char.isalnum() for char in token))


def _frontmatter_end(lines):
    """Index of the line closing a leading YAML frontmatter block, or -1."""
    if not lines or lines[0].strip() != "---":
        return -1
    for index in range(1, len(lines)):
        if lines[index].strip() in ("---", "..."):
            return index
    return -1


def iter_lines(text, mode=CHAPTER):
    """Yield (kind, line) for every line of a markdown file.

    kind is PROSE for text that counts, SCENE for a chapter's `## ` scene
    header (chapter mode only), and SKIP for everything else.
    """
    if mode not in (CHAPTER, PIECE):
        raise ValueError("mode must be %r or %r" % (CHAPTER, PIECE))

    lines = text.splitlines()
    skip_until = _frontmatter_end(lines) if mode == PIECE else -1
    in_comment = False
    seen_prose = False

    for index, line in enumerate(lines):
        if index <= skip_until:
            yield SKIP, line
            continue

        if "<!--" in line:
            in_comment = True
        if in_comment:
            if "-->" in line:
                in_comment = False
            yield SKIP, line
            continue

        stripped = line.strip()

        if mode == CHAPTER:
            if line.startswith("## ") or line.startswith("##\t"):
                yield SCENE, line
                continue
            if line.startswith("#"):
                yield SKIP, line
                continue
            if not seen_prose and stripped.startswith(">"):
                yield SKIP, line
                continue

        if stripped:
            seen_prose = True
            yield PROSE, line
        else:
            yield SKIP, line


def count_prose(text, mode=CHAPTER):
    """Words of prose in a markdown text, by the rules above."""
    return sum(count_words(line) for kind, line in iter_lines(text, mode)
               if kind == PROSE)


def count_file(path, mode=CHAPTER):
    return count_prose(Path(path).read_text(encoding="utf-8"), mode)


#: Reports critique-text and analyze-text write beside a piece.
PIECE_REPORTS = ("_analysis", "_critique")


def is_satellite(path, mode=CHAPTER):
    """Whether a file belongs to another file rather than being one itself.

    In a manuscript every `{id}_{anything}.md` is a satellite — an outline,
    an analysis, a draft — because chapter ids never contain `_`. A piece's
    name is the author's and may well contain one (`2026-11_launch.md`), so
    for pieces only the reports the text skills write are satellites.
    """
    path = Path(path)
    if mode == PIECE:
        return (path.stem.endswith(PIECE_REPORTS)
                or path.name.startswith("_collection"))
    return "_" in path.name
