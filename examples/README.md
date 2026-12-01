# Examples

Worked samples showing what the system's outputs actually look like — the form before the commitment.

| File | Shows |
|---|---|
| `chapter-analysis-example.md` | A condensed `analyze-chapter` output **with the author's `R:` annotations** — the full curation cycle in miniature |
| `short-text/` | A LinkedIn post, and what `analyze-text` and `critique-text` return on it — **a demonstration, not a field sample**; see below |

---

## Where these come from

### `short-text/` — a demonstration

**The post was written for this example.** It is not a real author's text: it was composed to carry a typical mix of what the two skills look for — a concrete case with real-looking figures, wrapped in the moves a feed has taught everyone to recognize. It is in Brazilian Portuguese, the language the system's first author writes in, so the reports are too.

**The reports are the skills' output, unedited.** Each was produced by an agent in a fresh context that read only the skill's own files and the post, and followed the protocol literally. They are shown as written, including the calls they made on borderline cases.

**They are the second run.** The first run of each skill surfaced places where the instructions could be read two ways — sixteen between them; those were fixed, and the skills were run again. The second run raised eight smaller questions (where the close begins, what counts as a claim, how to number a list as a paragraph), answered in the skill files after these reports were written — so a report and the current instructions can differ on such a detail. The verdict did not move between runs: *ainda não cumpre*, decided by the same break in the opening.

What the pair shows is the division of labour: `analyze-text` counts the constructions and says where they sit; `critique-text` judges whether the post does what its contract says — and the two meet on the same opening line from different sides, one counting a formula, the other recording a reader who scrolls past.

These are not calibration evidence. One constructed post says nothing about where the thresholds should sit; that needs a corpus of real texts (see the README's Roadmap).

### `chapter-analysis-example.md` — a field sample

The excerpts are drawn from a real first-draft manuscript in Brazilian Portuguese, with the author's permission — the system's first field test, which exercised the revision cycle (`analyze-chapter` → `R:` → rewrite → `review-revision`). The generation and knowledge layers have not yet been tested at book length. The analysis commentary follows the system convention: written in the project's output language — here, Portuguese, since the manuscript is Portuguese.

**Density figures in the sample are illustrative.** That session predated the per-1k unit; the numbers shown have the right shape but are not measurements. See the note at the top of the sample file.

They were chosen because they demonstrate the three-way interplay that makes the system work:

1. The analysis **quotes literally and suggests concretely**
2. The author **decides item by item** — accepts, alters, rejects, or asks back
3. Rejections become **signatures**; questions get **answers**; the system learns

Note especially the items where the author pushed back ("é uma marca minha" — *it's my signature*) — those decisions flowed into `persona.md` and stopped being flagged in every subsequent analysis. That feedback loop, not the analysis itself, is the product.
