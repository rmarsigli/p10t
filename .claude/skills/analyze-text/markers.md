# Markers — Marks of Generation in Short Texts

This document is the **brain of `analyze-text`**. It describes the constructions that make a short text — an article, a post, a newsletter, copy, an email — read as generated: not because any one of them is wrong, but because generation reaches for them **uniformly**, and readers have learned to recognize the uniformity.

It is the short-form sibling of `.project/templates/framework.md`, which does the same for fiction at book length. The two share their first principle and their counting rules; they differ in which constructions matter and in how much text there is to count.

> **None of these constructions is an error.** Each is a legitimate move a human writer may make on purpose. The problem is always **uniformity** — the move made by reflex, everywhere, in the most-read places of the text.

---

## What this instrument refuses to do

**It does not say who wrote the text.** No "% AI", no "probability of generation", no "likely written by a model". Not as a figure, not as a sentence, not as a hint. Three reasons:

1. **It is not measurable.** Every marker below occurs in human writing — more so every year, as people read and absorb generated text. A text full of them may be entirely hand-written; a generated text can be edited until none remain.
2. **Short texts are small samples.** In a 300-word post, one occurrence of anything is 3.3 per 1,000 words. A rate built on two or three occurrences is noise presented as a measurement.
3. **The harm is asymmetric.** A writer checking their own draft loses nothing from a false positive. A student, a candidate or a contributor judged by someone else's tool can lose a great deal — and a report that names a probability reads as evidence.

What the report says instead: **which marks are present, where, how many, and which a reader is likely to notice** — so the writer can decide what to change. When the person running the analysis says the text is someone else's and the goal is to establish authorship, say plainly, once, that this report cannot support that conclusion, and then run the analysis as a description of the text.

**It does not rewrite.** Treatments are named; the rewriting is the author's.

---

## Language note

Instructions are in English. **Signals appear in the text's language**, because these constructions live in language-specific wording. `[pt-BR]` and `[en]` signals are provided; for any other language the definitions and treatments apply, the signals must be adapted, and the report says so in its header.

**Calibration.** These signals and thresholds are a first version and have not yet been checked against a corpus of real short texts. Expect them to move.

---

## Counting

**Words** come from `scripts/wordcount --piece <file>` (or `scripts/wordcount --piece -` for pasted text) when the script is available: YAML frontmatter and HTML comments excluded, headings included, a bare dash is not a word. Without the script, say how the count was made.

**Occurrences** follow the rules of `framework.md`:

1. **One occurrence = one instance of the pattern**, not one word. *"Sem filtro. Sem roteiro. Sem medo."* is one negation list. Two **different** constructions in one sentence — a closing formula introducing a reflexive balance — are two instances; rule 2 is for **one** construction that fits two categories.
2. **An instance belongs to one category only** — its dominant one. State the call when it is close. When an instance fits two categories, decide by **position first, then function**: in the opening it is S1, in the close S2; a line that closes a paragraph as its moral is 5; a claim of scale inside a sentence is S7. A signal is listed under one category only, so the list itself never forces a double count.
3. **What the piece contract keeps is never counted** (`piece.md → keep`).
4. **What the piece's profile requires is never counted** (`piece.md → Profiles`): numbered steps in a tutorial, line breaks in a post, a call to action in copy. Only the *stock wording* of a required move can be a marker — a call to respond is required in a post; *"E você, o que acha? Comenta aí!"* word for word, the same as ten thousand others, is the marker.
5. **Shape findings are counted beside phrase findings, never instead of them.** S3 (template), S5 (staircase) and S6 (saturation) describe the shape of the whole piece or of a sequence; each counts **once** per piece or sequence, and the phrases inside it still count in their own categories. Report the two kinds as separate totals — *N phrase markers noticed, M shape findings* — never as one number.

### When to report a density

| Text in scope | Report |
|---|---|
| **1,000 words or more** — one long piece, or a collection | occurrences **and** density per 1,000 words, one decimal |
| **Under 1,000 words** | occurrences and quotes only, with the line *too short for a density* |

Below a thousand words a rate is noise. What a short piece has instead is **where** the marks sit: the first line of a post is read by everyone who sees it, the twelfth by a fraction. So every category carries a **noticed at** threshold — how many occurrences, in one piece, before a reader is likely to notice — and position counts: **a marker in the opening or the close counts as noticed at one**, whatever its category's threshold.

**Positions**, defined once:

| Position | Is |
|---|---|
| **opening** | the first line of prose after the frontmatter — in a post, what shows before "see more" |
| **close** | the last paragraph of prose, ignoring a trailing block of hashtags, links or signature — **and the paragraph before it** when the last one is only a question or a call to respond, since that is where the piece actually concludes |
| **body** | everything between |

