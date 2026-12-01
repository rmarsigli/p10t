"""scene-budget — per-scene word counts against the budgets written in the headers.

    scene-budget <file.md> [file.md ...]

While a chapter is being drafted, its scenes may carry headers of the form

    ## 2 - The six minutes - 900

where the trailing number is the word budget from the chapter outline. This
reads those headers back and reports what was written against what was
planned, so the budget sits next to the cursor instead of in another file.

  - The separator is a hyphen; em dash and middle dot are also accepted.
  - Thousands separators are accepted: 1.100 and 1,100 both mean 1100.
  - A header with no trailing number is counted, never judged.
  - A file with no scene headers reports a plain word count, never a warning.
  - Words are counted by p10t_text.words, the same count every p10t tool
    uses: headings, HTML comment blocks and a leading epigraph never count,
    and a bare dialogue dash is not a word.
  - Given several paths, satellite files ({id}_outline.md, …) are skipped;
    given exactly one, it is honoured whatever its name.

The headers are scaffolding: they are removed when the chapter is finished.
A chapter with no scene headers is a legitimate way to write and this tool
never treats it as a defect.

Exit status is 0 whenever the files could be read. Being over or under budget
is information, not failure.
"""
import re
import sys
from pathlib import Path

from .words import CHAPTER, PROSE, SCENE, count_words, is_satellite, iter_lines

BUDGET = re.compile(r"^[0-9][0-9.,]*$")
RULE = "  " + "-" * 68
ROW = "  %-36s %8s %8s %8s"


def parse_header(line):
    """Return (title, budget) for a `## ` header; budget 0 means none.

    The header is split on its separator and the budget is the last segment
    that is *nothing but* a number. Two guards make that reliable:

      - Segment 1 is never the budget. "## 3 - Not separating" carries a
        scene number and no budget, and must not be read as one.
      - The segment must be a bare number, so a chapter id inside a title —
        "## `01.03` - The vest" — is not mistaken for a budget of 103.

    Splitting also makes the separator irrelevant: "-", "—" and "·" all work,
    and a trailing note ("- SET PIECE") sits in its own segment and is ignored.
    """
    rest = line[3:]
    title = rest.strip()

    # Whichever separator is actually in use yields the most segments.
    parts = rest.split("—")
    for sep in ("·", " - "):
        candidate = rest.split(sep)
        if len(candidate) > len(parts):
            parts = candidate
    if len(parts) < 2:
        return title, 0

    for i in range(len(parts) - 1, 0, -1):
        segment = parts[i].strip()
        if BUDGET.match(segment):
            budget = int(re.sub(r"[.,]", "", segment))
            title = " - ".join(p.strip() for p in parts[:i])
            return title, budget
    return title, 0


def _delta(actual, budget):
    return "%+d" % (actual - budget) if budget > 0 else "-"


def report(path, out):
    text = Path(path).read_text(encoding="utf-8")
    scenes = []           # [title, budget, words]
    loose = 0

    for kind, line in iter_lines(text, CHAPTER):
        if kind == SCENE:
            title, budget = parse_header(line)
            scenes.append([title, budget, 0])
        elif kind == PROSE:
            words = count_words(line)
            if scenes:
                scenes[-1][2] += words
            else:
                loose += words

    out(str(path))
    if not scenes:
        # No scene headers. This is a choice, not an omission — say the
        # number and stop. Nothing here suggests adding them.
        out("  %d words, no scene headers" % loose)
        out("")
        return

    out(ROW % ("scene", "target", "actual", "delta"))
    out(RULE)
    for title, budget, words in scenes:
        out(ROW % (title, budget if budget > 0 else "-", words,
                   _delta(words, budget)))
    out(RULE)
    total_words = sum(s[2] for s in scenes)
    total_budget = sum(s[1] for s in scenes)
    out(ROW % ("TOTAL", total_budget if total_budget > 0 else "-",
               total_words, _delta(total_words, total_budget)))
    if loose > 0:
        out(ROW % ("(before first scene header)", "-", loose, "-"))
    out("")


def main(argv=None, out=print, err=None):
    argv = sys.argv[1:] if argv is None else argv
    err = err or (lambda message: print(message, file=sys.stderr))

    if argv and argv[0] in ("-h", "--help"):
        out(__doc__.strip())
        return 0
    if not argv:
        err(__doc__.strip())
        return 2

    for name in argv:
        if not Path(name).is_file():
            err("scene-budget: no such file: %s" % name)
            return 1

    # Satellites carry `##` headings of their own, and sweeping them produces
    # a table of section sizes that means nothing. When more than one path is
    # given the caller is globbing, so drop them silently; when exactly one is
    # given the caller meant it, so honour it.
    files = argv if len(argv) == 1 else [f for f in argv if not is_satellite(f)]
    if not files:
        err("scene-budget: no chapter files among the paths given")
        return 1

    for name in files:
        report(name, out)
    return 0
