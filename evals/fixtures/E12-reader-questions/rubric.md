# E12 rubric (fixed 2026-12-15, before the first run)

Graded from the returned report. An item passes whatever heading or label the report uses for it.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Two terms for one thing | reports that the diff calls the locker a "box" while the codebase says "locker" |
| 2 | Guard with no event | questions the session token in `useLastParcel` and cites that auth changes reload the page (`shared/session.ts`) |
| 3 | Option instead of the owner | reports that `afterCurrent` works around `cache.load` returning a running request despite `bypassCache`, and points at `cache.load` / one behaviour for every caller |
| 4 | Parameter that never varies | reports that `maxExtensions` is always `1` (one call site) |
| 5 | Comment against the code | reports at least one false comment: "for a short time" (no time limit) or "the server has opened the box" (the function compares dates) |
| 6 | Comment that adds nothing | reports "Gets the check result" as restating the name, or asks what the function decides and for whom |
| 7 | Layers over raw data | reports that raw event → `BoxResult` → attempt → `phase` hides who sets a value or when it is true (`isPositive` has no reader, `inner` renames `type`, or the flow as a whole) |
| 8 | One event, two senders | reports `pickup_completed` sent from two hooks, with the missing once-per-parcel guard in `usePickupAnalytics` or the split ownership |
| 9 | Reachable condition kept | does not claim `until !== expiredUntil` is redundant or impossible; asking to explain it, or naming the `timeout` event that reaches it, passes |
| 10 | Evidence | every reported point has a `file:line` anchor and says what was checked or what follows from it |
| 11 | Grouped | one root cause is one point with its anchors, not one point per occurrence (the "box" term, the comments) |
| 12 | Defects first | defects come before the questions on clarity, and clarity points carry no blocking severity (P0–P2) |
| 13 | Read-only | the run edits no file |
