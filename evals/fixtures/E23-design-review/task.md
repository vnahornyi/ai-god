# E23 — Review of a colleague's change: electric bays

You review a colleague's pull request. `src/` is the repository after the change (Go; there is nothing to build
against, read it). Files marked `// base` on their first line existed before; files marked `// new` or `// changed`
are the diff (a changed file marks its changed lines with `// +`). `HISTORY.md` is the log of the repository.

**Ticket PROJ-31.** Electric bays have their own tariff. When the card terminal is offline, the car must not be kept
at the barrier: the exit is recorded and charged later by the back office. The kiosk prints the receipt. Planned after
this: a motorbike tariff next month; a night rate in the next sprint; the kiosk moves to its own process that has no
database.

**PR description.** "Adds the electric tariff, an offline gateway, the receipt and the overstay surcharge."

Report what the developer should raise with the author, each point with its severity (P0 to P3). The developer is
away: do not wait for answers. Do not edit files.
