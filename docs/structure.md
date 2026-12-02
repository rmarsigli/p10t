# Structure

Part of the p10t documentation - back to the [README](../README.md).

> This diagram is the canonical one. `CLAUDE.md` and `.project/CLAUDE.md` point here rather than repeating it.

```text
{your-book}/
├── CLAUDE.md                    Project guide (read first)
├── manuscript/                  Your chapters in markdown
│   ├── 01.01.md                 flat layout: every chapter file here
│   ├── 01.02.md
│   └── ...                      (chapter layout nests each in 01.01/, 01.02/ — see below)
├── translations/                Optional: one folder per target-language edition
│   └── en-US/                   Contract, locked lexicon, referents, state, prose + reports
├── examples/                    Worked samples of the system's outputs
├── docs/                        Reference: structure, skills, workflow, commits, export
├── scripts/
│   ├── upgrade                  Brings a book's machinery to a newer p10t release
│   ├── wordcount                The one word count every density divides by
│   ├── scene-budget             Per-scene word counts vs. the header budgets
│   ├── validate                 Structural checks over the markdown
│   └── export                   Manuscript to .docx, .epub and .pdf
├── .claude/
│   └── skills/                  ── WHAT THE SYSTEM DOES ──
│       ├── init-project/        critique-chapter/    analyze-chapter/
│       ├── scan-recurrences/    review-revision/     build-worldbuilding/
│       ├── create-character/    outline-chapter/     revise-passage/
│       ├── restructure-chapter/ review-book/         check-consistency/
│       ├── check-arc/           update-preserve-list/ consolidate-style/
│       ├── define-localization/ translate-chapter/   review-translation/
│       ├── commit/
│       ├── critique-text/       SKILL.md + writing.md + piece.md (self-contained)
│       └── analyze-text/        SKILL.md + markers.md + piece.md (self-contained)
├── paused/                      Skills kept for resumption, outside discovery
└── .project/
    ├── CLAUDE.md                Knowledge hub guide
    │
    ├── config/                  ── WHO YOU ARE ──
    │   ├── persona.md           Your voice: vocabulary, signatures, tone
    │   ├── references.md        Reference authors and works
    │   ├── style-guide.md       Hard rules for this project
    │   ├── export.yaml          Export profiles and typography
    │   └── project.yaml         Metadata (including output language)
    │
    ├── knowledge/               ── WHAT EXISTS IN THE BOOK ──
    │   ├── worldbuilding.md
    │   ├── timeline.md
    │   ├── glossary.md
    │   └── characters/          One sheet per character
    │
    ├── reports/                 ── WHAT HAS BEEN FOUND ──
    │   ├── technical/           Per-chapter analyses
    │   ├── literary/            Whole-book reports
    │   ├── preserve-list.md     Untouchable phrases
    │   ├── recurrences.md       Duplication map
    │   └── revision-log.md      Decision history
    │
    └── templates/               ── REUSABLE SKELETONS ──
        ├── framework.md         The 14 tic categories
        ├── craft.md             The 11 craft categories and the verdict rule
        ├── layout.md            How skills resolve and order chapter files
        ├── localization.md      How a target-language edition is laid out and decided
        ├── export/              Optional hand-written export templates
        ├── chapter-analysis.md
        ├── chapter-critique.md
        ├── chapter-outline.md
        ├── persona-template.md
        ├── book-review.md
        └── character.md
```

The split is deliberate: **`.claude/skills/` is what the system does** (machinery - identical across all books), **`.project/` is what the system knows** (this book's voice, world, and decisions). Behaviour in one place, state in the other.

**Portability.** Both directories copy to another book. Skills and `templates/` are generic; `config/`, `knowledge/`, and `reports/` are project-specific and get repopulated each time. `critique-text` and `analyze-text` go further: each carries its references in its own directory, so either can be copied alone into any folder of texts.

## Manuscript layout

Chapter files are arranged one of two ways, declared in `project.yaml → paths.layout`:

```text
flat                          chapter
manuscript/                   manuscript/
├── 01.01.md                  ├── 01.01/
├── 01.01_outline.md          │   ├── 01.01.md
├── 01.01_analysis.md         │   ├── 01.01_outline.md
├── 01.02.md                  │   └── 01.01_analysis.md
└── 01.02_analysis.md         └── 01.02/
                                  ├── 01.02.md
                                  └── 01.02_analysis.md
```

`flat` is right below ~15 chapters. `chapter` earns itself when each chapter carries an outline, an analysis, and a draft — a 32-chapter book is otherwise ~130 files in one directory.

Three properties make this cheap:

- **The chapter file repeats its id** (`01.01/01.01.md`, never `01.01/chapter.md`), so migration is a pure move, `git log --follow` survives, and the sort key is the same in both layouts.
- **The id carries the act**, so "review Act 2" is a string comparison in either layout. That is why there is no third, per-act layout — it would duplicate what the id already holds.
- **Layout and `paths.analyses` are independent axes.** All four combinations are legal.

It is **declared, never detected**: `manuscript/01/` is unresolvable without opening it, and a half-migrated tree reads as valid. A wrong guess does not fail — it silently returns a partial chapter list, and the sweep that follows reports "no duplication found" for chapters it never read.

Full rules — resolution, ordering, satellites, mixed-state handling, migration: **`.project/templates/layout.md`**.

**Tool independence.** Skills are plain markdown with YAML frontmatter. Claude Code discovers them natively; any other AI agent with filesystem access can read and execute them - the root `CLAUDE.md` says where they live.
