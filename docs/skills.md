# The skills

Part of the p10t documentation - back to the [README](../README.md).

Twenty-one skills: `init-project` for bootstrap, `commit` for the history, and nineteen across seven working layers. Each is a `SKILL.md` the agent reads and follows - no runtime, no dependencies. Four more are **paused** in `paused/` - see the end of this section.

**`commit`** - Writes a commit using the [commit convention](commits.md): infers the type and scope from what changed, proposes one line, and commits only after you approve it. Warns before moving the boundary `review-revision` depends on. It is the only skill that touches git, it runs only when you ask, and no other skill may invoke it.

## Analysis layer

**`critique-chapter`** - Reads a chapter as an editor would and answers *does it work?* across the 11 craft categories. A reader's log first, written before any diagnosis; then a scene map with real word counts, the scene where the chapter turns, and every finding with its quote, reader effect, severity and level. Strengths get the same rigor - what revision must not break. Scopes: one scene (judged inside its chapter), a chapter, a `_draft.md`, a range, an Act, or the book - multi-chapter runs critique each chapter, reuse critiques the chapter has not outgrown, and add a synthesis of what only shows across chapters: pacing between chapters, repeated openings and exits, and habits (the same problem in three or more chapters). Never rewrites; routes each finding to the skill that fixes it.

**`analyze-chapter`** - Reads one chapter and produces `{chapter}_analysis.md`: all 14 categories, occurrence by occurrence, with literal quotes and suggested treatment. Cross-references the preserve list (never suggests cutting thesis phrases) and the recurrence map (flags duplications as high priority). Closes with a verdict: top priorities, untouchables, time estimate.

**`scan-recurrences`** - Sweeps the whole book for what repeats across chapters. Distinguishes **intentional recurrence** (a motif stitching the work) from **accidental duplication** (the same aphorism recycled). The test: *if the reader notices, will they think "how lovely, it came back" or "I've read this already"?*

**`review-revision`** - Closes the loop. After you revise a chapter, evaluates the result across six axes: introduced errors, rewrite quality, inverted problems (over-correcting into the opposite flaw), residual density, continuity gaps, and - when the chapter had a critique - which craft findings were resolved and how the verdict moved. Answers, explicitly, any questions you left in your annotations.

## Knowledge layer

**`build-worldbuilding`** - The world as a **consistency contract, not an encyclopaedia**. Every rule needs what it makes possible, what it costs, and who knows it. Includes the deliberately-unexplained list - mysteries no generation pass may accidentally solve. Modes: extract (from manuscript) or create (dialogue).

**`create-character`** - Character sheets that keep characters *writable*: voice first (verbatim sample lines), consistency rules second, the want/need/fear/lie engine third. Detects voice drift across a long manuscript. Modes: extract or create.

## Planning and revision layer

**`outline-chapter`** - The chapter as **obligations, not summary**: debt to pay, seeds to plant, and protections - what must NOT happen. The validated outline is the contract you write the chapter against.

**`revise-passage`** - Surgical rewriting of existing text. Diagnoses before cutting, preserves every word of yours that can stay, presents as annotated comparison. If the passage is fine, says so.

**`restructure-chapter`** - For chapters whose problem is scene design, not sentences. Rebuilds the chapter's obligations backwards from what is on the page, then proposes what to move, merge, compress, cut, or add - naming, for every cut, which surviving scene carries its load. Delivers a plan against the current structure, never a rewrite, and reports the blast radius: restructuring is the one operation that routinely breaks *other* chapters.

## Literary analysis layer

**`review-book`** - The whole-book report: literary, commercial, and AI-use analysis, every claim with evidence. Run at the end of each Act, not just at the end.

**`check-consistency`** - Chapters against world rules, timeline math, character invariants, and knowledge states (who knows what, when). Flags only real contradictions, with citations from both sides. Never resolves silently.

**`check-arc`** - Maps character trajectories, thematic development, and the tension curve **from beats on the page**, then compares against intent. Finds flat stretches, rushed turns, abandoned threads, unearned endings.

## Learning layer

**`update-preserve-list`** - Harvests your protection decisions from annotations into the preserve list, and retires entries whose phrases were cut. Proposes in batch; never promotes silently.

**`consolidate-style`** - Reads the accumulated decision history, finds patterns (three occurrences make a pattern; one makes an anecdote), and proposes evidence-backed persona updates. The mechanism by which the system genuinely learns your voice - and, with `define-persona` paused, the only one that writes `persona.md`. The file starts empty on purpose and fills from your own rulings.

## Localization layer

Optional, and **additive**: it modifies no other skill and no existing `.project/` file. Delete `translations/` and p10t is exactly as it was. Layout, formats and rules: [`.project/templates/localization.md`](../.project/templates/localization.md).

**`define-localization`** - The crossing contract for one target language, written once, before a single line is translated. Every rule in your style guide and every signature in your persona gets **one of three verdicts**: crosses intact, crosses with another tool (named), or does not cross (replacement declared). There is no fourth. The reason this exists: a *faithful* translation can break the book's own rules while being correct - a cap on how often characters are named, held in place by Portuguese's null subject, has no mechanism left in English, where every clause needs a subject. Also carries the typographic profile, the target language's own AI-tic watchlist, and this edition's AI declaration, which is **not** the source's.

**`translate-chapter`** - Transcreation under the contract: **where the source sentence and a book rule collide, the rule wins and the sentence is rebuilt**. Hard-stops on any term whose target form is still open - designations and thesis words appear in every chapter, so a hurried choice costs the whole edition. Produces two files: the prose, and a report **in your language** arguing every non-obvious choice. If you cannot judge literary prose in the target language, the report is the deliverable and the prose is the attachment.

**`review-translation`** - Blind back-translation first, before the source is loaded, so meaning drift shows up instead of being reproduced. Then contract compliance, a tic sweep against the target watchlist, locked-pair consistency, and staleness against the source commit. It hunts *additions* hardest - the characteristic failure of a generated translation is not error but helpfulness: filling an ellipsis, resolving an ambiguity the book kept open. It never clears the native-reader gate; only a human does that.

**The setting never moves.** A French edition of a book set in the United States keeps the county, the feds, the sycamore - it says *comté*, *platane d'Occident*. Translation changes the language, never the map.

## Short-text layer

Self-contained: each skill carries its references in its own directory and needs nothing from `.project/`. See [Short texts](instruments.md#short-texts).

**`critique-text`** - Judges an article, post, newsletter, tutorial, copy or email against its own contract, across thirteen categories. Reader's log first, contract confirmed before judging, every finding with its quote, reader effect, severity and level, verdict by rule. Works on a file, pasted text or a collection.

**`analyze-text`** - Reports the marks of generation in a short text, with literal quotes, counts, the position of each mark and priorities. Densities only from 1,000 words, across a collection when no single piece is long enough. Never states who wrote the text.

## Paused

`define-persona`, `define-references`, `draft-scene` and `expand-beat` - the voice-reproduction layer, which read your writing in order to generate more of it - are kept in `paused/`, outside discovery. They were not in use and not at the level the rest of the system holds itself to. `persona.md` stays, because the analysis depends on its signatures; it now fills from evidence. Why, and how to resume one: [`paused/README.md`](../paused/README.md).
