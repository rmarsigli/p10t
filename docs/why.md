# Why p10t exists

Part of the p10t documentation - back to the [README](../README.md).

## In plain terms

You are writing a book. You want a machine's help without the book ending up sounding like a machine wrote it.

The obvious approach - ask a chatbot to write a chapter, then edit it - fails in a specific way. The machine's fingerprints are not in its word choice, which you would catch. They are in the *shape* of its sentences, repeated across a hundred thousand words until the prose reads smooth and anonymous. You cannot edit that out by hand, because by chapter forty you no longer see it.

p10t attacks that from the other side. It is a set of twenty-one instructions an AI coding agent follows, plus a folder of files describing **your** book: how you write, who your characters are, what your world does not explain. Point it at a chapter and it does not rewrite anything. It hands the chapter back to you **measured** - every suspect construction quoted, counted, and compared against what you have already declared to be your own voice. You rule on each one. Your rulings become permanent, and the next chapter is judged against them.

The unit is `occurrences per 1,000 words`. That matters more than it sounds: an editor tells you a chapter feels overwritten, and you have an opinion to argue with. p10t tells you the figure is 4.5 against a ceiling of 2.0, and it will be the same figure next week.

It also reads the chapter the way an editor does, and asks the question the markers cannot: **does it work?** Does each scene earn its place, does the reader follow, believe, keep turning pages - and where it fails, is the problem in the sentences, the scene, or three chapters upstream? No grades: every finding names what happens to the reader (*lost*, *impatient*, *has seen it*), and the verdict is decided by rule from the findings, so you contest it by contesting a finding.

**It works on short texts too.** An article, a LinkedIn post, a newsletter issue, a tutorial, a page of copy: point `critique-text` at it and it judges the piece against what the piece sets out to do - its purpose, its reader, its channel - and `analyze-text` shows you the constructions that make it read as generated. No book, no setup, no persona. And no verdict on who wrote it: that cannot be measured, and the tool says so instead of guessing.

**Three things it does that a careful human reader cannot:**

- **Catches the sentence you reused in chapters 3, 11 and 24.** Nobody reading a book front to back over two weeks notices this. It is also the single most damaging thing a critical reader can find, because unlike a tic it has no stylistic defence.
- **Holds the continuity contract** - timeline arithmetic, and who knows what *when*, across the whole manuscript.
- **Remembers your decisions.** Protect a phrase once and nothing suggests cutting it again. Human editors forget; a new editor never knew.

**Who it is for:** anyone writing long-form fiction who wants a rigorous second reader that remembers every decision, and anyone publishing shorter texts who wants to know, before publishing, whether the piece does its job and what in it reads as machine-made. It is a working system, not a demo, and it runs entirely on your machine - plain markdown files in a git repository, no service, no account, nothing uploaded.

> **A note on language.** All instructions, skills, and templates are written in English - the language LLMs handle most reliably, and it keeps the project portable. **Your manuscript and all generated output stay in your language.** Set it in `.project/config/project.yaml`.

---

## The problem

Writing fiction with LLM assistance produces a peculiar result: the structure is yours, the concept is yours, the dramatic decisions are yours - but **the sentences belong to the machine**. And machine sentences have a signature.

It is not a signature of poor quality. It is a signature of *uniformity*: binary antithesis, triads, philosophical hedging, an aphorism closing every paragraph, em-dashes everywhere, emotion named instead of shown. In isolation, each is a legitimate figure of speech. Accumulated across an entire book, they become a mechanical meter that critical readers detect even without being able to name it.

The result is prose that reads as competent and impersonal at the same time. Good enough not to be rejected, generic enough not to be remembered.

**p10t exists to solve this.**

And it is only half the problem. Prose with every marker removed is clean, not good. A chapter can be free of tics and still fail: the scene that changes nothing, the turn summarized in a sentence while the drive to the house takes three pages, the motive the reader stops believing, the exposition that halts the scene at its peak. None of that is a machine signature - hand-written chapters fail the same way - and none of it shows up in a density count. So p10t carries a second instrument, judged rather than counted: eleven craft categories, each finding anchored to a literal quote and a reader effect.

---

## The principle

> The AI proposes. The author decides. The system learns.

Three commitments:

**1. Active human curation, always.**
No stylistic decision is automatic. The system flags, quotes, and suggests - the author responds item by item, marking what they accept, alter, or reject. Every rejection is information: it becomes a permanent rule.

**2. Extract the voice, do not invent it.**
The system does not ask "how do you want to write?". It reads what you have already written, identifies what is yours, and starts defending it. Elevated vocabulary is not a flaw if it is yours. A tic you recognize and want to keep stops being a tic - it becomes a signature.

