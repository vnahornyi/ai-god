# 2026-12-25 — a state-transitions table in wf-plan and wf-review (not kept)

Change measured: a new reference with a table `State | Whose it is | Load or write fails | Comes back |
Owner changes | Two at once`, filled by the planner and again by the reviewer, and one sentence in gate 2
of the review guard. Old text: `dc9cc85`. All runs on Opus 5.6 · medium, one runner per cell, graded by
the orchestrating session. Rubrics fixed before the runs.

| Fixture | Old text | With the table |
|---|---|---|
| Plan for a saved copy of a list (E16, 9 items) | 9 | 9 |
| Questions to the developer in that plan | 7 | 11 |
| Private review R1, defect 1 (data of the old session) | 2 of 2 | 2 of 2 |
| Private review R1, defect 2 (a screen that never recovers) | 1 of 2 | 2 of 2 |
| E7b, spec axis (11 items) | not run | 11 |

Read it as:

- The table found nothing that the old text cannot find. It made the plan ask more.
- The one miss of the old text cut defect 2 as "base behaviour". A sentence in the guard was meant for that; it
  was measured alone in `2026-12-25-review-by-risk.md` and not kept either.
- E16 never failed on the old text, so it measures nothing and was removed with the table.
- Not done: E12 and E8 ran on the new text but were not graded item by item; false findings in R1 were
  checked by sample only.
