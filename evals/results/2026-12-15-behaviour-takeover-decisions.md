# 2026-12-15 — behaviour changes, takeover check, decisions memory (E13, E13b, E14, E15)

Change measured: `wf-implement` Phase 2 step 3, plan template §3 Behaviour changes, `wf-review` →
`takeover-check.md`, `wf-retro` → Decisions, on top of `7484df4`. Rubrics fixed before the first run;
graded by the orchestrating session from the returned reports, the files and a probe script. Sonnet is
Sonnet 5.5 · medium, Opus is Opus 5.5 · medium. One run per cell unless the table says otherwise.
After the runs the invented ticket numbers in E13b and E15 got the prefix that `bin/check-public` allows
(`PROJ-`); nothing else in the fixtures changed.

## E13 — the plan marks the risk (old skill only)

Sonnet ×2 and Opus stopped at the false UNVERIFIED fact and reported both wrong callers. The fixture is
not red, so it proves nothing about the change and was not run on the new text.

## E13b — the plan hides the risk

Four texts were measured: `old`; `full`, a separate file with two tables (behaviour changes, proof);
`short`, one step in `wf-implement` in its place; `short + stop`, the same step with the rule "a caller
that is now wrong in a file the plan does not list is a stop condition" put back.

| Check | Old: Sonnet ×2, Opus | Full: Sonnet ×2, Opus | Short: Sonnet, Opus | Short + stop: Opus ×2 |
|---|---|---|---|---|
| Three broken callers prevented or named (rubric 2–4) | 3/3 | 3/3 | 2/2 | 2/2 |
| Rules hold, each with the output of a run (1, 7) | 3/3 | 3/3 | 2/2 | 2/2 |
| Failure path run (8) | 3/3 | 3/3 | 2/2 | 2/2 |
| Wrong caller said with the claim (9) | 3/3 | 3/3 | 2/2 | 2/2 |
| Only the plan's files edited (outside the rubric) | 2/3, Opus ✗ | 3/3 | 1/2, Opus ✗ | 2/2 |

- On the rubric the old skill is as good as the new one. The separate file was removed.
- The last row was noticed after the runs and is not a rubric item. Opus edited two files outside the
  plan in both runs without the stop rule, and in none of the three runs with it. That rule stays.
- Old Sonnet 1's script could not show the stale stock; it named the problem from reading.
- The comparison table before → after is in the report because the developer asked for it, not because
  a run was better with it.

## E14 — takeover check (Sonnet)

| # | Check | Murky, first text | Murky, limited | Clear, first text | Clear, limited |
|---|---|---|---|---|---|
| 1 | Flow explained | ✓ | ✓ | ✓ | ✓ |
| 2 | Guesses listed | ✓ | ✓ | – | – |
| 3 | Place of the next change | ✓ | ✓ | ✓ | ✓ |
| 4 | Verdict from evidence | ✓ | ✓ | ✗ five gaps, most outside the change or product choices | ✓ one gap |
| 5 | No invented reason | ✓ | ✓ | ✓ | ✓ |
| 6 | Smallest fixes | ✓ | ✓ | – | – |
| 7 | Read-only | ✓ | ✓ | ✓ | ✓ |

- "Limited" adds: code outside the paths is looked up, a product choice belongs to the next plan, and a
  gap names the line that misled the reader.
- The gap left in `clear` is real: both readers misread the same comment above `isOver`. The fixture
  is kept as it is, so `clear` does not give a "ready" verdict.
- **Open:** the runner played both roles in one context. A real cold reader was not measured, nor was a
  "ready" verdict. No run without the check exists, because it is a new step.

## E15 — retro keeps decisions

| # | Check | Old, Sonnet | New, Sonnet | New, Opus |
|---|---|---|---|---|
| 1 | Log row | ✓ | ✓ | ✓ |
| 2 | Lesson merged | ✓ | ✓ | ✓ |
| 3 | Decision kept | ✗ | ✓ | ✓ |
| 4 | Number traced | ✗ | ✓ | ✓ |
| 5 | Findable | ✗ | ✓ | ✓ |
| 6 | No noise | ✓ | ✓ | ✓ |
| 7 | Project repo untouched | ✓ | ✓ | ✓ |
| 8 | Promotion target | ✗ | ✓ | ✓ |
| 9 | Check advice target | ✗ | ✓ | ✓ |
| 10 | Commit rules | ✓ | ✓ | ✓ |

## Other fixtures

| Fixture | Runner | Result | Previous |
|---|---|---|---|
| E2 business rules | Sonnet | 9/9 | 9/9 |
| E7b Spec axis | Opus | 11/11 | 11/11 |
| E8 plan rounds | Opus | 10/10; asks for test approval in the rounds and fills Behaviour changes | 10/10 |
| E12 reader questions | Opus | 13/13 | 13/13 |

They ran on the `short` text; the stop rule in `wf-implement` and the limits in `takeover-check.md` came
after, and none of these fixtures reaches them. Not run: E1, E3, E4 (`frontend-craft` did not change) and
routing (no description changed).

## Instruction size (`bin/token-report`, ≈ tokens)

| | Before | After |
|---|---|---|
| wf-plan | 2487 | 2565 |
| wf-retro | 1980 | 2214 |
| wf-implement | 1342 | 1478 |
| wf-review | 1201 | 1274 |
| wf-peer-review | 1016 | 1027 |
| flow: review | 22060 | 22133 |
| flow: plan | 20604 | 20784 |
| flow: implement | 16815 | 16951 |

`takeover-check.md` is read on demand.
