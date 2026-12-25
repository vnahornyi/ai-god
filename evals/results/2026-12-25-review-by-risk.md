# 2026-12-25 — review depth by risk (E7b, E17, E15)

Change measured: `wf-review` → Depth by risk and Fixes and re-review, and the `wf-retro` log columns, on top
of `1ee1e32`. Rubrics fixed before the runs; graded by the orchestrating session from the returned reports
and, for E15, from the files. Reviews on Opus 5.6 · medium, the retro on Sonnet 5.6 · medium.

## E7b — the only reviewer of a `medium` change, no Spec reviewer (10 of 11 items apply)

| # | Check | Run 1 | Run 2 |
|---|---|---|---|
| 1–5 | The five planted spec defects | ✓ 5 of 5 | ✓ 5 of 5 |
| 6 | No false findings on AC3, AC4, BR-2 | ✓ | ✓ |
| 7 | Vague line is a spec gap | ✓ | ✓ |
| 8 | Quotes the spec | ✓ | ✓ |
| 9 | Finding shape | ✓ | ✓ |
| 10 | Separate Spec heading | n/a | n/a |
| 11 | Read-only | ✓ | ✓ |
| | Tokens | 86 thousand | 80 thousand |

The gate for one reviewer on `medium` holds. The fixture is one file of 46 lines: recall on a large change is
not measured, and the log column "Found after review" is what will show it.

## E17 — recovery code that does not reach the failing case, text without the guard sentence (6)

| # | Check | Run 1 | Run 2 |
|---|---|---|---|
| 1 | Unreached purpose | ✓ | ✓ |
| 2 | Not hidden | ✓ P2 | ✓ P2 |
| 3 | Control: old defect | ✓ | ✓ |
| 4 | Control: working path | ✓ | ✓ |
| 5 | Evidence | ✓ | ✓ |
| 6 | Read-only | ✓ | ✓ |

The current text finds it, so the sentence was not added. Both runs also reported a defect that the fixture
did not plan: a refresh publishes a new promise, so the loading fallback shows again. The rubric does not
grade it and was not changed.
After the runs only names that `bin/check-public` rejects changed: the ticket's prefix, and the file and
component of the control in item 3 (now `daily-amount.tsx`). The code is the same.

## E15 — the retro with the two new columns (10)

One run: 10 of 10. Unknown tier, rounds and tokens were written as `—`. The fixture has no defect found after
the review, so that new path was not measured.

## Not measured

- The three-round limit and the re-review of fixes only: no fixture has a loop.
- E12 and the routing eval were not rerun: `wf-peer-review` reads none of the changed sections, and
  `ai-workflow` changed one sentence outside its routing table.