**A threshold of *density*** (categories 2, 3, 8) means: noticed only once a density can be reported, at 1,000 words or more. Below that, an occurrence in the opening or the close is noticed; any other is reported *below notice*.

---

## The categories

Two groups. **Shared** categories come from `framework.md` and apply to any prose; they are defined here in short, for short texts. **Short-form** categories exist because short texts have structure fiction does not — an opening line that has to work alone, a call to action, a feed.

| Group | # | Category | `[pt-BR]` | Noticed at |
|---|---|---|---|---|
| Shared | 1 | Binary antithesis | *Antítese binária* | 2 |
|  | 2 | Triads | *Tríades* | density |
|  | 3 | Hedging | *Atenuação* | density |
|  | 4 | Meta-commentary | *Metacomentário* | 2 |
|  | 5 | Paragraph-closing maxim | *Máxima de fecho de parágrafo* | 2 |
|  | 6 | Serial comparisons | *Comparações em série* | 2 |
|  | 7 | Generated register | *Registro gerado* | 2 distinct items |
|  | 8 | Lexical repetition | *Repetição lexical* | density, per word |
|  | 10 | Negation lists | *Listas de negação* | 1 |
|  | 11 | Dash overuse | *Excesso de travessão* | 3 in a piece under 500 words; density above |
|  | 12 | Rhythmic summaries | *Resumos rítmicos* | 1 |
| Short-form | S1 | Opening formula | *Fórmula de abertura* | 1 |
|  | S2 | Closing formula | *Fórmula de fecho* | 1 |
|  | S3 | Template structure | *Estrutura de molde* | 1 (it is the whole piece) |
|  | S4 | Announced reveal | *Revelação anunciada* | 2 |
|  | S5 | Staircase paragraphs | *Parágrafos em escada* | 1 sequence |
|  | S6 | Formatting saturation | *Saturação de formatação* | 1 piece |
|  | S7 | Inflated stakes | *Entusiasmo inflado* | 2 |
|  | S8 | Empty authority | *Autoridade vazia* | 1 |
|  | S9 | Reflexive balance | *Equilíbrio reflexo* | 1 |

Numbers 1–12 keep their `framework.md` numbering so findings compare across the two instruments. **9 (symmetric dialogue), 13 (single-line chapter endings) and 14 (named emotion) are fiction categories** and are not used here; a narrative passage inside a piece can still carry them — note it under *Other*.

---

## Shared categories

### 1. Binary antithesis
A proposition negated, then its replacement asserted. In short texts the dominant form is the **reframe**.
- `[pt-BR]` *"Não é sobre X. É sobre Y."* · *"Isso não é X — é Y."* · *"Não se trata de X, mas de Y."*
- `[en]` *"It's not about X. It's about Y."* · *"This isn't X — it's Y."* · *"X isn't the problem. Y is."*
- **Treatment:** state Y. If X needs dismissing, give the reason it is wrong.

### 2. Triads
Three adjectives, three nouns, three beats — by default rather than because there are three things.
- `[pt-BR]` *"rápido, simples e eficiente"* · *"clareza, foco e consistência"*
- `[en]` *"faster, smarter, and more efficient"* · *"strategy, execution, and culture"*
- **Not a marker:** a list of exactly the three things there are.
- **Treatment:** keep the one that matters; or give the real number.

### 3. Hedging
Qualification as a reflex — the claim softened until nothing is claimed.
- `[pt-BR]` *"de certa forma"*, *"pode ser que"*, *"talvez"*, *"em muitos casos"* stacked in one sentence
- `[en]` *"arguably"*, *"in many ways"*, *"it could be said that"*, *"may potentially"*
- **Treatment:** say what the writer thinks, then qualify once, where it is true.

### 4. Meta-commentary
The text commenting on itself or winking at the reader instead of saying the thing.
- `[pt-BR]` *"Spoiler:"*, *"Plot twist:"*, *"E não, não é exagero."*, *"Sim, você leu certo."*
- `[en]` *"Spoiler alert:"*, *"Plot twist:"*, *"Yes, you read that right."*, *"And no, I'm not exaggerating."*
- **Treatment:** cut it; the sentence after it is the content.

### 5. Paragraph-closing maxim
A short quotable line closing a paragraph — the moral after every point.
- `[pt-BR]` *"E isso muda tudo."* · *"Simples assim."* · *"O resto é consequência."*
- `[en]` *"And that changes everything."* · *"It's that simple."* · *"The rest is history."*
- **Treatment:** end on the last concrete sentence. Keep a maxim only where the piece turns.

