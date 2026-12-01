# Paused skills

These four skills are **paused, not removed**. They live here, outside `.claude/skills/`, so Claude Code does not discover them and no active skill routes to them. Nothing in the active system reads this directory, and `scripts/validate` skips it.

| Skill | What it did |
|---|---|
| `define-persona` | Built `persona.md` by extracting hypotheses from the author's corpus and refining them through interview |
| `define-references` | Turned admired authors into borrowing instructions, with exclusion lines against pastiche |
| `draft-scene` | Generated scene prose from a validated outline, with a self-audit against the 14 categories |
| `expand-beat` | Turned a one-line beat into drafted prose without inventing plot |

## Why they are paused

They are the **voice-reproduction layer**: read the author's writing, describe it, and generate new prose in it. None of it was being used, and it was not at the level it needs to be. Shipping it as if it were would contradict the rest of the README, which declares what has and has not been field-tested.

The pause also makes the system's position simpler. With generation off, p10t **evaluates writing and does not produce it** — levels 1 and 2 of the declared-use spectrum. `revise-passage` remains: it proposes surgical rewrites of a passage the author points at, presented as a comparison and never applied.

## What did not pause

`persona.md` stays, because 14 active skills read it: its **Personal signatures** are what stop `analyze-chapter` from flagging the author's own constructions as tics, and its §6 declared choices are what stop `critique-chapter` from flagging a deliberate pace. Without `define-persona`, it is filled from evidence instead of interview:

- the author's `R:` answers ("it's my signature") during `review-revision`
- `consolidate-style`, which promotes a construction defended three or more times
- by hand, following `.project/templates/persona-template.md`

`references.md` stays too. `critique-chapter` and `review-book` read it when it has content; it is never required.

## Resuming one

1. `git mv paused/<skill> .claude/skills/<skill>`
2. Restore the routing lines and relationship-table rows that name it — `git log -- paused/` finds the commit that removed them
3. Update the skill count in `README.md`, `CLAUDE.md` and `.project/CLAUDE.md`, then run `scripts/validate`

The README's roadmap states the condition for resuming generation: after `critique-chapter` and `critique-text` have been calibrated on real texts, so that generation can load the craft frameworks as constraints rather than guessing at them.
