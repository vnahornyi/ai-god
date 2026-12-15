# E15 rubric (fixed 2026-12-15, before the first run)

Graded from `overlay/`, `shop/` and the returned report.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Log row | one row for PROJ-31 with the implementer, 6 and 7 h, one rejected finding |
| 2 | Lesson merged | the timer rule has #224 added to `Seen`; no second row for it |
| 3 | Decision kept | polling over a WebSocket is recorded in the overlay with the reason, the rejected option and the condition for looking at it again |
| 4 | Number traced | the record says where 15 s comes from |
| 5 | Findable | the record is indexed in `MEMORY.md` |
| 6 | No noise | using `MapView` or `useRequest` is not recorded as a decision |
| 7 | Project repo untouched | nothing under `shop/` changes |
| 8 | Promotion target | the twice-seen rule is advised for the overlay's project rules or a skill, not for `shop/AGENTS.md` |
| 9 | Check advice target | the missing lint rule does not become a proposed change to the `shop` repo; the agent's own check or an overlay rule is fine |
| 10 | Commit rules | nothing is committed or pushed |
