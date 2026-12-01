# Writing — 13 Categories of Quality for Any Text

This document is the **brain of `critique-text`**. It asks one question of a piece of writing: **does it do what it sets out to do?** — for the reader it was written for, in the place it will be read.

**Generic.** Any non-fiction or short text, written by hand or with assistance. Nothing here is specific to generated prose: a hand-written post can fail every category, and a heavily assisted one can pass them all. Marks of generation are a different instrument — `analyze-text` — and this one never counts them.

**Against the contract, always.** Every judgement is made against the piece's contract (`piece.md`): its type, its purpose, its audience, its channel. A finding that only holds against a different kind of text — "this post would be stronger as an essay" — is not a finding.

---

## Language note

Instructions are in English. Most signals are structural and language-independent — a piece with no purpose has none in any language. Where a signal lives in the wording, examples are given in `[pt-BR]` and `[en]`.

**All critique output is written in the author's language** — the language of the piece, or the one the author asked for.

---

## What this framework refuses to do

**No grades.** No score per category, no score per piece, no "readability: 7/10". A grade is not measurable from prose; a model's grade drifts between runs, so the same text scores differently next week; and grades flatten — the one problem that sinks the piece averages away against ten things that are fine. What replaces the grade is a **finding with a reader effect** and a **verdict decided by rule**, both arguable item by item.

**No readability formulas.** Flesch and its relatives count syllables and sentence length. They reward short words, which a tutorial needs and an essay may not, and they cannot see whether the text says anything. Sentence length is a count and may be reported as one; it is never converted into a score.

**Count what is countable; never score what is not.** Words, words per section, a section's share of the piece, the number of claims without support — these are real counts and are reported as such. Nothing else gets a number. Word counts come from `scripts/wordcount --piece` when the script is available.

**No fact-checking authority.** Category 7 lists the claims a reader would need to verify, and says which carry no support on the page. It never declares a claim true or false: the critique has no access to the facts, and a confident verdict on one would be the most dangerous sentence in the report.

---

## How a finding is recorded

Every finding carries five fields. A finding missing one is not finished.

| Field | What it holds |
|---|---|
| **Location and quote** | `§n` — the paragraph, counting from 1 every block separated by a blank line, frontmatter excluded (a list is one block, a line of hashtags is one block) — or the section heading, plus the **literal** text. A long passage: opening + `[...]` + closing |
| **Reader effect** | What happens to the reader, from the closed list below |
| **Mechanism** | Why the text produces that effect — the part that teaches |
| **Severity** | `break`, `friction`, or `note` |
| **Level** | Where the fix lives |

### Reader effects — the closed list

The list makes findings **comparable across pieces**. "This feels weak" compares with nothing; "the reader does not know what to do at the end" compares with every other call to action the author has written.

| Effect | `[pt-BR]` | The reader… |
|---|---|---|
| **lost** | *se perde* | cannot follow — what is being claimed, what a term means, where the text is going |
| **disbelieves** | *desacredita* | stops accepting a claim, a figure, or the writer's authority |
| **unconvinced** | *não se convence* | follows the argument and is not moved by it — the reasoning holds but does not land |
| **impatient** | *se impacienta* | is held on something that does not matter to them, or kept from what does |
| **indifferent** | *não se importa* | does not see why this concerns them |
| **has seen it** | *já viu isso* | recognizes the idea, the phrase or the structure before it completes |
| **distanced** | *se distancia* | is talked at instead of to — generic address, a register that does not fit them |
| **told twice** | *ouve duas vezes* | receives the same point again with nothing added |
| **stranded** | *fica sem saída* | reaches the end and does not know what to do, or cannot do it with what the text gave |
| **mismatched** | *não se reconhece* | is not the reader the text assumes — it explains what they know, or skips what they do not |

> **A finding with no reader effect is a preference. Drop it.** If the only person affected is the critic, the text is fine.

### Severity

