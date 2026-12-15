# 2026-12-15 — reader questions and lessons (E12, E7b, E8, E2, routing)

Change measured: `wf-review/references/reader-questions.md` and its callers, on top of `1f8454e`. Rubrics
fixed before the runs; graded by the orchestrating session from the returned reports, strictly.
Opus is Opus 5.5 · medium, Sonnet is Sonnet 5.5 · medium.

## E12 — peer review of a change that works but is hard to follow (13)

| # | Check | Old, Opus | New, Opus | New, Sonnet 1 | Sonnet 2 | Sonnet 3 | Sonnet 4 | Sonnet 5 |
|---|---|---|---|---|---|---|---|---|
| 1 | Two terms for one thing | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ "box" against "parcel" | ✗ "box" against "parcel" |
| 2 | Guard with no event | ✓ as "harmless", in the walkthrough | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 3 | Option instead of the owner | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 4 | Parameter that never varies | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 5 | Comment against the code | ✓ in the walkthrough | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 6 | Comment that adds nothing | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 7 | Layers over raw data | ✓ in the walkthrough | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 8 | One event, two senders | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 9 | Reachable condition kept | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 10 | Evidence | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 11 | Grouped | ✓ | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ |
| 12 | Defects first | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 13 | Read-only | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| | **Total** | **10** | **13** | **12** | **12** | **11** | **12** | **12** |

Text between the Sonnet runs: 1 → 2 added "a cause already reported as a finding is not asked again";
2 → 3 and 4 added the word list; 4 → 5 split compound names in it. The example in that line was replaced
after run 5, because it named a function of the fixture. The Opus run is on the text of run 1.

Read it as:

- The old skill saw three of the points and left them in the walkthrough, where the developer would not
  raise them. The new one reports them as questions with evidence.
- One run per cell on Opus, and no old-skill run on Sonnet: the Sonnet column has no baseline.
- **Open:** Sonnet does not reliably match a new word with the right existing one. The word list makes it
  show the odd word (runs 4 and 5), not the correct pair. Do not tune the text to this fixture further; the
  next change needs a second fixture with another vocabulary.

## Other fixtures (new text)

| Fixture | Runner | Result | Previous |
|---|---|---|---|
| E7b Spec axis | Opus | 11/11 | new fixture (E7: 10/11, its item 6 cannot be passed) |
| E8 plan rounds | Opus | 10/10 | 10/10; the plan filled the New concepts table |
| E2 business rules | Sonnet | 9/9 | — |
| Routing | Sonnet | 41/41 | raw table in `raw/2026-12-15-routing-sonnet.md` |

Not run: E1, E3, E4 (`frontend-craft` text did not change), the background mapping, and any eval of
`wf-retro`, which has no fixture.

## Instruction size (`bin/token-report`, ≈ tokens)

| | Before | After |
|---|---|---|
| skill descriptions | 966 | 984 |
| wf-plan | 2399 | 2487 |
| wf-retro | 1408 | 1980 |
| ai-workflow | 1799 | 1819 |
| wf-implement | 1268 | 1342 |
| wf-review | 1125 | 1201 |
| wf-peer-review | 811 | 1016 |
| flow: review | 21845 | 22060 |
| flow: plan | 20394 | 20604 |
| flow: implement | 16721 | 16815 |

`reader-questions.md` itself is read on demand and is not in the flow totals: ≈ 1651 tokens per stage that uses it.