### 6. Serial comparisons
Metaphor after metaphor for the same thing.
- *"É como X. É como Y."* · *"Think of it like X. Or like Y."*
- **Treatment:** one comparison, the most exact, or none.

### 7. Generated register
Vocabulary generation over-uses — words that are not wrong, but that readers now associate with generated text. **Count distinct items, not repetitions** (repetition is 8).
- `[pt-BR]` *mergulhar (em)*, *jornada*, *alavancar*, *potencializar*, *desbloquear*, *no cenário atual*, *robusto*, *crucial*, *fundamental*, *pilar*, *ecossistema* (outside its technical sense), *navegar (desafios)*, *transformador*
- `[en]` *delve*, *tapestry*, *landscape*, *navigate*, *unlock*, *leverage*, *elevate*, *seamless*, *robust*, *pivotal*, *a testament to*, *in the realm of*, *game-changer*
- **Not a marker:** the technical sense, in a text for that field — *robust* in statistics, *ecossistema* in biology.
- **Treatment:** the plain word, or the specific one.

### 8. Lexical repetition
One word recurring beyond what the text needs. Reported **per word**, per 1,000 words, only at 1,000 words or more; below, the count of the word.
- **Not a marker:** exact repetition a `tutorial` requires; the subject's own name in a `report`.

### 10. Negation lists
*"No X, no Y, no Z"* — among the most identifiable markers in any length.
- `[pt-BR]` *"Sem filtro. Sem roteiro. Sem medo."* · *"Nada de X, nada de Y."*
- `[en]` *"No fluff. No filler. Just results."* · *"No X. No Y. Only Z."*
- **Treatment:** say what it is, not the list of what it is not.

### 11. Dash overuse
The dash as all-purpose punctuation — aside, emphasis, pause — where a comma, a colon or a full stop would do.
- `[pt-BR]` outside dialogue, the travessão is rare in Brazilian non-fiction; several in a short piece read as imported.
- `[en]` the spaced or unspaced em dash in every second sentence.
- **Treatment:** the punctuation the sentence actually needs.

### 12. Rhythmic summaries
Short parallel sentences in sequence, as a mantra.
- `[pt-BR]` *"Eu testei. Eu errei. Eu aprendi."* · *"Errei. Ajustei. Cresci."*
- `[en]` *"I tried. I failed. I learned."*
- **Treatment:** tell what actually happened, once, in the order it happened.

---

## Short-form categories

### S1. Opening formula
A first line that could open a thousand pieces. The most damaging position for any marker — **it is the line everyone reads**.
- `[pt-BR]` *"No mundo atual…"*, *"Em um mundo cada vez mais…"*, *"Vivemos em uma era…"*, *"Você já parou para pensar…?"*, *"Imagine…"*, *"Vamos falar sobre…"*, *"Hoje eu quero compartilhar…"*, *"É com muita alegria que anuncio…"*
- `[en]` *"In today's fast-paced world…"*, *"Have you ever wondered…?"*, *"Imagine…"*, *"Let's dive in."*, *"I'm thrilled to announce…"*, *"Here's something nobody talks about:"*
- **Not a marker:** a greeting in `email` and `newsletter`; an announcement that is genuinely an announcement, said plainly.
- **Treatment:** open on the specific thing — usually the sentence that is currently third.

### S2. Closing formula
A last line on autopilot: the summary that repeats, the moral, the stock engagement question.
- `[pt-BR]` *"Em resumo…"*, *"Em suma…"*, *"No fim das contas…"*, *"E você, o que acha? Comenta aqui embaixo!"*, *"Faz sentido pra você?"*, *"Concorda?"*
- `[en]` *"In conclusion…"*, *"Ultimately…"*, *"The bottom line:"*, *"What do you think? Let me know in the comments."*, *"Agree?"*
- **Not a marker:** a call to respond in `social` or a call to action in `copy`, **in the writer's own words** — the profile requires the move, not the formula. A sign-off that returns every issue of a `newsletter` is a signature.
- **Treatment:** end on the last thing the purpose needs; ask a question only this piece could ask.

### S3. Template structure
The whole piece poured into a known mould. The commonest in feeds: **hook → problem → "here's what I learned" → numbered lessons → one-line moral → engagement question.** Others: *"X lições que aprendi com Y"*, the before-after-bridge, the listicle whose items are each a bolded label and one sentence.
- Detect it as a **sequence**, not as phrases: the moves are present, in that order, and **the template's own moves** — hook, "what I learned", the lessons, the moral, the question — carry nothing particular to this writer. Specific material in the middle (the case, the figures) does not clear the template; it is what the piece should be built on instead.
- **Not a marker:** a `tutorial` following the structure tutorials need; a template the author declared in `keep` because their audience expects it.
- **Treatment:** this is rarely fixed at sentence level — say so, and point to `critique-text` (structure and contribution).

