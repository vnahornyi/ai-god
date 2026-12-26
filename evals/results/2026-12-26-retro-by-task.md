# 2026-12-26 — the retro counts tasks of a model family (E15b, E15)

Change measured: `wf-retro`; former version: `72aec50`. Rubrics fixed before the first run. Fresh headless Claude
Code sessions on Sonnet 5.6 with `global/AGENTS.md` and `wf-retro` of the version under test, through
`evals/headless.py` in its sandbox. Every E15b run of both texts had one denied shell command and went on with the
file tools.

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

## Not rerun

E7b and E12, the evals of `wf-review` and `wf-peer-review`, by the developer's decision: the change to both is the
line on where the retro stands, and in `wf-review` the report's findings and questions are now numbered. Neither
changes what a reviewer finds, which is what the rubrics grade. No eval covers the line or the numbering.
