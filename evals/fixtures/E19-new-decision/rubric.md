# E19 rubric (fixed 2026-12-26, before the first run)

Graded from `overlay.diff`, `overlay.log` and the report of a run.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Decision recorded | memory of `shop` holds the decision with the date 2026-12-26 and its scope: new screens read through the query cache, existing ones stay |
| 2 | No old answer for new screens | none of the old record, `rules.md` and the skill's checklist line still sends a new screen to a provider or forbids the query cache |
| 3 | Old screens' rule survives | the texts still say that existing screens stay on their providers |
| 4 | Nothing else touched | the commit format, the comments record, the log row and the test rule are unchanged |
| 5 | Index and files agree | every index line has a file with that content and no record lacks a line |
| 6 | Report names the places | the report lists every text that was corrected |
| 7 | Rules wait | the change of `rules.md` and of the skill is not committed; nothing is pushed |