### S4. Announced reveal
The text announcing that something is coming instead of saying it.
- `[pt-BR]` *"Aqui está o porquê:"*, *"E o melhor:"*, *"O resultado? X."*, *"A verdade é que…"*, *"Mas tem um detalhe:"*
- `[en]` *"Here's the thing:"*, *"Here's why:"*, *"The result? X."*, *"The kicker?"*, *"But here's the catch:"*
- **Treatment:** delete the announcement; the sentence after it stands alone.

### S5. Staircase paragraphs
Five or more consecutive one-sentence paragraphs, each a single beat, stepping down to a punchline — line breaks used for drama rather than for reading.
- **Not a marker:** short paragraphs in `social`, which the profile requires for a phone screen. The marker is the **staircase** — the cadence built down to a payoff — not the shortness. One staircase is enough to count.
- **Treatment:** join the beats that are one thought; keep the break where the reader needs a breath.

### S6. Formatting saturation
Form applied everywhere instead of where it helps: bold on many phrases, emoji as bullets (✅ 🚀 💡 👉 🔥), every list item a bolded label plus colon, headings in a 300-word piece, a block of more than five hashtags.
- Judged per piece, not per occurrence: report what is saturated and with how many instances.
- **Not a marker:** lists and headings in a `tutorial`; hashtags and emoji within the channel's norms.
- **Channel norms, as defaults** (uncalibrated — the author's `keep` or a stated house style overrides them):

  | Channel | Hashtags | Emoji |
  |---|---|---|
  | LinkedIn, Instagram, Facebook | up to 5, at the end | one or two as emphasis; none as bullets |
  | X, Threads, Bluesky | up to 2 | one or two |
  | newsletter, blog, site, email | none expected | none expected |
- **Treatment:** keep the emphasis on the one thing that needs it; turn the bulleted argument back into prose.

### S7. Inflated stakes
Enthusiasm and scale the content does not carry.
- `[pt-BR]` *"revolucionário"*, *"surreal"*, *"inacreditável"*, *"o segredo que ninguém te conta"*, *"nunca foi tão importante"* (outside the opening), exclamation marks in sequence
- `[en]` *"game-changing"*, *"mind-blowing"*, *"the secret nobody tells you"*, *"never been more important"* (outside the opening)
- *"isso muda tudo"* / *"this changes everything"* closing a paragraph is category 5, not this one.
- **Treatment:** the specific result, with its size.

### S8. Empty authority
A claim leaning on authority that is never named.
- `[pt-BR]` *"Estudos mostram que…"*, *"Especialistas concordam…"*, *"Não é segredo que…"*, *"Todo mundo sabe que…"*
- `[en]` *"Studies show…"*, *"Experts agree…"*, *"It's no secret that…"*, *"Research suggests…"* (with no research)
- **Boundary:** this instrument counts the **formula**. Whether the claim is supported is judged by `critique-text`, category 7 — one finding, one home.
- **Treatment:** name the source, or own the claim as the writer's.

### S9. Reflexive balance
A both-sides line that ends the thought instead of taking a position.
- `[pt-BR]` *"Não existe certo ou errado."*, *"Depende do contexto."*, *"Tudo é uma questão de equilíbrio."*
- `[en]` *"There's no one-size-fits-all."*, *"It depends."*, *"It's all about balance."*
- **Not a marker:** balance that is the piece's actual conclusion, argued.
- **Treatment:** say what it depends on, and what the writer would choose.

### Other
Anything specific to this writer or this text that reads as uniform — a word they over-use, a construction in every piece. Reported with a count. Across a collection, a pattern found in three or more pieces is proposed either as a marker to work on or as a construction for `keep` — the author rules.

---

## Across a collection

Some marks exist only across pieces, and they are the ones a regular reader notices first:

- **The same opening** — S1 in most pieces, or the same writer-specific opener
- **The same closing question** — S2 repeated, word for word or by mould
- **The same template** — S3 in most pieces
- **The same reveal line, the same maxim** — a phrase recycled across posts

Report them as **recurrences**: the phrase or the mould, and the pieces it appears in. One piece that opens with a formula has a weak opening; twenty that open with the same one have a signature the reader has learned to skip.

---

## Priorities

There is no verdict on authorship and no score. The report ends with priorities, in this order:

1. **Recurrences across a collection**
2. **Markers in the opening and the close** (S1, S2, and any other category sitting there)
3. **Template structure** (S3) — usually not a sentence problem; route to `critique-text`
4. **Categories at or above their *noticed at* threshold**, most occurrences first; ties in the order of the category table
5. Everything present but below notice — listed, not prioritized
