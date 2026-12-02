# p10t

**A local system for evaluating writing with an AI agent - long-form fiction and short texts alike: voice, craft and consistency, with human curation at its core.**

`p10t` is short for **palimpsest** - the scraped and rewritten manuscript, where the older text still shows through beneath the new. That is exactly what this system does: you write over the machine layer until only your voice remains.

---

## Quick start

**You need** [Claude Code](https://code.claude.com) (or another agent that can read files and run commands), git, and Python 3.9 or newer for the scripts. pandoc and typst only if you export a manuscript.

### Evaluate a short text - no setup

Install the two short-text skills once, for every project on your machine:

```bash
git clone https://github.com/rmarsigli/p10t.git
mkdir -p ~/.claude/skills
cp -r p10t/.claude/skills/critique-text p10t/.claude/skills/analyze-text ~/.claude/skills/
```

Then, in Claude Code, in any folder: *"critique this post: launch.md"* or *"check launch.md for AI marks"*. No contract in the file? The skill infers one and asks you to confirm it first. What you get back: [`examples/short-text/`](examples/short-text/).

### Start a book

1. **Use this template** on GitHub - and keep the new repository **private**, since it will hold your manuscript.
2. Open it in Claude Code and say *"set up this book"*. Seven questions.
3. Put your chapters in `manuscript/`, then: *"critique chapter 01.01"*, *"analyze chapter 01.01"* - and rule on every item with `R:`.
4. When p10t releases a new version, `scripts/upgrade` shows what would change in your book's machinery; `scripts/upgrade --apply` does it, and never touches your manuscript or config.

The full cycle, and what each step feeds: [`docs/workflow.md`](docs/workflow.md).

---

## What it does

p10t is twenty-one skills an AI agent follows, plus a folder of files describing **your** book: how you write, who your characters are, what your world does not explain. It rewrites nothing. It hands your text back **measured and judged**, you rule on every item, and your rulings become permanent.

- **It counts the marks generation leaves in prose** - fourteen categories, each occurrence quoted, in `occurrences per 1,000 words`. Not "this feels overwritten" but 4.5 against a ceiling of 2.0, and the same figure next week.
- **It judges whether the text works** - eleven craft categories for a chapter, thirteen for a short text. No grades: every finding names what happens to the reader, and the verdict is decided by rule, so you contest it by contesting a finding.
- **It holds what a human reader cannot** - the sentence you reused in chapters 3, 11 and 24, who knows what *when* across the whole manuscript, and every phrase you ever protected.
- **It learns your voice from your decisions.** A construction you defend stops being a tic and becomes a signature nothing flags again.

It runs entirely on your machine: plain markdown in a git repository, no service, no account, nothing uploaded. Instructions are in English; **your manuscript and every report stay in your language**.

## What it is not

- **Not a way to make generated text pass as human.** It keeps the record instead: every suggestion needs an explicit ruling, every ruling is committed.
- **Not an authorship detector.** No "% human", no probability of AI use - that cannot be measured from prose.
- **Not an editor with authority.** The AI proposes, the author decides.
- **Not a text generator.** The generation layer is paused; today p10t reads and measures.
- **Not finished.** The revision cycle has run on a real manuscript; the craft critique and the short-text instruments are still being calibrated.

The argument behind each: [`docs/why.md`](docs/why.md).

## Documentation

| | |
|---|---|
| [`docs/why.md`](docs/why.md) | The problem, the principle, the limits, and where p10t stands on declared AI use |
| [`docs/instruments.md`](docs/instruments.md) | The 14 marker categories, the 11 craft categories, short texts and the piece contract |
| [`docs/skills.md`](docs/skills.md) | Every skill, by layer |
| [`docs/workflow.md`](docs/workflow.md) | Starting a book, the revision cycle, the `R:` annotation, upgrading |
| [`docs/structure.md`](docs/structure.md) | The directory tree and the two manuscript layouts |
| [`docs/commits.md`](docs/commits.md) | The commit convention for book repositories |
| [`docs/export.md`](docs/export.md) | Manuscript to `.docx`, `.epub` and `.pdf` |
| [`docs/checks.md`](docs/checks.md) | `scripts/validate`, CI and releases |
| [`docs/roadmap.md`](docs/roadmap.md) | What is not built yet, and what is paused |

Changes by release: [`CHANGELOG.md`](CHANGELOG.md). Worked samples: [`examples/`](examples/).
