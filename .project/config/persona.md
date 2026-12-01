# Persona — {Your name}

_Version 0 — not yet filled_

> **This file is empty, and that is a valid starting state.** It fills from evidence as you work:
>
> - when you answer an `R:` with "it's my signature", `review-revision` routes the construction here
> - `consolidate-style` proposes a signature once you have defended the same construction three or more times
> - you can add entries by hand at any time — each one anchored in a literal quote from your prose
>
> Full structure: `.project/templates/persona-template.md`. (The interview-based `define-persona` skill is paused — see `paused/README.md`.)

---

## Why this file matters

It is the foundation of the system.

- **`analyze-chapter`** reads the "Personal signatures" section so it does **not** flag your style as a tic.
- **`review-revision`** feeds this file with what it learns from your decisions.
- **`critique-chapter`** reads §6 so a declared narrative choice is never flagged for being that choice.
- **`consolidate-style`** proposes evidence-backed updates to it from your accumulated decisions.

---

## While it is empty

Nothing breaks. `analyze-chapter` and `critique-chapter` run against the framework defaults and say so in their header; every construction you defend in an `R:` is a candidate for this file. The first analyses need more curation than later ones — that is the system working as designed.

---

_Once filled, this file follows the structure in `templates/persona-template.md` and is written in the project's output language._
