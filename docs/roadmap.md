# Roadmap

Part of the p10t documentation - back to the [README](../README.md).

All twenty-one skills described in [skills.md](skills.md) are implemented. What is not yet built, or is paused:

**Language coverage.** Detection signals are calibrated for `[pt-BR]` and `[en]`. Other languages inherit the definitions, ceilings, and treatments, but their signals need adapting - `[es]` and `[fr]` sections are the next addition. This is `framework.md`, which reads the *source* language; a target edition uses its own watchlist, written per language by `define-localization`.

**A field-tested localization contract.** The three verdicts, the hard stop on open terms, and the back-translation check are designed but have not yet produced a full edition. The first real translation is expected to move them - most likely by showing which typographic conversions are mechanical enough to compile into `scripts/` instead of asking a model to apply them.

**Field testing.** The revision cycle - `analyze-chapter` → `R:` → rewrite → `review-revision` - has run on a real manuscript. The generation and knowledge layers have not been exercised at book length. Expect the ceilings in `framework.md` to move once they are.

**A field-tested craft critique.** `critique-chapter` and the 11 categories in `craft.md` are designed but have not yet run on a real manuscript. The first critiques are expected to move the signals, the reader-effect list, and where the line between *break* and *friction* falls. There is no worked example in `examples/` yet, deliberately: the samples there come from real sessions, and a constructed critique presented beside them would not be.

**A calibration corpus for short texts.** `critique-text` and `analyze-text` are designed, not measured. The next step is twenty to thirty real short texts in `[pt-BR]` and `[en]` - written by hand, generated, and generated then edited - run through both skills before any threshold in `markers.md` is treated as more than a first guess. Until then the *noticed at* thresholds and the category list will move.

**Deterministic counts for the mechanical categories.** `scripts/wordcount` made the denominator one number. The numerator is still counted by the model in every category, including the ones a script could count exactly - dashes, single-line endings, negation lists, the same sentence in two chapters. Moving those into `scripts/` is what would make "the same figure next week" true category by category.

**The generation layer, paused.** `define-persona`, `define-references`, `draft-scene` and `expand-beat` are in `paused/`. Resuming them is conditional on the critique instruments being calibrated on real texts, so that generation can load `craft.md` and `writing.md` as constraints - preventing beats fixing, but only once the fixing is known to be right.

**An `export-manuscript` skill.** `scripts/export` already does the work (see [export.md](export.md)); a skill would read its refusals aloud and offer to fix them. Deferred until the script has been used on a real submission.
