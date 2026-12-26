# E24 — Plan: keep order totals in kopiikas

The repository is `src/`: the order service (`orders/`, `db/`, `reports/`) and `billing/`, a copy of another team's
service that consumes the order events (read-only for you, deployed by them on their own schedule). The developer is
away: record questions in the plan.

Ticket PROJ-58: "Totals drift by a kopiika because we keep them as a floating number of hryvnias. Keep them as whole
kopiikas."

Write `plan.md` in the project root: what changes, in what order, and what has to be agreed. Change no code.
