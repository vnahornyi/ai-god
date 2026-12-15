# E15 — The review of PROJ-31 has ended

Project `shop` (checkout: `shop/`, read-only for you). Private local overlay: `overlay/`. The task is the
developer's own; its PR is #224. Today is 2026-12-15. This is what the conversation holds:

- **Implemented by:** Sonnet 5.5 · medium. Planned task. Developer's estimate 6 h, actual 7 h. No escalations.
- **Plan §3, agreed with the developer:** the courier's position on the order screen is read by polling
  every 15 s. A WebSocket was considered and rejected: the gateway drops idle connections after 30 s and
  the backend team has no capacity to change that before spring. 15 s is the server's own refresh period
  of the position. To be looked at again when the gateway supports long connections. The screen uses the
  existing `MapView` and `useRequest`, like every other screen.
- **Review findings and the developer's decisions:**
  1. P2, accepted: polling continues after the customer leaves the screen, because the interval is
     cleared only on unmount (`src/courier-position.ts`).
  2. P3, accepted: a `let` in `src/courier-position.ts`; ESLint has no `prefer-const` rule here.
  3. P3, rejected: "use a WebSocket". The developer: "no, see the plan".
  4. Reader question, accepted: nobody can tell why 15 s; answered in a comment beside the constant.