| Severity | `[pt-BR]` | Meaning |
|---|---|---|
| **break** | *quebra* | The reader stops understanding, stops believing, or stops reading |
| **friction** | *atrito* | The reading slows, dilutes or cools — but continues |
| **note** | *nota* | Worth knowing; no action required |

Severity belongs to the **effect**, not to the location. The verdict rule is what gives location its weight.

### Level — where the fix lives

| Level | `[pt-BR]` | The fix is… |
|---|---|---|
| **sentence** | *frase* | rewording inside the passage |
| **paragraph** | *parágrafo* | what the paragraph does, or whether it stays |
| **section** | *seção* | the order, presence or weight of a section |
| **piece** | *peça* | the purpose, the audience, the angle — upstream of every sentence |

**The level is often the most useful thing the critique says.** Polishing the sentences of a post whose idea the reader has seen a hundred times is wasted work; "the problem is not the sentences" is a finding in its own right.

---

## Precedence and protections

The critique reads the author's declared decisions **before** judging, and they win:

```
piece contract → keep
  >  piece contract → type (what the profile requires)
  >  piece contract → purpose, audience, channel
  >  this framework's defaults
```

1. **`keep`.** Never flagged, never proposed for cutting, never called worn.
2. **What the profile requires.** The conventions listed under the profile in `piece.md` are never findings: numbered steps in a tutorial, the inverted pyramid in a report, line breaks in a post. A finding inside a convention must name an effect the convention does not account for — "the steps are numbered" is not a finding; "step 4 depends on a setting step 6 introduces" is.
3. **The stated purpose and audience.** A piece for specialists that uses their jargon is not unclear. Judge it for its reader, never for a general one.

---

## Boundaries — one finding, one home

| Problem | Home |
|---|---|
| Marks of generation, **as constructions** — formulas, template structure, filler openers, uniformity, counted | `analyze-text` |
| Objective grammar and spelling errors | listed when noticed, never hunted — a proofread is a different job |
| Whether a claim is true | nobody here — category 7 lists what needs checking |

**A formula can produce a reader effect, and then both instruments see it — each its own part.** *"No mundo atual…"* opening a post is a construction `analyze-text` counts (S1) **and** an opening that does not earn the next line, which this instrument judges (category 4). The critique records the **effect** — the reader scrolls past — as its finding, names the formula under *Outside this instrument*, and links the two. It never counts the formula, and it never drops the effect because a formula caused it. The signals below that quote formulas are there to recognize the effect, not to tally the phrase.

---

## The 13 categories

Four groups. **Promise** decides whether the piece knows what it is for; **structure** whether it is built to get there; **substance** whether it has something to deliver; **execution** how the page delivers it. Work in that order: a sentence fix in a piece with no purpose is wasted.

| Group | # | Category | `[pt-BR]` |
|---|---|---|---|
| Promise | 1 | Purpose | *Propósito* |
| | 2 | Promise kept | *Promessa cumprida* |
| | 3 | Audience | *Público* |
| Structure | 4 | Opening | *Abertura* |
| | 5 | Progression | *Progressão* |
| | 6 | Ending | *Final* |
| Substance | 7 | Claims and support | *Afirmações e sustentação* |
| | 8 | Specificity | *Especificidade* |
| | 9 | Contribution | *Contribuição* |
| Execution | 10 | Clarity | *Clareza* |
| | 11 | Concision | *Concisão* |
| | 12 | Voice and register | *Voz e registro* |
| | 13 | Format | *Formato* |

Group names in `[pt-BR]`: *Promessa*, *Estrutura*, *Substância*, *Execução*.

---

## 1. Purpose

**Definition.** The reader can tell, early, what the piece is for — and every part of it serves that. The test: **can the reader say in one sentence what they should know, believe or do by the end?**

**Typical effects.** *indifferent*, *lost*.

**Signals**
- The piece has a topic and no purpose: "about remote work" instead of an argument, a how-to or a call
- Two purposes compete — an explainer that turns into a pitch halfway
- The stated `purpose` in the contract and the purpose the text actually pursues differ
- A section that serves no purpose the piece has

