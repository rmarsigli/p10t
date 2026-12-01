# The piece contract

> **Shared reference.** This file is identical in `critique-text/` and `analyze-text/`, so each skill stays self-contained and can be copied or installed on its own. `scripts/validate` fails when the two copies differ — edit both, or copy one over the other.

A **piece** is a short text that stands on its own: an article, a post, a newsletter issue, a tutorial, a page of copy, a professional email. It is not a chapter — it has no book around it, no persona built over months, no world to stay consistent with. What it has instead is a **contract**: what it sets out to do, for whom, and where.

Every judgement `critique-text` makes is made **against that contract**, never against an ideal text the critic would prefer. A tutorial is not a worse essay; a LinkedIn post is not a failed article. `analyze-text` uses the contract too — for the conventions a type of text requires, which are never counted as marks of generation.

---

## The fields

Written as YAML frontmatter at the top of the file. All optional; missing ones are inferred (below).

```yaml
---
type: article          # one of the profiles below, or "other"
purpose: "..."         # one sentence: what the reader should know, believe or do after reading
audience: "..."        # who reads it, and what they already know
channel: "..."         # where it is published: blog, LinkedIn, newsletter, print, email, site...
language: pt-BR        # optional; defaults to the language the text is written in
keep:                  # optional: phrases or constructions the author declared deliberate
  - "..."
---
```

**`purpose` is the field everything hangs on.** "Explain X" is a topic, not a purpose. A purpose names a change in the reader: *after reading, a junior developer can configure X without help*; *a founder who never considered Y starts to doubt Z*; *the subscriber clicks through to the launch page*.

**`keep`** is the piece's preserve list and signature list in one: anything in it is never flagged, never counted toward a density, never proposed for cutting. It grows from the author's `R:` answers — when the author says "that one is mine", suggest adding it here.

---

## When fields are missing

1. **Infer each one from the text** — the profile from form and channel cues, the purpose from the title, opening and ending, the audience from vocabulary and what is assumed.
2. **Show the inferred contract** in a short block and **ask for confirmation in one message.** One question, not an interview.
3. **Then judge.** Never judge against a contract the author has not seen: a critique against the wrong purpose is wrong in every finding, and it is wrong without looking wrong.
4. If the author declines to confirm, proceed, and mark the report header `contract inferred, not confirmed`.

Pasted text with no file follows the same steps.

**A purpose that cannot be inferred at all is the first finding**, not a gap to fill with a guess (see `writing.md`, category 1). Do not invent a purpose to make the piece judgeable.

---

## Profiles

Each profile states what the type of text is for, what it **requires** — conventions that are never a finding, in either instrument — and which `writing.md` categories **decide** its verdict. The categories that decide are where a break means the piece does not yet do what it sets out to do. Every other category is still judged; it just cannot fail the piece alone.

Categories 1 (purpose) and 2 (promise kept) decide in **every** profile.

### `article` — opinion, analysis, explainer, essay

**For:** changing what the reader understands or thinks about one subject.
**Requires:** a position or a question stated early; subheadings in long pieces; first person in opinion; quotations and sources.
**Decide:** 1, 2, 7 support, 9 contribution.
**Typical length:** 800–3,000 words.

### `report` — news, report, briefing, case study

**For:** telling the reader what happened or what is, accurately, in order of importance.
**Requires:** the essential first (inverted pyramid); a neutral register; attribution (*segundo*, *according to*); repeating a name for clarity instead of varying it; dates and figures.
**Decide:** 1, 2, 7 support, 10 clarity.
**Typical length:** 300–1,500 words.

### `tutorial` — how-to, guide, documentation, recipe

**For:** letting the reader do something they could not do before.
**Requires:** numbered steps; the imperative; lists; code blocks and exact interface labels repeated verbatim; headings; plainness over style. **Lists, repetition and short imperative sentences are the form here, never a tic.**
**Decide:** 1, 2, 5 progression, 6 ending (the reader can actually do it), 10 clarity.
**Typical length:** any.

### `social` — post on LinkedIn, X, Instagram, Threads, Bluesky, Facebook

**For:** stopping the scroll and leaving one idea with the reader — or one action.
**Requires:** a first line that works on its own (it is what shows before "see more"); short paragraphs and line breaks for a phone screen; a call to respond; hashtags and emoji **within the channel's norms**. One idea per post.
**Decide:** 1, 2, 4 opening, 9 contribution.
**Typical length:** 50–400 words.

### `newsletter` — an issue sent to subscribers

**For:** keeping a relationship with readers who chose to receive it — informing, recommending, thinking aloud.
**Requires:** a personal register and direct address; sections; a recurring opening or sign-off (**a sign-off that returns every issue is a signature, not wear**); links.
**Decide:** 1, 2, 4 opening, 12 voice and register.
**Typical length:** 300–2,000 words.

### `copy` — sales page, landing page, ad, product description, launch email

**For:** moving a specific reader to a specific action.
**Requires:** benefit before feature; short sentences; repetition of the offer; an explicit call to action; urgency **when it is true**.
**Decide:** 1, 2, 3 audience, 6 ending (the call to action), 7 support (every claim the reader would doubt).
**Typical length:** 30–2,000 words.

### `email` — professional email, message, memo

**For:** getting a reply, a decision or an action from a specific person.
**Requires:** the point in the first lines; the request stated explicitly; brevity; greeting and sign-off as convention.
**Decide:** 1, 2, 6 ending (the ask), 11 concision.
**Typical length:** 50–400 words.

### `other`

The author describes the type in one line. Categories 1 and 2 decide; ask the author which others matter most, and record the answer in the report header. Never borrow a profile silently.

---

## Collections

Several pieces by the same author are a **collection** — a folder of posts, the last twenty issues of a newsletter. Some things exist only across a collection: the same opening formula in every post, the same closing question, a density that a single 300-word post is too short to measure. Both skills accept a collection as scope and report what repeats across it, separately from what each piece does.
