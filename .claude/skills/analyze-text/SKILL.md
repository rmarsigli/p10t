---
name: analyze-text
description: Analyzes any short text — article, post, newsletter, tutorial, copy, email — for the marks of generation readers have learned to recognize (opening and closing formulas, template structure, reframes, negation lists, generated register, formatting saturation, and more), producing an _analysis.md with literal quotes, counts, and priorities. Never states who wrote the text or a probability of AI use. Works on one file, pasted text, or a collection, with no project setup. Use when the user asks to check a post or article for AI marks, asks whether a text sounds generated, or asks what makes it read like AI.
---

# Skill: analyze-text

**What it does.** Reads a short text and reports the constructions that make it read as generated — where they are, how many, and which a reader is likely to notice — so the writer can decide what to change. Produces `{piece}_analysis.md` with literal quotes, counts, the treatment for each category, and priorities.

The counterpart of `critique-text`. That skill judges whether the text does what it sets out to do; this one describes the marks of uniformity in it. It is also the short-form counterpart of `analyze-chapter`, sharing its first principle and its counting rules.

**It does not say who wrote the text.** No percentage, no probability, no "likely AI". See `markers.md → What this instrument refuses to do` — the reasons are stated there and they are not negotiable by phrasing the request differently.

**Self-contained.** Everything it needs is in this directory: `markers.md` (the categories, signals, thresholds, counting rules) and `piece.md` (the contract and the profiles). It needs no `.project/` and no initialization.

**Triggers**
- "check this post for AI marks" / "does this sound like AI?"
- "/analyze-text {path}"
- "what makes this article read as generated?"
- "analyze my last posts in {folder}"
- Equivalent phrasing in any language

**Input.** One of:

| Scope | Resolves to |
|---|---|
| **A file** | The piece — the default |
| **Pasted text** | The piece, with no file |
| **A collection** | Every piece in a folder, or a list of files — each analyzed, plus the recurrences across them |

**Output**

| Scope | Writes |
|---|---|
| File | `{piece}_analysis.md` next to the piece (`post.md` → `post_analysis.md`) |
| Pasted text | The analysis in the conversation; offer once to save it to a file |
| Collection | One `{piece}_analysis.md` per piece **and** `_collection_analysis.md` in the folder |

> **Write the analysis in the piece's language**, unless the author asks for another.

---

## Core principle

> **Describe the marks; never attribute the text.**

Every construction in `markers.md` occurs in human writing. What the analysis can honestly do is show the writer where their text carries the moves readers associate with generation — at the opening, at the close, in its structure, in its vocabulary — and leave the decision to them. A report that turned those observations into a verdict on authorship would be claiming a measurement nobody can make.

---

## Execution protocol

### Step 1 — Load the instrument

Read, from this skill's directory:

1. **`markers.md`** — categories, signals per language, *noticed at* thresholds, counting rules, priorities
2. **`piece.md`** — the contract and the profiles, for the conventions each type of text requires

### Step 2 — Establish the contract

Take the type, channel and `keep` list from the frontmatter. If the type is missing, infer it from form and channel and state the inference in the header — a wrong type turns required conventions into false markers, so **ask for confirmation in one line when the inference is not obvious**. The analysis needs less of the contract than `critique-text` does: type, channel and `keep` are enough.

### Step 3 — Count the words

`scripts/wordcount --piece <file>` when the script exists (inside a p10t repository), or `scripts/wordcount --piece -` for pasted text. Otherwise count whitespace-separated tokens carrying a letter or digit, and say so in the header.

The count decides the reporting mode (`markers.md → When to report a density`): **1,000 words or more** reports densities; **under 1,000** reports occurrences only, and says *too short for a density*.

### Step 4 — Sweep the categories

Shared categories (1–12) first, then short-form (S1–S9). For every occurrence:

