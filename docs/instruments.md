# The instruments

Part of the p10t documentation - back to the [README](../README.md).

## The 14 categories

The technical core. Each has a definition, detection signals, and default treatment in `templates/framework.md`.

| # | Category | Why it is a tic |
| --- | --- | --- |
| 1 | **Binary antithesis** (`Not X. Y.`) | Cheap parallelism that simulates depth |
| 2 | **Triads and parallel lists** | Anglophone pattern over-represented in training |
| 3 | **Philosophical hedging** (`maybe X, maybe Y`) | Model thinking aloud as performance |
| 4 | **Ironic meta-commentary** | Generating text without committing to the scene |
| 5 | **Paragraph-closing aphorism** | A pleasing move, repeated too often |
| 6 | **Serial comparisons** (`Like X. Like Y.`) | Effective once, formulaic in sequence |
| 7 | **Anglicized vocabulary** | Calques of modern English (*performance*, *interface*) |
| 8 | **Lexical repetition** | Consistency is safer than variation |
| 9 | **Symmetrical ping-pong dialogue** | Replies mirrored in identical meter |
| 10 | **Negation lists** (`No X, no Y, no Z`) | Among the most identifiable markers |
| 11 | **Em-dash overuse** | Anglophone punctuation habits |
| 12 | **Rhythmic summaries** (`I did X. I did Y.`) | Becomes a mantra when repeated |
| 13 | **Single-line chapter endings** | Tired when *every* chapter closes this way |
| 14 | **Named emotion** | Naming instead of showing solves the task too quickly |

Plus an open category (**15 - other tics**) capturing whatever is specific to each work: caps lock for emphasis, misplaced erudite references, invented proverbs, phrases recycled across chapters.

**None of this is an error.** These are legitimate figures. The problem is always density - and density only becomes visible when you count.

**The unit is occurrences per 1,000 words.** One figure, used everywhere: the per-chapter analysis, the before/after of each revision, the budget a generation pass drafts against, the trajectory in the whole-book report. Each category carries a default ceiling; your project overrides them in `style-guide.md`, and anything you have declared a personal signature has no ceiling at all. Counting rules are in `templates/framework.md` - they matter, because a density figure counted two different ways compares nothing.

---

## The 11 craft categories

The second instrument. Where the 14 categories count what generation leaves in prose, these judge whether the narrative works - whoever wrote it. Definitions, signals, protections and treatments in `.project/templates/craft.md`.

| Group | # | Category | The reader... |
| --- | --- | --- | --- |
| **Structure** | 1 | **Scene function** | ...cannot say what would be missing if the scene were cut |
| | 2 | **Pacing** | ...gets pages of transit and one sentence of the turn |
| | 3 | **Tension and the dramatic question** | ...carries no question into the next page |
| **Sense** | 4 | **Clarity and orientation** | ...loses who is speaking, where, when |
| | 5 | **Logic, motivation and agency** | ...asks "why don't they just...?" |
| **Execution** | 6 | **Exposition** | ...is told what the scene already showed |
| | 7 | **Point of view and distance** | ...is handed knowledge the POV could not have |
| | 8 | **Dialogue** | ...could swap the speakers and not notice |
| | 9 | **Concreteness** | ...meets *a tree* where the world has a species |
| | 10 | **Wear** | ...recognizes the phrase or the move before it completes |
| | 11 | **Sentence** | ...reads it twice for the wrong reason |

**Every finding carries a reader effect** from a closed list - *lost*, *disbelieves*, *impatient*, *indifferent*, *has seen it*, *distanced*, *ahead*, *told twice*. A finding with none is a preference and is dropped. It also carries a **severity** (*break*, *friction*, *note*) and a **level** - sentence, scene, chapter or book - which says where the fix lives and which skill takes it.

**The verdict is decided by rule.** *Works*: no break. *Works with reservations*: breaks, but none in the scene where the chapter turns. *Does not work yet*: a break in that scene, or no turn at all. Frictions never decide it alone.

**Your decisions win.** What `worldbuilding.md` keeps deliberately unexplained is never a clarity finding; a pace or a narrator your persona declares is never flagged for being that choice; what the genre requires is never wear.

---

## Short texts

A **piece** is a text that stands on its own: an article, a post, a newsletter issue, a tutorial, copy, a professional email. It has no book around it, so it has no persona built over months and no world to stay consistent with. What it has is a **contract** - what it sets out to do, for whom, and where - written as frontmatter or inferred and confirmed with you before anything is judged:

```yaml
---
type: social          # article | report | tutorial | social | newsletter | copy | email | other
purpose: "a founder who never considered pricing by seat starts to doubt it"
audience: "early-stage SaaS founders"
channel: LinkedIn
keep: ["the line about the second invoice"]
---
```

Each type is a **profile** that says what the form requires - numbered steps in a tutorial, line breaks in a post, the inverted pyramid in a report - and those conventions are never findings in either instrument.

**`critique-text`** judges whether the piece does what it sets out to do, across thirteen categories in four groups:

| Group | Categories | The reader... |
| --- | --- | --- |
| **Promise** | purpose · promise kept · audience | ...cannot say what the text is for; the headline promised something else |
| **Structure** | opening · progression · ending | ...stops at the second line; reaches the end and does not know what to do |
| **Substance** | claims and support · specificity · contribution | ...does not believe it; has read it a hundred times |
| **Execution** | clarity · concision · voice and register · format | ...rereads; is talked at; scrolls past the wall of bullets |

Same discipline as the craft critique: a reader effect from a closed list for every finding, no grades and no readability score, and a verdict decided by rule - *does what it sets out to do*, *with reservations*, *not yet* - where the categories that decide depend on the profile. It lists the claims a reader would need to verify and never rules on whether they are true.

**`analyze-text`** reports the marks of generation in short texts: the shared categories of the fiction framework (reframes, negation lists, generated register, dashes...) plus nine of its own - the opening formula, the closing formula, the template structure, the announced reveal, staircase paragraphs, formatting saturation, inflated stakes, empty authority, reflexive balance. Below 1,000 words it reports occurrences, not a density, because a rate built on two occurrences is noise; instead each category says how many occurrences a reader notices, and a marker in the first or last line counts at one. A folder of pieces is a **collection**, and the honest way to measure a writer of short texts is across it - the same opening in twenty posts is what a regular reader learns to skip.

**It never says who wrote the text.** No percentage, no probability, no "likely AI": every one of these constructions occurs in human writing, a short text is too small a sample, and a report that names a probability reads as evidence against someone. It describes the text, and the writer decides.
