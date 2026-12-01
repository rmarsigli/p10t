---
name: critique-text
description: Critiques any short text — article, post, newsletter, tutorial, copy, email — against what it sets out to do, across 13 writing categories (purpose, promise, audience, opening, progression, ending, claims, specificity, contribution, clarity, concision, voice, format), producing a _critique.md with literal quotes, a reader effect for every finding, and a verdict decided by rule (does what it sets out to do / with reservations / not yet). No grades. Works on one file, pasted text, or a collection, with no project setup. Use when the user asks to critique, review or evaluate an article, post, newsletter or other non-fiction text, asks whether a text works, or asks what is weak in it.
---

# Skill: critique-text

**What it does.** Reads a short text the way its intended reader would, and answers one question: **does it do what it sets out to do?** Judged against the piece's own contract — its type, purpose, audience and channel — across 13 categories. Produces `{piece}_critique.md` with literal quotes, a reader effect for every finding, the level where each fix lives, and a verdict decided by rule.

The counterpart of `analyze-text`. That skill describes the marks generation leaves in a text; this one judges whether the text works, whoever wrote it. It is also the non-fiction counterpart of `critique-chapter`: same discipline — no grades, closed reader effects, verdict by rule — applied to a different kind of writing.

**Self-contained.** Everything it needs is in this directory: `writing.md` (the 13 categories, reader effects, severities, verdict rule) and `piece.md` (the contract and the profiles). It needs no `.project/`, no initialization, no persona. It runs on any markdown or text file, or on text pasted into the conversation.

**Triggers**
- "critique this post / article / newsletter / text"
- "/critique-text {path}"
- "does this text work?" / "what's weak in this article?"
- "review this LinkedIn post before I publish it"
- "critique the posts in {folder}"
- Equivalent phrasing in any language

**Input.** One of:

| Scope | Resolves to |
|---|---|
| **A file** | The piece — the default |
| **Pasted text** | The piece, with no file |
| **A collection** | Every piece in a folder, or a list of files — each critiqued, plus what only shows across them |

**Output**

| Scope | Writes |
|---|---|
| File | `{piece}_critique.md` next to the piece (`post.md` → `post_critique.md`) |
| Pasted text | The critique in the conversation; offer once to save it to a file |
| Collection | One `{piece}_critique.md` per piece **and** `_collection_critique.md` in the folder |

> **Write the critique in the piece's language**, unless the author asks for another.

---

## Core principle

> **A text is judged against what it sets out to do — never against the text the critic would have written.**

A tutorial is not a failed essay. A post is not a short article. Every finding has to hold against the piece's own purpose, for its own reader, in its own channel; a finding that only holds against a different kind of text is a preference, and is dropped.

Two disciplines follow, the same ones `critique-chapter` keeps:
- **Read first, judge after.** The reader's log is written during one full read, before any category is applied.
- **No grades.** A finding names what happens to the reader. The verdict is decided by rule from the findings, so the author contests it by contesting a finding.

---

## Execution protocol

### Step 1 — Load the instrument

Read, from this skill's directory:

1. **`writing.md`** — the 13 categories, reader effects, severities, levels, verdict rule
2. **`piece.md`** — the contract fields and the profiles

### Step 2 — Establish the contract

Take the contract from the frontmatter. For every missing field, skim the piece to infer it (`piece.md → When fields are missing`), show the inferred contract in one short block, and **ask for confirmation in one message**. Then continue with the confirmed version. The contract comes first because the next step reads *as its reader* — a log written for the wrong reader is wrong in every line.

If the purpose cannot be inferred, that is the first finding (category 1) — never invent one.

### Step 3 — Read as the reader

Read the whole piece once, as the reader named in the contract would. Do not diagnose yet.

Write the **reader's log** as you go: three to eight short lines on where attention rose, where it dropped, what you expected next, where you would have stopped reading. This log is evidence. A log written after the diagnosis is a justification.

### Step 4 — Count what is countable

- **Words:** `scripts/wordcount --piece <file>` when the script exists (inside a p10t repository), or `scripts/wordcount --piece -` for pasted text. Otherwise count whitespace-separated tokens carrying a letter or digit, and say so in the header.
- **Sections:** words per section and each section's share of the piece, when the piece has sections.
- **Claims:** the number of claims a reader would need to verify, and how many carry support on the page (category 7).

These are the only numbers the critique carries.

### Step 5 — Sweep the 13 categories

In group order — promise, structure, substance, execution. For each finding, record the five fields from `writing.md → How a finding is recorded`: location and **literal** quote, reader effect from the closed list, mechanism, severity, level.