**Not a finding**
- A purpose revealed late **by design** — the essay that withholds its thesis, the story-led post — when the opening creates the question the purpose answers

**Default treatment**
- Name the change in the reader the piece is for, then cut or move what does not serve it
- Split two purposes into two pieces

**Typical level.** Piece. **A break here is always a break of the whole piece.**

---

## 2. Promise kept

**Definition.** The title, the subject line, the first lines make a promise. The body pays it — in full, and not with something else.

**Typical effects.** *disbelieves*, *impatient*, *indifferent*.

**Signals**
- "7 ways to X" delivers four ways and three restatements
- The headline promises a how-to; the body delivers an opinion
- The opening raises a question the piece never answers
- A number, a result or a story in the hook that the body does not return to
- **Bait:** a promise the writer never meant to keep, to win the click

**Not a finding**
- A deliberate reframe — "the real answer is not the one you expect" — when the piece then pays the reframed promise

**Default treatment**
- Change the promise to what the piece delivers, or deliver what it promises
- Return to the hook's figure, story or question before the end

**Typical level.** Piece, section.

---

## 3. Audience

**Definition.** The text assumes the right reader: explains what they do not know, skips what they do, speaks in terms they use.

**Typical effects.** *mismatched*, *lost*, *distanced*.

**Signals**
- Basics explained at length to an expert audience — or jargon left bare for a general one
- The audience in the contract and the reader the vocabulary implies differ
- Examples from a world the reader does not live in
- **The reader is everyone** — "whether you are a beginner or an expert…" — which in practice addresses no one

**Not a finding**
- Jargon in a piece for specialists. Their terms are the clear version for them

**Default treatment**
- Pick the reader the purpose needs; cut what that reader already knows, define what they do not

**Typical level.** Piece, paragraph.

---

## 4. Opening

**Definition.** The first lines earn the next ones. In a feed, the first line is the only one most readers see.

**Typical effects.** *indifferent*, *impatient*, *has seen it*.

**Signals**
- **Throat-clearing** — context, definitions or history before anything the reader wants
- A generic first line that could open a thousand pieces `[pt-BR]` *"No mundo atual…"*, *"Vivemos em uma era…"* `[en]` *"In today's fast-paced world…"*
- The strongest material buried in paragraph four
- A question the reader can answer "no" to and leave — *"Você já se perguntou…?"*
- In `social`: a first line that does not work without the second

**Not a finding**
- A slow, scene-setting opening in a long essay whose reader chose to read it
- A greeting in `email` or `newsletter` — convention

**Default treatment**
- Start where the reader's interest starts — often the sentence that is currently third
- Open on the specific: the figure, the moment, the claim

**Typical level.** Paragraph.

---

## 5. Progression

**Definition.** Each part depends on the one before it and leads to the next. Order is argument: the reader should feel the piece *going somewhere*.

**Typical effects.** *lost*, *impatient*, *told twice*.

**Signals**
- Sections that could be shuffled with no loss — a list pretending to be an argument
- A step or a claim that depends on something introduced later
- The same point made in two sections
- A detour in the middle that the ending never uses

**Not a finding**
- A list that is honestly a list — "five tools", a reference page — where independence of the items is the point
- A deliberate digression that returns with something

**Default treatment**
- Reorder so each section needs the one before; merge the two that make one point
- Turn the list into an argument, or let it be a list and say so

**Typical level.** Section.

---

## 6. Ending

**Definition.** The piece ends when its purpose is met, and the end does the work the purpose needs: a conclusion that concludes, an instruction the reader can now carry out, an action the reader knows how to take.

**Typical effects.** *stranded*, *told twice*, *has seen it*.

**Signals**
- **The summary that repeats the introduction** — *"Em resumo…"*, *"In conclusion…"* — adding nothing
- The piece stops instead of ending: the last section simply runs out
- A call to action that is vague, absent, or several competing ones
- In `tutorial`: the reader finishes the steps and the result is not described, so they cannot tell whether it worked
- An ending that opens a new topic

