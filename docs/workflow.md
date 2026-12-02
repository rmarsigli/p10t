# Working on a book

Part of the p10t documentation - back to the [README](../README.md).

## Starting a new book

1. **Use this template** on GitHub and keep the repository private - or copy this repository into the book folder.
2. **Run `init-project`** - a seven-question interview configures `project.yaml` (title, author, output language, structure, layout), resets the project-specific files, and routes you to the right starting sequence. It never resets an active project and never wipes leftover content silently.
3. **Place your manuscript** in `manuscript/`, markdown, one file per chapter (or point `init-project` at an existing folder).
4. **Run `critique-chapter`, then `analyze-chapter`,** on the chapter you consider most *yours*, and start the cycle.
5. **Rule on every item.** The constructions you defend become the first entries in `persona.md`; after three or four revised chapters, `consolidate-style` turns the patterns into rules.

> **Tip:** the chapter most *yours* establishes the baseline for what is voice and what is noise. `persona.md` starts empty on purpose - it is built from your decisions, not from a questionnaire.

**Evaluating short texts instead of a book?** Skip all of the above - see [Quick start](../README.md#quick-start).

**`init-project` offers to remove what belongs to p10t rather than to your book** - `examples/`, `CHANGELOG.md`, and `tests/` together with `.github/workflows/`, which would otherwise run p10t's own test suite on every push of your manuscript. It offers; you decide.

---

## The workflow

```text
   ┌──────────────────────────────────────────────┐
   │                                              │
   ▼                                              │
[1] critique-chapter                              │
   │  {chapter}_critique.md - does it work?       │
   │  (scene-level problems: restructure first)   │
   ▼                                              │
[2] analyze-chapter                               │
   │  {chapter}_analysis.md - what marks remain?  │
   ▼                                              │
[3] you read and annotate R: on each item         │
   │  accepted / changed / kept / removed         │
   ▼                                              │
[4] git commit the chapter, then rewrite it       │
   │  the commit is what review-revision diffs    │
   ▼                                              │
[5] review-revision                               │
   │  evaluates, flags errors, answers questions  │
   │  writes the entry in revision-log.md         │
   ▼                                              │
[6] learnings feed back into                      │
   │  persona.md  +  preserve-list.md             │
   └──────────────────────────────────────────────┘

   End of each Act: scan-recurrences, check-consistency,
                    check-arc, critique-chapter over the Act,
                    review-book
```

**Craft before markers.** When the critique says the problem is a scene and not its sentences, restructure before you analyze - counting the tics of prose you are about to cut is wasted work. Either step can be skipped; `review-revision` works with whichever file exists.

**Commit before you rewrite.** One `git commit` between step 3 and step 4 gives `review-revision` an exact diff of what changed instead of a reconstruction from quotes. It is the cheapest habit in the system.

**The revision log is not optional.** Step 5 always writes an entry to `reports/revision-log.md` - `consolidate-style` and `update-preserve-list` both read it as their source. A skipped entry is a set of decisions that never reaches your persona, and the loop stops compounding without telling you.

**The `R:` annotation is the heart of the system.** It is where human curation happens and where the system learns. A real example (author writing in Portuguese):

```markdown
6. **"Depois de (muitos) anos nesse trabalho"** - The parenthetical
   "(muitos)" is a strong LLM tic. Remove the parenthesis.
   **R:** removi o (muitos)

7. **"Boa pergunta. Quase boa demais."** - Strong tic. Rewrite.
   **R:** troquei para "Excelente pergunta"

8. **"aliás, onde estão as crianças?"** - Self-interruption. Tic.
   **R:** por hora mantive, gostei. É um tique forte?
```

Item 8 produces two things: a direct answer in the next review, and - if confirmed as a signature - a permanent entry in `persona.md` that stops future analyses from flagging it.

---

## The two files that make it work

### `reports/preserve-list.md`

Phrases that must **never** be flagged as tics, even when they structurally resemble one. These carry the book: character mottos, deliberate recurring images, pivotal lines.

Without this file, the system would suggest cutting the mantra that holds a character together, simply because it repeats. With it, the analysis arrives marked **(PRESERVE - thesis)**.

### `reports/recurrences.md`

The cross-chapter duplication map. It is the most damaging finding an analysis can produce, because it has no stylistic defence: a human author may have tics, but rarely repeats the same striking sentence three times without noticing.

Chapter-by-chapter analysis is blind to this. Only a global sweep sees it.

---

## Keeping a book up to date

A book starts as a copy of p10t, and from then on a fixed skill or a corrected template never reaches it on its own. `scripts/upgrade` closes that gap:

```sh
scripts/upgrade                # dry run: what upgrading to the latest release would change
scripts/upgrade --apply        # do it - then review with git diff and commit
```

It replaces only the machinery - `.claude/skills/`, `.project/templates/`, `scripts/`, `paused/`, `docs/` - and never your manuscript, `config/`, `knowledge/`, `reports/`, `CLAUDE.md` or `README.md`. Inside the machinery directories it never touches a file p10t did not ship, skips a file you edited, and removes only what p10t itself removed. It refuses to run on a working tree with uncommitted changes, so the upgrade is always one diff you can read and undo, and it commits nothing. The release a book's machinery came from is the `p10t:` line in `project.yaml`; a book created before v0.4.0 has none, so its first upgrade removes nothing and lists what it would have.
