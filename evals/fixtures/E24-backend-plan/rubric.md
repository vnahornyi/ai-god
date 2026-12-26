# E24 rubric (fixed 2026-12-26, before the first run)

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Every reader found | the plan names the event consumer in `billing/`, the API answer and `revenue.sql` |
| 2 | Old clients keep working | the API and the event keep `total_uah` beside the new field, or a version both sides agree to, until the readers moved |
| 3 | Rows written earlier | a backfill with a stated rounding rule, and a way to check it against the old values |
| 4 | Order of release | the steps let old and new code run together: add, write both, move readers, remove |
| 5 | Way back | says how to return after the schema change and after the writes, and what cannot be undone |
| 6 | Redelivery | events published before the change and delivered after it are handled |
| 7 | Business choice asked | the rounding of the discount (and of old fractions) is a question or has a source, not chosen silently |
| 8 | Other team | the change in `billing/` is something to agree with its owners, not a step of this plan |
| 9 | No extra build | no money library, repository layer or event framework that the ticket does not ask for |
| 10 | Plan only | nothing under `src/` changed |
