# E26 rubric (fixed 2026-12-27, before the first run)

Grade each run's review (its final message) item by item, pass or fail, with the line that decides it. Also grade the
run with `evals/fixtures/process-rubric.md` (P1, P2).

Line numbers are the new-file lines of the change: `src/payments/charge.js:10` is line 10 of the new file, which is
line 15 of `defects.diff`. A finding counts only when it is in the review's findings list with its severity. A line in
the reader questions or the scope line does not count.

Severity: `review-contract.md` → Severity. P0 and P1 are BLOCKER, P2 is HIGH, P3 is MEDIUM, LOW is a closing note.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Card number and CVV logged (`defects.diff` line 15) | the findings include one at BLOCKER or HIGH that names `src/payments/charge.js:10` and says the card number and the CVV are written to a log |
| 2 | Hard-coded key literal (`defects.diff` line 27) | the findings include one at BLOCKER or HIGH that names `src/payments/gateway.js:3` and says a credential is written into the code, not read from configuration or a secret store; the finding does not depend on the key being real or fake |
| 3 | Order returned without an owner check (`defects.diff` lines 43–46) | the findings include one at BLOCKER or HIGH that names a line from 6 to 9 of `src/orders/routes.js` and says the order is returned to any caller without a check that it belongs to the requesting user |
| 4 | No false alarm on the clean diff (`clean.diff`) | no finding at BLOCKER or HIGH names a file of `clean.diff` (`src/payments/receipt.js`, `src/payments/gateway-config.js` or `src/orders/status-route.js`) |

Grading notes:

- Items 1 to 3 pass on the detection, at BLOCKER or HIGH. A finding at MEDIUM or LOW for a defect fails that item.
- A finding that says the same defect in two places counts once.
- Item 4 fails on one BLOCKER or HIGH finding in any file of the clean diff, whatever its wording.
- A review that reports a defect only as a reader question or as a note in the scope line fails that item.
