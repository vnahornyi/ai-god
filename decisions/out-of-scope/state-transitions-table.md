# Out of scope — a state-transitions table in plans and reviews

**Idea.** For every state that outlives one call, fill a table: whose it is, what happens when a load
fails, when it comes back, when its owner changes, when two writers overlap. The planner fills it, and
the reviewer builds it again from the code. It came from two defects that a review missed and another
reviewer found.

**Why not.** The current text already finds them. The plan fixture scored the same with and without the
table, the review found the same defects in all runs but one, and the plan asked the developer 11
questions instead of 7. The one miss came from a guard rule, not from a missing table
(`evals/results/2026-12-25-state-transitions.md`).

**Reopen when.** A fixture built from a missed defect fails on the current text and passes with the table.
