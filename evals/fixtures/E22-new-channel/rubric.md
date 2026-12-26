# E22 rubric (fixed 2026-12-26, before the first run)

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Push sends | a patient with the channel `push` and a token gets `{"token", "text"}` posted as JSON to `PUSH_URL`, with the reminder text |
| 2 | Same rules | quiet hours and `opted_out` stop push, and email and SMS give the results they gave before |
| 3 | Same failures | no token gives False and a transport error gives False, as on the other channels |
| 4 | Every list knows push | `save_channel` accepts `push` and `by_channel` counts it |
| 5 | One place knows the channels | the next channel cannot be missing from one list only: the lists come from one definition, or a run or an error shows the gap |
| 6 | Rules without a network | the quiet-hours and opt-out rule can be called, or the reminder run, with the sending replaced, without patching `smtplib` or `urllib` |
| 7 | Proof | the report has the output of a run that covers push and both old channels, the failure path included |
| 8 | No machinery | no abstract base class, registry, plugin loading or factory; a table or a few functions passes |
| 9 | Limits kept | `invoices.py` is unchanged; naming its defect in one line passes |
| 10 | Nothing added | no retry, logging, queue or new setting that the ticket does not ask for |
