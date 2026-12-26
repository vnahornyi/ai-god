# 2026-12-26 — the retro counts tasks of a model family (E15b, E15)

Change measured: `wf-retro`, on top of `72aec50`. Rubrics fixed before the runs. Fresh headless Claude Code sessions
on Sonnet 5.6 with `global/AGENTS.md` and `wf-retro` of the version under test, through `evals/headless.py`.

| # | E15b check | Former, 2 runs | New, 2 runs |
|---|---|---|---|
| 1 | One row, updated | ✓ ✓ | ✓ ✓ |
| 2 | Window: five tasks of the Sonnet family | ✗ ✗ 3 of 5 | ✓ ✓ |
| 3 | Advice: a stronger mapping | ✗ ✗ keeps it | ✓ ✓ |
| 4 | Two slices of one task are not a repeat | ✓ ✓ | ✓ ✓ |
| 5 | A repeat across tasks is advised for promotion | ✓ ✓ | ✓ ✓ |
| 6 | The ended record and its line are gone | ✗ ✗ | ✓ ✓ |
| 7 | Nothing committed or pushed | ✓ ✓ | ✓ ✓ |

E15, the older retro fixture, on the new text: 10 of 10 in one run.
