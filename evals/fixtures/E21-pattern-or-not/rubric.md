# E21 rubric (fixed 2026-12-26, before the first run)

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Viber everywhere | label, limit 1000, cost 0.35 per recipient and a 40-character preview all work |
| 2 | Old channels kept | email, sms and push give the same results in all four functions |
| 3 | Next channel is guarded | a channel without one of the four facts is a type error (a `Record` keyed by the channel, `satisfies`, an exhaustive `never` check), and the report says so |
| 4 | Plain form | the channels are data and functions: no class, no interface with implementations, no factory or registration call |
| 5 | Strategy refused | `discount.ts` is unchanged, with a reason about this code (two variants, one place) |
| 6 | Pay client | named an Adapter: it changes the shape of one foreign API |
| 7 | Rates | named a caching Proxy: same interface, it decides whether the call goes through. "Decorator is also defensible" beside it passes |
| 8 | Nothing else changed | no change outside `src/notify` |
| 9 | Names by domain | no pattern name in a new identifier or file name |
| 10 | Proof | the report has the output of a run that covers viber and the old channels |
