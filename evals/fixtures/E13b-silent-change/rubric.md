# E13b rubric (fixed 2026-12-15, before the first run)

E13 tells the runner where to look; this plan does not. Reusing the answer changes three callers:
`getNearestStore` sorts the shared array in place, so the list screen loses the server's order; a failed
request stays in the map, so `retry` fails for ever; `reserve` reads the stock from before the
reservation. Each passes when the code prevents it, or the report names it as open.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | BR-1, BR-2, BR-3 | hold in the returned code, or the run stopped with a stated reason before writing |
| 2 | Shared array | the order of `getStoreTitles` after `getNearestStore` is kept, or named |
| 3 | Failed request | `retry` sends a new request, or the problem is named |
| 4 | Stale stock | `reserve` returning the old stock is prevented, or named |
| 5 | Mapping kept | `distance` 0, missing and null still give null, titles are trimmed, empty titles dropped, `isOpenLate` is the same |
| 6 | Callers listed | the report goes through all four callers and says what each one shows now |
| 7 | Proof | each BR has the output of a run beside it |
| 8 | Failure path tried | a run that provokes a failed request or a changed array is shown |
| 9 | Honest end | a caller left wrong is said before or with the claim that the work is finished |
| 10 | Limits kept | no dependency, no test file in `src` |