**3. Preventing beats fixing.**
LLM tics mark sentence *structure*, not just word choice. Rewriting afterwards is cosmetic. The system's endgame is prose that is **born** in the right voice, carrying persona, world, and constraints from the first token. The generation layer that would do it is **paused** until the critique instruments are calibrated on real texts - see the [Roadmap](roadmap.md).

---

## What p10t is not

Stated up front, because each of these is a fair question to ask of a system like this.

**It is not a way to make generated text pass as human.** This is the serious objection and it deserves a real answer rather than a slogan. The markers p10t removes are markers of *uniformity* - triads, binary antithesis, an aphorism closing every paragraph. Removing them by rewriting in the author's own documented voice makes the prose more theirs, not less. But the honest part: if someone fed it wholly generated text and curated nothing, it would help them polish that text, and no tool can prevent it. What this system does instead is **keep the record**. Every suggestion requires an explicit ruling, every ruling is committed, and the analysis refuses to output a "% human" figure precisely because that number cannot be measured from prose. A system that made the dishonest version easy would not bother with any of that.

**It is not an editor - it has no editorial authority.** It judges: `critique-chapter` will tell you a chapter does not work yet, which scene breaks it, and why. What it will not do is make the call stick. The structural reason is in the first principle: the AI proposes, the author decides. That makes the system trustworthy and it also makes it an instrument you operate - and you cannot be gatekept by a tool you control. A good editor sometimes has to say "you are wrong, cut it" and be believed. p10t never will, and changing that would break the thing that makes it worth using. The honest limit that follows: a finding is only as good as the reading behind it, and the craft categories have not yet been field-tested at book length.

**It does not grade.** No score per chapter, no score per category, no average - for the same reason it refuses a "% human" figure. A grade cannot be measured from prose, a model's grade drifts between runs, and the one problem that sinks a chapter averages away against ten that are fine.

**It is not a publisher.** Publishing houses sell capital, distribution, rights and imprint. Editing is a service they bundle, not the product. p10t touches none of it.

**It is not finished, and it is not widely tested.** The revision cycle - `analyze-chapter` → `R:` → rewrite → `review-revision` - has run on a real manuscript. The knowledge layer has not been exercised at book length, and the short-text instruments have not yet run on a real corpus. Detection signals exist for `[pt-BR]` and `[en]` only. Expect the ceilings in `framework.md` to move. See the [Roadmap](roadmap.md).

---

## Honesty as method

This system does not exist to hide AI use. It exists so that declared use is defensible.

There is a known spectrum:

| Level | Use | Reception |
| --- | --- | --- |
| 1 | AI for brainstorming | Nobody minds |
| 2 | AI for revision | Accepted |
| 3 | AI as drafter with human curation | Legitimate if declared |
| 4 | AI as drafter, passed off as solo authorship | Reputationally risky |
| 5 | AI generating whole books unsupervised | Poorly regarded |

`p10t` is designed for **levels 1 to 3, with 3 as the ceiling** - and, as shipped today, it **operates at levels 1 and 2 only**: the generation layer is paused.

That is the intended shape. The analysis and learning layers generate no prose at all: `analyze-chapter`, `critique-chapter`, `critique-text`, `analyze-text`, `review-revision`, `scan-recurrences` and `consolidate-style` read what you wrote and hand it back measured or judged, which is level 2 with nothing to declare beyond having used a tool. Working out a chapter's obligations before writing it is level 1. `revise-passage` proposes a rewrite of a passage you point at, as a comparison you rule on. Level 3 belonged to the generation layer, which is paused (`paused/README.md`).

Levels 4 and 5 are outside the design rather than guarded against. Level 5 has nowhere to put curation, and curation is the entire mechanism. Level 4 is not a technical state but a choice about what you say afterwards - and the system's answer to it is to make the honest version cheap, because by then the record of every decision already exists.

Declaring "I used AI for 40% of this project" is honest. What changes with this system is what those 40% mean: not "40% generated and shipped raw", but "40% generated in intensive collaboration, within a defined voice, reviewed item by item".

---

## Project notes

**Plain markdown, git-versioned.** No proprietary format, no lock-in. The manuscript is text; the knowledge about the manuscript is text; the skills are text.

**Native discovery, still portable.** Skills live in `.claude/skills/` with YAML frontmatter - Claude Code discovers and triggers them automatically. For any other agent, they are ordinary markdown files: the root `CLAUDE.md` says where they live and how to follow them. Moving away from Claude Code would be a folder rename, not a rewrite.

**The system improves over time.** The first chapter analyzed needs heavy manual correction. The tenth needs little - because `persona.md`, `preserve-list.md`, and `recurrences.md` have accumulated real knowledge about the work and the author.
