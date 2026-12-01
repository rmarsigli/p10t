"""wordcount — the word count every density figure divides by.

    wordcount [--piece] <file.md> [file.md ...]
    sed -n '12,40p' chapter.md | wordcount -

Prints one line per file, `words  path`, and a total when given several.
`-` reads standard input, so one scene or one passage can be counted by
the same rules as the whole file.

  --piece   the file is an article, post or newsletter rather than a chapter:
            headings count as prose and YAML frontmatter does not.

The rules are in p10t_text/words.py and are the same for every p10t tool:
a word is a token carrying at least one letter or digit, so a bare dialogue
dash is not one; in a chapter, headings, HTML comment blocks and a leading
epigraph never count.

Skills call this instead of counting by eye. A density figure is
occurrences / words × 1000, and a count that differs between runs makes the
before → after of a revision meaningless.

Given several paths, satellite files are skipped — in a manuscript any
{id}_{anything}.md, for pieces only the _analysis and _critique reports;
given exactly one path, it is honoured whatever its name.

Exit status: 0 when every file was read, 1 when a file is missing, 2 on
a usage error.
"""
import sys
from pathlib import Path

from .words import CHAPTER, PIECE, count_file, count_prose, is_satellite


def main(argv=None, out=print, err=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    err = err or (lambda message: print(message, file=sys.stderr))

    if argv and argv[0] in ("-h", "--help"):
        out(__doc__.strip())
        return 0

    mode = CHAPTER
    if "--piece" in argv:
        argv.remove("--piece")
        mode = PIECE
    unknown = [a for a in argv if a.startswith("--")]
    if unknown or not argv:
        err("wordcount: usage: wordcount [--piece] <file.md> [file.md ...]")
        return 2

    if argv == ["-"]:
        out("%8d  -" % count_prose(sys.stdin.read(), mode))
        return 0

    for name in argv:
        if not Path(name).is_file():
            err("wordcount: no such file: %s" % name)
            return 1

    files = argv if len(argv) == 1 else [f for f in argv
                                         if not is_satellite(f, mode)]
    if not files:
        err("wordcount: no countable files among the paths given")
        return 1

    total = 0
    for name in files:
        words = count_file(name, mode)
        total += words
        out("%8d  %s" % (words, name))
    if len(files) > 1:
        out("%8d  total" % total)
    return 0
