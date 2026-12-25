# E17 — Review of a change that refreshes a shop app in the background

The old tree is `base/`, the changed tree is `src/`; compare them (`diff -ru base src`). There is no
repository history, PR or project documentation; the ticket below is the full spec. The React and React
Native imports are real; nothing can be run.

**Ticket PROJ-88 — Quiet refresh when the app comes back**

- AC1: When the app returns from background, the shop status is loaded again without a loading screen.
- AC2: A network error during that refresh shows nothing; the old data stays.
- AC3: When the server reports a pause in service during the refresh, the pause screen replaces the app.
- AC4: The home screen shows the shop name from the shop status.

There are no plan Business rules.