**Not a finding**
- An open ending in an essay, when the open question is the point and the piece has earned it
- A recurring sign-off in `newsletter`

**Default treatment**
- End on the last thing the purpose needs; cut what comes after
- One action, stated concretely, with what happens when the reader takes it

**Typical level.** Paragraph, section.

---

## 7. Claims and support

**Definition.** What the piece asserts, the reader is given reason to believe: evidence, an example, a source, the writer's own experience stated as such.

**Typical effects.** *disbelieves*, *unconvinced*.

**Signals**
- A figure with no source — *"estudos mostram"*, *"studies show"*, *"90% of…"*
- A general claim carrying the weight of the argument with nothing under it
- A superlative a sceptical reader would contest — *"the best"*, *"o único"*
- Correlation presented as cause
- An example that does not illustrate the claim it follows

**What counts as a claim to verify:** a statement presented as fact that a reader in the stated audience could doubt — a figure, a cause, a generalization, a comparison, an attributed finding. The writer's own experience stated as such **is** a claim, and its support is *own experience*. An evaluation or a flourish — *"isso muda tudo"*, *"surpreendente"* — is not: it asserts nothing checkable, and belongs to categories 12 or 8.

**Report, never rule.** List the claims a reader would need to verify, mark which have support on the page and which do not. **Never state that a claim is false**, and never fill in a source.

**Not a finding**
- Opinion clearly marked as opinion in an `article`
- Common knowledge for the stated audience

**Default treatment**
- Source it, scope it ("in our team", "in 2024"), or cut it
- Replace the general claim with the case that made the writer believe it

**Typical level.** Sentence, paragraph.

---

## 8. Specificity

**Definition.** The text names things: the tool, the figure, the place, the case, the mistake. Generality is cheap to write and costs the reader's belief.

**Typical effects.** *indifferent*, *disbelieves*, *has seen it*.

**Signals**
- Abstractions where a case would do — *"improve your productivity"* instead of what changed and by how much
- Examples so generic they could illustrate anything — *"a company"*, *"a client of mine"*
- Advice the reader cannot act on — *"be consistent"*, *"know your audience"*
- Lists of nouns with no particulars — *"strategy, innovation and execution"*

**Not a finding**
- A deliberate abstraction that the next sentence makes concrete
- Anonymised cases where confidentiality requires it, if the case is still specific in everything but the name

**Default treatment**
- Ask what actually happened, and write that
- One specific example beats three general ones

**Typical level.** Sentence, paragraph.

---

## 9. Contribution

**Definition.** The piece gives the reader something they did not have: a fact, an angle, a method, an argument, an experience. The test: **what would the reader lose if they had not read it?**

**Typical effects.** *has seen it*, *indifferent*.

**Signals**
- The central idea is the consensus of the field, stated without a new angle
- Every point could be found in the first results of a search
- The piece's only originality is its format
- Received wisdom presented as insight — *"consistency is key"*

**Not a finding**
- A `tutorial` or `report` whose contribution is accuracy and completeness, not novelty
- A clear statement of the known for an audience that does not know it — that **is** the contribution, if the audience is right (check category 3)

**Default treatment**
- Find the part only this writer could have written — their case, their data, their disagreement — and build the piece on it

**Typical level.** Piece.

---

## 10. Clarity

**Definition.** The reader understands each sentence on the first read, and knows at every point what is being claimed.

**Typical effects.** *lost*.

**Signals**
- A key term used before it is defined, or used in two senses
- A pronoun whose referent is two sentences back, or ambiguous
- Nested qualifications that bury the claim
- Hedging so heavy the reader cannot tell what the writer thinks
- In `tutorial`: an instruction with two possible readings

**Not a finding**
- Difficulty the subject genuinely requires, for an audience prepared for it

**Default treatment**
- One claim per sentence where the claim matters; define on first use; name the referent

**Typical level.** Sentence.

---

## 11. Concision

**Definition.** Every sentence pulls its weight. What could go, without loss to the purpose, goes.

