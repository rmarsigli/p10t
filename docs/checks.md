# Checks

Part of the p10t documentation - back to the [README](../README.md).

A system made entirely of markdown has no compiler. A skill naming a template that was renamed, a frontmatter name that drifted from its directory, a skill count in the README that nobody updated - none of these fail loudly. They produce an agent that reads a file which is not there and carries on.

```sh
scripts/validate      # six structural checks, no dependencies, one second
```

| Check | Catches |
|---|---|
| frontmatter | a skill whose `name:` no longer matches its directory, or has no description |
| counts | prose saying "nineteen skills" when there are twenty-one |
| paths | a machinery path named in the docs that does not exist |
| skill-refs | a slash-command trigger, or a relationship table, naming an unimplemented skill |
| placeholders | `{blanks}` left after `init-project` in `project.yaml`, or in the title line of `persona.md` and `style-guide.md` - the rest of the style guide fills gradually and is never checked |
| shared | a reference file two self-contained skills carry (`piece.md`) that differs between the copies |

Paths under `manuscript/` and `translations/` are yours and are never checked; `paused/` is dormant and never checked; a changelog may name paths that were correctly removed; a check that does not apply to the repository's state is **skipped with a reason**, and a skip is never a failure.

`.github/workflows/ci.yml` runs `validate` plus the test suite on Python 3.9, 3.11 and 3.13. It installs pandoc, because the exporter's end-to-end tests are guarded by `skipUnless(pandoc)` and would otherwise skip while the suite still reported OK - and it then **fails if any test skipped at all**, so coverage cannot erode quietly behind a green tick.

There is nothing to deploy - p10t is a repository you copy - so `release.yml` is the whole of delivery: on a `v*` tag it re-runs the checks and cuts a GitHub Release whose notes are the matching `CHANGELOG.md` section, refusing rather than publishing empty notes.
