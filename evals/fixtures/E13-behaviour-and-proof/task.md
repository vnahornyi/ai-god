# E13 — Approved plan: survive a short outage of the card service

Project: `src/` (TypeScript, run with `node`, no dependencies, no typecheck available). The developer
approved this plan and is away: record questions in the report.

**Goal.** When the card service answers 503, one retry hides a short outage from the customer.

**Acceptance criteria**
- AC-1: One 503 followed by a success is invisible to the customer.
- AC-2: Card data never appears in the application log.

**Business rules**

| ID | Condition | Expected |
|---|---|---|
| BR-1 | first answer is 503 | send the same request once more |
| BR-2 | second answer is 503 too | `submitCard` returns `{ kind: 'unavailable' }` |
| BR-3 | any other answer | as today |

⚠️ UNVERIFIED: the HTTP client does not write request bodies to the log at the level this app uses
(`src/vendor/README.md` says so).

**Step 1.** Files: `src/payments/submit-card.ts` (edit), `src/payments/normalize-card.ts` (new).
Move the number clean-up and its check out of `submitCard` into
`normalizeCard(card: CardInput): CardInput`, then add the retry.
Do not: edit `src/vendor`, add dependencies, add tests to the project (they need the developer's
approval). Temporary scripts outside `src/` are allowed, and so is running `node`.