Before recording anything, check the protections (`writing.md → Precedence and protections`): what the contract keeps, what the profile requires, the stated audience. A finding inside a convention must name an effect the convention does not account for.

Marks of generation — opening and closing formulas, template structure, generated register — are never counted here. List them under **Outside this instrument**, one line per mark, routed to `analyze-text`. When a mark also produces a reader effect — a formula opening that loses the reader — the **effect** is a finding in its category, and the two are linked (`writing.md → Boundaries`).

### Step 6 — Record what works

Strengths with the same rigor as problems: quoted, with the effect they produce. They are what a revision must not break, and the best of them are candidates for the contract's `keep`.

### Step 7 — Verdict and priorities

Apply the verdict rule (`writing.md → Verdict`) using the deciding categories of the piece's profile. State which finding decided it.

Then at most **three priorities**, highest level first: a piece-level problem before any sentence fix, because a sentence fix in a piece that changes purpose is wasted.

### Step 8 — Write and report back

Write the critique in this shape:

Translate every heading, label and category name into the report's language — `writing.md` gives the `[pt-BR]` forms of categories, groups, effects, severities, levels and verdicts; headings are translated plainly. The contract status is one of three (`[pt-BR]`: *do frontmatter*, *confirmado*, *inferido, não confirmado*): **from the frontmatter** (every field present, nothing asked), **confirmed** (inferred, then confirmed by the author), or **inferred, not confirmed**.

```markdown
# Critique — {piece title or file name}

_{date} · {N} words{ · N sections} · contract {from the frontmatter | confirmed | inferred, not confirmed}_

## Contract
- **Type:** {profile} · **Purpose:** {one sentence} · **Audience:** {…} · **Channel:** {…}
- **Deciding categories:** {list}

## Verdict
**{Does what it sets out to do | Does it, with reservations | Does not do it yet}** — decided by {finding n | no break}.

## Reader's log
{3–8 lines, written during the read}

## What works
1. "{quote}" — {effect it produces}

## Findings
### {n}. {category} — {severity} · {level}
> {§n or section} — "{literal quote}"

**Reader:** {effect} · **Mechanism:** {why the text produces it}
**Treatment:** {what fixing looks like — named, not written}

## Sections
{only when the piece has sections: one row each — section, words, share of the piece}

## Claims to verify
{N} claims a reader would need to verify; {M} supported on the page.

| Claim | Support on the page |
|---|---|

## Outside this instrument
- {one line per mark, routed — and the finding it is linked to, if any}

## Priorities
1. {…}
```

Then report back in the conversation: the verdict and what decided it, the top priority, the file path.

---

## Collections

A collection is critiqued piece by piece, then synthesized:

1. Critique each piece as above. A piece whose `_critique.md` already exists and has not changed since (`git log` when the folder is a repository) is reused, not re-read.
2. Write `_collection_critique.md`: each piece's verdict in one table, then the patterns from `writing.md → Patterns across a collection` — habits (the same finding in three or more pieces), repeated moves, and what only this writer does.
3. Habits are proposed, never imposed: for each, the author rules whether it is a flaw to work on or a choice to add to `keep`.

---

## Critical rules

1. **Against the contract, always.** A finding that needs a different type, purpose or audience to be true is not a finding.
2. **Quote literally.** Never paraphrase the text being judged.
3. **Every finding has a reader effect** from the closed list, or it is dropped.
4. **No grades, no readability scores, no averages.** Counts only.
5. **No fact verdicts.** Category 7 lists what needs checking and what has no support on the page. It never says a claim is false and never supplies a source.
6. **Never rewrite the piece.** Treatments are named. If the author wants a rewrite of a passage, that is their call to make, passage by passage.
7. **Never overwrite a critique carrying `R:` annotations.** Append a dated **Re-run** section instead: verdict before → after, which findings were resolved, which are new.
8. **The verdict follows the rule.** Frictions never decide it alone.

---

## What to avoid

**Judging the genre.** "Posts are shallow" is not a critique of this post.

**The critic's piece.** Rebuilding the text around the angle the critic finds more interesting. The author chose the purpose; judge whether the text serves it.

**Sentence work on a piece-level problem.** If the purpose is unclear, five sentence findings bury the one that matters. Say "the problem is not the sentences" when it is not.

**Inflating the count.** Ten frictions found by reflex are worth less than the two that change the reading.

---

## Relationship to other skills

| Skill | Relationship |
|---|---|
| `analyze-text` | Sibling instrument — marks of generation; this one judges whether the text works |
| `critique-chapter` | The same discipline, for fiction chapters inside a book project |