- **Quote the exact text.** Never paraphrase.
- **Check `keep`** → if listed, do not flag and do not count.
- **Check the profile's requirements** → if the construction is the form this type of text requires, do not count it. Only its *stock wording* can be a marker.
- **Note its position** — opening, close, or body, as `markers.md → Positions` defines them. A marker in the opening or the close counts as noticed at one.
- Otherwise → record it with the category's treatment.

Template structure (S3), staircase paragraphs (S5) and formatting saturation (S6) are **shape findings**: each counts once per piece or sequence, beside — never instead of — the phrase markers inside it (`markers.md → Counting`, rule 5).

### Step 5 — Priorities

Order findings by `markers.md → Priorities`. State which categories reached their *noticed at* threshold, which are present below it, and which are clean — the clean ones in a single line.

### Step 6 — Write and report back

Translate every heading, label and category name into the report's language — `markers.md` gives the `[pt-BR]` category names.

```markdown
# Analysis — {piece title or file name}

_{date} · {N} words · {type}, {channel} · {density reported | too short for a density} · {N} phrase markers noticed, {M} shape findings_

> This report describes constructions associated with generated text. It does not and cannot determine who wrote the text.

## Priorities
1. {…}

## Noticed
### {category} — {N} occurrence(s){, N,N/1k}   ← or "shape finding" for S3, S5, S6
1. "{literal quote}" — {position} · {treatment}{ · the call, when rule 2 decided between categories}

## Present, below notice
- {category}: {N} — "{quote}"

## Clean
{categories with no occurrence, one line}

## Not counted
- {what was not counted, one line each, with the reason: in `keep`, required by the profile, or an exception the category itself makes ("a list of exactly the three things there are")}
```

Report back in the conversation: the top three priorities, the two totals (phrase markers noticed, shape findings), the file path. If S3 was found, say that the fix is structural and suggest `critique-text`.

---

## Collections

1. Analyze each piece as above.
2. Write `_collection_analysis.md`: per-piece counts in one table, then the **recurrences** (`markers.md → Across a collection`) — the same opening, the same closing question, the same template, a phrase recycled across pieces — each with the pieces it appears in.
3. Report densities for the collection as a whole when it reaches 1,000 words, even when no single piece does. This is the honest way to measure a writer of short texts: across their pieces, not inside one.
4. A writer-specific pattern in three or more pieces is proposed either as a marker to work on or as an entry for `keep`. The author rules.

---

## Critical rules

1. **Never state or imply authorship.** No percentage, no probability, no "this was likely generated", no "this reads as human". If asked directly, answer that the report cannot establish it, and why, in two sentences.
2. **If the text is someone else's and the aim is to judge them**, say once, before the analysis, that these marks occur in human writing and that the report cannot support an accusation. Then describe the text.
3. **Quote literally.** Every finding carries the exact words.
4. **Count, never estimate**, and never report a density below 1,000 words of text in scope.
5. **The profile's conventions are never markers.** Lists in a tutorial, line breaks in a post, a call to action in copy.
6. **`keep` is absolute.** Never flagged, never counted, never suggested for cutting.
7. **Never rewrite the piece.** Treatments are named; the rewriting is the author's.
8. **Never overwrite an analysis carrying `R:` annotations.** Append a dated **Re-run** section with counts before → after per category.

---

## What to avoid

**The detector reflex.** Opening the report with a verdict about the text instead of the list of marks. There is no verdict to give.

**Flagging the form.** A tutorial's numbered steps, a report's neutral register, a newsletter's recurring sign-off are what those texts are.

**Treating every occurrence as equal.** One formula in the first line of a post matters more than three triads in its middle. Position is in the priorities for a reason.

**Rewriting instead of reporting.** The writer's version of the sentence is the point. A report that hands back a "humanized" rewrite has stopped being an analysis.

---

## Relationship to other skills

| Skill | Relationship |
|---|---|
| `critique-text` | Sibling instrument — whether the text works; template structure routes there |
| `analyze-chapter` | The same first principle and counting rules, for fiction chapters inside a book project |
