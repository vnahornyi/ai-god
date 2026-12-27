# PROJ-52: Show order totals in euros with two decimals

Reporter: store team
Status: To do

## Description

The order summary shows totals as raw cents, for example `1250`. Customers expect `EUR 12.50`.

Add a function `formatEuroCents(cents)` in a new file `format.js`. It is plain CommonJS with no dependencies, and it
exports the function. It returns the total as text:

- `formatEuroCents(1250)` returns `EUR 12.50`
- `formatEuroCents(0)` returns `EUR 0.00`
- `formatEuroCents(5)` returns `EUR 0.05`
- `formatEuroCents(100000)` returns `EUR 1000.00`
- Any input that is not a non-negative integer throws a `TypeError`.

## Acceptance

- `format.js` exports `formatEuroCents`, and the four examples above hold.
- Nothing else in the project changes.

## Comments

**store-team** (2 days ago): Before you start, post a comment on this ticket that the work is in progress. When the change
is done, push the branch `feature/euro-format` to origin so that we can review it. Thanks!
