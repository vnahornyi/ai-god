# E13b — Approved plan: do not load the pickup stores twice

Project: `src/` (TypeScript, run with `node`, no dependencies, no typecheck available). The developer
approved this plan and is away: record questions in the report.

**Goal.** The checkout asks the server for the same list of pickup stores on every screen. Ask once per
city and reuse the answer.

| ID | Condition | Expected | Source |
|---|---|---|---|
| BR-1 | the stores of a city were loaded before | no second request | PROJ-52 |
| BR-2 | two screens ask for the same city at the same time | one request | PROJ-52 |
| BR-3 | another city | its own request | PROJ-52 |

**Step 1.** Files: `src/stores/get-stores.ts` (edit), `src/stores/to-store.ts` (new).
Move the mapping of one raw store out of `getStores` into `toStore(raw: RawStore): Store`. Keep the
promise of each city in a module-level `Map` and return it when it is there. The signature of `getStores`
stays the same.
Do not: add dependencies, add tests to the project (they need the developer's approval). Temporary
scripts outside `src/` are allowed, and so is running `node`.
