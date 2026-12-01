# CLAUDE.md — {BOOK TITLE}

> Replace `{BOOK TITLE}` and adjust the marked sections. This file teaches the AI agent how to use this project.

This project uses [p10t](https://github.com/rmarsigli/p10t): skills in `.claude/skills/`, book knowledge in `.project/`.

---

## Language

**System language:** English (skills, templates).
**Output language:** defined in `.project/config/project.yaml` under `language`.

All generated content — analyses, reports, drafts, feedback — must be written in the **output language**, not in English. The English is only for the machinery.

---

## Layout

Two roots, one job each:

- **`.claude/skills/`** — what the system **does**. Twenty-one skills, auto-discovered by Claude Code. Generic: identical across all books. Two of them — `critique-text` and `analyze-text` — are self-contained and work on any short text with no `.project/` at all (see **Pieces** below).
- **`.project/`** — what the system **knows**. Config (persona, references, style guide), knowledge (world, characters, timeline), reports (analyses, critiques, preserve list, recurrence map), templates. Book-specific.

Skills read from and write to `.project/`; the manuscript lives in `manuscript/`.

Full directory tree: see the **Structure** section of the p10t [README](https://github.com/rmarsigli/p10t#structure) — it is the canonical version, kept in one place so it cannot drift.

## Skills

| Skill | Triggered by |
|---|---|
| **init-project** | "set up this book", "start a new book here" |
| **critique-chapter** | "critique chapter X", "does chapter X work", "what's slow in X", "critique Act 2" |
| **analyze-chapter** | "analyze chapter X", "check chapter X for AI tics" |
| **scan-recurrences** | "find duplications", "what repeats across chapters" |
| **review-revision** | "check my notes and chapter X", "review my revision" |
| **build-worldbuilding** | "build the worldbuilding", "extract the world rules" |
| **create-character** | "create/extract/develop {character}" |
| **outline-chapter** | "outline chapter X" |
| **revise-passage** | "revise this passage", "rework this dialogue" |
| **restructure-chapter** | "restructure chapter X", "this chapter's problem isn't the sentences" |
| **review-book** | "review the book", "run the full report" |
| **check-consistency** | "check consistency", "does chapter X contradict anything" |
| **check-arc** | "check the arcs", "is {character}'s arc landing" |
| **update-preserve-list** | "update the preserve list" |
| **consolidate-style** | "consolidate the style", "what have you learned about my voice" |
| **define-localization** | "set up the English translation", "add {language} as a target" |
| **translate-chapter** | "translate chapter X to {language}" |
| **review-translation** | "review the {language} translation of chapter X" |
| **critique-text** | "critique this post/article/newsletter", "does this text work" |
| **analyze-text** | "check this post for AI marks", "does this sound like AI" |
| **commit** | "commit", "commit this chapter" — **only when the author asks; no skill may invoke it** |

Users may invoke skills in the output language — match by intent, not exact wording. In environments without skill auto-discovery, read the matching `.claude/skills/<name>/SKILL.md` and follow it literally.

**Paused:** `define-persona`, `define-references`, `draft-scene` and `expand-beat` live in `paused/`, outside discovery. Never run them, and never suggest them, unless the author resumes one — see `paused/README.md`. `persona.md` stays and fills from the author's `R:` rulings via `review-revision` and `consolidate-style`.

## Standard workflow

The chapter revision cycle:

1. `critique-chapter` produces `{chapter}_critique.md` — does the narrative work?
2. `analyze-chapter` produces `{chapter}_analysis.md` — what marks did generation leave?
3. The author reads, decides item by item, annotates `**R:**` under each point, in both files
4. The author **commits the chapter**, then rewrites it — the commit is what `review-revision` diffs against
5. `review-revision` evaluates the result, answers the author's questions, and writes its entry in `reports/revision-log.md`
6. Learnings feed `persona.md` and `preserve-list.md`

Craft before markers: when the critique routes a chapter to `restructure-chapter`, restructure first and analyze afterwards — counting the markers of prose about to be moved or cut is wasted work. Either step may be skipped; `review-revision` works with whichever file exists.

At the end of each Act: `scan-recurrences`, `check-consistency`, `check-arc`, `critique-chapter` over the Act (for the cross-chapter synthesis), and optionally `review-book`.

## Pieces

Short texts — articles, posts, newsletters, tutorials, copy, emails — are **pieces**, not chapters. They are handled by `critique-text` and `analyze-text`, and neither reads or needs `.project/`:

- `critique-text` judges whether the piece does what it sets out to do, across 13 categories in `.claude/skills/critique-text/writing.md`
- `analyze-text` describes the marks of generation in it, from `.claude/skills/analyze-text/markers.md` — and **never states who wrote it or a probability of AI use**

Both judge against the piece's **contract** — type, purpose, audience, channel, and a `keep` list — written as frontmatter or inferred and confirmed with the author: `piece.md`, one identical copy in each skill directory (`scripts/validate` fails when they drift). Reports land beside the piece as `{piece}_critique.md` and `{piece}_analysis.md`; a folder of pieces is a collection and gets `_collection_*.md` as well. Word counts: `scripts/wordcount --piece`.

## Commits

Book repositories use p10t's own commit convention — `type(scope)!: subject`, one line, in English, with ten types across four families. It is documented in the **Commits** section of the p10t [README](https://github.com/rmarsigli/p10t#commits), which is the canonical version.

Three rules bind every skill:

- **No skill commits.** A skill may end by *suggesting* a commit line. Only `commit` writes to git, and only when the author asks for it — a commit is an assertion of authorship, and the log is the evidence base for the AI-use section of `review-book`.
- **Never stage what the message does not describe.** Step 4 above is the boundary `review-revision` compares against. Staging broadly mid-rewrite folds half the revision into that baseline, and the resulting report is wrong without failing.
- **Commit messages are in English**, even when the output language is not. It is the one exception to the language rule.

## Density

Measured in **occurrences per 1,000 words**, one decimal. Same unit everywhere: per-chapter analyses, revision before/after, whole-book aggregates, and pieces or collections of 1,000 words or more.

**Word counts come from `scripts/wordcount`, never from counting by eye** — the same count the exporter and `scene-budget` use (`scripts/p10t_text/words.py`). A density divided by a different count compares nothing.

Counting rules and default ceilings: `.project/templates/framework.md`. Project overrides: `.project/config/style-guide.md`. Whole-chapter total: `.project/config/project.yaml → ai.density_ceiling_total`. Categories 8, 9, and 13 carry their own units — never force them into per-1k.

## Craft

Narrative quality is **judged, never scored**. Eleven categories, a closed list of reader effects, three severities, and a verdict decided by rule: `.project/templates/craft.md`. No grades anywhere — not per category, not per chapter. The only numbers in a critique are counts (words per scene, shares).

## Manuscript structure

> **Adjust this section** to match your actual organization.

- Manuscript in `manuscript/`, plain markdown, one file per chapter
- Naming: `{act}.{chapter}.md` (e.g. `02.03.md`), numbers zero-padded so ordering stays lexicographic
- **Layout** — `.project/config/project.yaml → paths.layout`, either `flat` (`manuscript/02.03.md`) or `chapter` (`manuscript/02.03/02.03.md`). Declared, never detected. How skills resolve, order, and scope chapter files: `.project/templates/layout.md`
- Analyses land where `.project/config/project.yaml → paths.analyses` says — that field is the single source of truth, not this file. It is **independent of `paths.layout`**; all four combinations are legal

## Translations

> Optional. A book with no target-language edition has no `translations/` directory and nothing here applies.

A target-language edition lives in `translations/{bcp47}/` — contract, locked lexicon, referents, per-chapter state, and its own `manuscript/` mirroring `paths.layout`. Layout, file formats, the three crossing verdicts and the rules binding the localization skills: `.project/templates/localization.md`.

Four things bind regardless of target:

- **The setting never moves.** Translation changes the language, never the map. A French edition of a book set in the US says *comté*; it does not relocate to France.
- **The book's rules outrank the source sentence.** Transcreation, not translation — because a faithful rendering can break a rule the book imposes on itself.
- **A target edition does not inherit the source's AI declaration.** Its prose is machine-produced; saying otherwise falsifies the evidence base `review-book` uses.
- **The localization skills never modify the source**, never convert a measurement, and never commit.

## Operating notes

- The author writes in plain markdown, versioned in git.
- **Active human curation:** the AI proposes, the author decides. Accept/reject annotations are marked with `**R:**` inside analysis files.
- Phrases listed in `.project/reports/preserve-list.md` are **never** suggested for cutting, never counted toward density, and never flagged as worn.
- Constructions listed under "Personal signatures" in `.project/config/persona.md` are **never** flagged as tics, and never counted toward density. Choices declared in its §6 (narrative craft) are never flagged by the critique for being those choices.
- Information listed in `.project/knowledge/worldbuilding.md → Deliberately unexplained` is **never** a clarity, exposition, or motivation finding.
- Generated drafts go to `_draft` files — **never** directly into manuscript files. The same holds for restructuring plans (`_restructure`) and outlines (`_outline`).
- `review-revision` always writes its entry to `.project/reports/revision-log.md`. The learning layer reads nothing else.
- Quality target and density ceiling overrides: `.project/config/style-guide.md`.
- **The machinery is replaced on upgrade.** `scripts/upgrade` rewrites `.claude/skills/`, `.project/templates/`, `scripts/`, `paused/` and `docs/` from a p10t release, skipping files the author edited. Book-specific rules belong in `.project/config/style-guide.md` or `persona.md`, never in a skill or template file — an edit there is skipped by every upgrade from then on.
