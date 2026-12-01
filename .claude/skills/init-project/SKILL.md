---
name: init-project
description: Bootstraps a new book from the p10t template — seven-question interview, populates project.yaml, resets project-specific files, and routes to the right first steps (extraction path for existing manuscripts, creation path for blank pages). Never re-initializes an active project. Use when the user asks to init the project, set up this book, or start a new book.
---

# Skill: init-project

**What it does.** Bootstraps a new book from the p10t template: interviews the author for the essentials, populates `project.yaml`, resets project-specific files to blank templates, and verifies the generic machinery is intact. The first skill run in any new project.

**Triggers**
- "init the project"
- "/init-project"
- "set up this book"
- "start a new book here"
- Equivalent phrasing in any language

**Input.** None — everything is gathered by interview.

**Output.** A configured `.project/`, a filled `project.yaml`, an adjusted root `CLAUDE.md`, and a suggested first-steps plan.

---

## Core principle

> **Ask only what cannot be defaulted. Configure everything the answers imply.**

A bootstrap that asks twenty questions never gets finished. The interview is seven questions or fewer; everything else is derived or left at sensible defaults, explicitly listed at the end so the author knows what to adjust later.

---

## Execution protocol

### Step 1 — Detect the starting state

**First, check that a book is what is being set up.** Someone evaluating articles, posts, newsletters or other short pieces needs no initialization at all: route them to `critique-text` and `analyze-text`, which run on any file or pasted text, and stop.

Check what exists:

- **Fresh clone** (config files still contain `{placeholders}`) → full bootstrap
- **Existing manuscript present** (files in `manuscript/` or elsewhere) → bootstrap + offer the extraction path (Step 5)
- **Already initialized** (`project.yaml` has a real title) → stop; offer to update settings instead of re-initializing. **Never reset an active project.**

### Step 2 — The interview

Seven questions, one message:

1. **Title and author** — the working title is fine; the author name exactly as it should appear on the title page (a pen name is fine). `scripts/export` refuses to run without one, so it is asked now rather than discovered at submission time
2. **Output language** — the language of the manuscript and of all generated output. **If it is not `pt-BR` or `en`, say so plainly**: the framework's detection signals are calibrated for those two, and other languages inherit the definitions, ceilings, and treatments but need their signals adapted. Note it in `style-guide.md → Density ceilings → Language adaptation` so analyses stay comparable
3. **Genre and audience** (one line)
4. **Structure** — chapters grouped in acts/parts? Interludes? Rough planned count?
5. **Manuscript location and layout** — use `manuscript/` or an existing folder; and `flat` (every chapter file in one directory) or `chapter` (one directory per chapter, named the chapter id)? **Default `flat`, and say why**: it is right below ~15 chapters, and migrating later is a mechanical move because the chapter filename never changes. Recommend `chapter` when the planned count from Q4 is large *and* the author expects outlines and analyses per chapter. See `.project/templates/layout.md`
6. **Analyses next to chapters, or centralized** in `.project/reports/technical/`?
7. **AI-use stance** — the declaration line for `project.yaml` (offer the default: *"human curation item by item"*)

### Step 3 — Apply

- Fill `project.yaml` completely — `title` and `author` from Q1, and derived fields (naming pattern from the structure answer, `paths.manuscript`/`paths.layout`/`paths.analyses` from Q5–6). **Zero-pad the numbers in `paths.naming`**: ordering is lexicographic, so unpadded ids sort `10` before `2`
- If an existing manuscript was found in Step 1, check it against the declared layout and report any mismatch — **never move the author's files during init**
- Update the root `CLAUDE.md`: title, structure section, paths
- Fill the title lines of `config/persona.md` (`# Persona — {author}`) and `config/style-guide.md` (`# Style Guide — {title}`). **Leave the rest of the style guide's blanks alone**: it is filled gradually, as decisions are made, and `scripts/validate` only checks those two title lines and `project.yaml`
- Verify project-specific files are blank templates; if this is a copy from a previous book, **list any file still carrying old content** (previous persona, old preserve list) and confirm before clearing each — never silently wipe
- Confirm generic machinery intact: `.claude/skills/`, `.project/templates/`
- Offer to remove the template's own artifacts, which belong to p10t rather than to this book. Offer, do not delete — list them, say what each is, and remove only what the author confirms:
  - `examples/` — worked samples of the system's outputs; some authors keep them as a reference
  - `manuscript/README.md` — a guide for the author; the rules the skills follow live in `.project/templates/`, so deleting it changes nothing
  - `CHANGELOG.md` — p10t's own history, not the book's
  - `tests/` **and** `.github/workflows/`, together — p10t's test suite, and the CI and release workflows that run it. On a book repository they run p10t's tests on every push and would cut p10t releases on a tag; neither is about the book. Offer them as a pair: removing `tests/` alone leaves a CI job with nothing to run
  - Never offer `.claude/skills/`, `.project/templates/`, `scripts/`, `paused/` or `docs/` — they are machinery the book uses, and `scripts/upgrade` replaces them on the next p10t release

### Step 4 — Report the configuration

Show what was set, what was defaulted, and where to change each thing later. One screen.

### Step 5 — Route to the right first step

The fork that matters:

**Existing manuscript** → suggest the extraction sequence:
1. `build-worldbuilding` + `create-character` (extract mode)
2. `critique-chapter`, then `analyze-chapter`, on the chapter the author considers most *theirs* → the revision cycle begins, and the constructions they defend there become the first entries in `persona.md`

**Blank page** → suggest the creation sequence:
1. `build-worldbuilding` + `create-character` (create mode)
2. `outline-chapter` → the author writes the chapter
3. `critique-chapter`, then `analyze-chapter` → the revision cycle begins

Either way, close with: the system starts weak and compounds. `persona.md` starts empty on purpose — it fills from the author's own rulings, and the first chapter's cycle teaches the next one.

---

## What to avoid

**Re-initializing an active project.** The one destructive mistake. Detection first, always.

**Silent wiping.** Leftover content from a previous book is listed and confirmed file by file.

**Interview sprawl.** Seven questions. Anything else has a default and a note.

**Configuring beyond knowledge.** Word-count targets, phase tracking, density targets — leave at defaults; they calibrate during use.

---

## Relationship to other skills

| Skill | Relationship |
|---|---|
| All | This one makes the project they run inside |
| `critique-chapter` | The first skill of the revision cycle, on the chapter the author considers most theirs |