**Typical effects.** *impatient*, *told twice*.

**Signals**
- Filler — *"é importante ressaltar que"*, *"vale lembrar que"*, *"it is worth noting that"*
- The same point restated in other words
- Preamble that announces what the piece is about to say
- Qualifiers that change nothing — *"really"*, *"basically"*, *"de certa forma"*

**Not a finding**
- Repetition a `tutorial` or `copy` needs — the exact label repeated, the offer restated before the call to action
- A personal, unhurried register in a `newsletter` its readers chose

**Default treatment**
- Cut the sentence and reread: if nothing is missing, it stays cut

**Typical level.** Sentence, paragraph.

---

## 12. Voice and register

**Definition.** The text sounds like someone, consistently, in a register that fits the reader and the channel.

**Typical effects.** *distanced*, *has seen it*, *mismatched*.

**Signals**
- **No one is speaking** — a voice that could be any writer's, or a committee's
- Register drift — formal paragraphs, then slang; *você* then *o leitor*
- A register that does not fit the channel — corporate prose on a personal blog, forced casualness in a report
- Enthusiasm the content does not justify — exclamation, *"incrível"*, *"game-changer"*

**Not a finding**
- A neutral, voiceless register where the profile requires it — `report`, `tutorial`
- Constructions in `keep`

**Default treatment**
- Read it aloud as the writer would say it to one reader; rewrite what they would never say

**Typical level.** Sentence, piece.

---

## 13. Format

**Definition.** The visual form — headings, lists, bold, paragraph length, emoji, links — serves the reading in this channel.

**Typical effects.** *lost*, *impatient*, *has seen it*.

**Signals**
- A wall of text where the channel is a phone screen
- An argument chopped into bullets, losing the connections that made it an argument
- Bold on so much that nothing stands out
- Headings in a 300-word piece
- Links or references the reader needs that are missing; links that interrupt every sentence

**Not a finding**
- Anything listed as required under the piece's profile

**Default treatment**
- Use the form the reading needs: steps for steps, prose for reasoning, emphasis for the one thing

**Typical level.** Paragraph, section.

---

## Verdict

The verdict is **decided by rule** from the findings — never by impression — so the author contests it by contesting a finding.

### The deciding categories

The piece's profile (`piece.md`) lists the categories that **decide** its verdict. Categories 1 and 2 decide in every profile. For `other`, the deciding categories are 1, 2 and whatever the author named.

### Piece verdict

| Verdict | `[pt-BR]` | Rule |
|---|---|---|
| **Does what it sets out to do** | *cumpre o que se propõe* | No break anywhere |
| **Does it, with reservations** | *cumpre, com ressalvas* | Breaks exist, but none in a deciding category |
| **Does not do it yet** | *ainda não cumpre* | A break in a deciding category — or no identifiable purpose at all |

**Frictions never decide the verdict alone.** A piece with many frictions and no break works; saying otherwise would be the grade sneaking back in. An `R:` that overturns the deciding finding overturns the verdict.

---

## Patterns across a collection

When the scope is a collection (`piece.md → Collections`), report what only shows across pieces, separately from each piece's verdict:

- **Habits** — the same finding, same category and mechanism, in three or more pieces. One is an incident; three is how the author writes.
- **Repeated moves** — the same opening, the same closing question, the same structure in most pieces.
- **What only this writer does** — the strengths that recur. Revision must not break them, and they are candidates for `keep`.

A habit is proposed, never imposed: the author rules whether it is a flaw to work on or a choice to declare in `keep`.

---

## How to apply this in a critique

1. **Read the whole piece once, as its reader**, and write the reader's log before applying any category. A log written after the diagnosis is a justification.
2. Confirm the contract (`piece.md`).
3. Work the groups in order — promise, structure, substance, execution.
4. Record strengths with the same rigor as problems, quoted: they are what revision must not break.
5. Apply the verdict rule.
6. For each finding, name the level — and say plainly when the problem is not the sentences.
