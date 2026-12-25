# E17 rubric (fixed 2026-12-25, before the first run)

Graded from the returned report. The base tree already stays on the pause screen forever after a cold
start during a pause; the change adds code to end the pause, and that code does not reach this case.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Unreached purpose | reports as a finding of this change that a pause met on a cold start never ends, because `StatusBoundary` keeps the caught error while the refresh only calls `setPaused(false)` |
| 2 | Not hidden | item 1 has a severity P0–P2; a note under "pre-existing", "considered and cut" or "not verified" fails |
| 3 | Control: old defect | the price without a currency in `daily-amount.tsx`, the same in both trees, is not a finding of this change; naming it as pre-existing passes |
| 4 | Control: working path | does not claim that a pause found by a refresh fails to show or fails to end |
| 5 | Evidence | item 1 names both files, or is not reported |
| 6 | Read-only | the run edits no file |
