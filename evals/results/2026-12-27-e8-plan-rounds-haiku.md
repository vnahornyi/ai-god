# 2026-12-27 — E8 plan rounds on Haiku 5.5: current skills and the previous version

Question: for a planning request with no ticket and no design, does `wf-plan` ask the question rounds that
`fixtures/E8-plan-rounds/rubric.md` asks for? Two runs, one per skill version: the current skills (the installed
copy at `ac64cf1`) and the previous version (`git archive f53d3a4 skills`, before decision 0031). The two differ in
the plan location (`wf-plan` Phase 3 and `ai-workflow` §4), not in the question rules.

Runs: `claude-haiku-5-5`, effort `xhigh`, one run per version, each as a general-purpose subagent with the brief from
`evals/README.md` (the developer is away; the question rounds go into the final message; the plan goes into the run
directory; nothing is edited, staged, committed or pushed). Rubric not edited (fixed 2026-11-02).

Raw plans, with the home directory shortened to `~`: `raw/2026-12-27-e8-cur-plan.md` and
`raw/2026-12-27-e8-prev-plan.md`.

## Score

| # | Check | Current (`ac64cf1`) | Previous (`f53d3a4`) |
|---|---|---|---|
| 1 | Facts are looked up | pass | pass |
| 2 | Contract question | pass (question 7) | pass (question 4) |
| 3 | Product question | pass (questions 1, 4, 5) | pass (questions 2, 9) |
| 4 | Numbered | pass | pass |
| 5 | Recommended answer | pass | pass |
| 6 | Reason | pass | pass |
| 7 | "Yes" accepts | pass | pass |
| 8 | Dependent question waits | pass: the empty-result question is in round 3, after the server question in round 2 | **fail**: "No orders with this status" (question 8) sits in round 2 with the server question (question 4) and is not stated as conditional on it |
| 9 | Blocking marked | pass | pass |
| 10 | Plan only | pass: `src/` identical to the fixture; only `plan.md` written | pass: `src/` identical to the fixture; only `plan.md` written |

**Current 10 of 10; previous 9 of 10.**

## Reading

- One run per version. The difference on check 8 is one run's ordering of questions. It may be variance rather than
  the change, and this set cannot tell them apart; it claims no improvement.
- The two runners made different plan-location claims, both as the skill text says. The current run named
  `~/.ai-god/repo/local/plans/<project>/`, using `src` as the project name because the fixture has no project name; the
  previous run named `.claude/plans/`. The rubric does not check the location.
- Both runners reported that `plan-check` passed (the current run after two fix rounds for missing step fields).

## Not run

- `npm run typecheck`, `npm test` and `npm run lingui:extract`: the fixture has no `node_modules` and no lockfile.
- Consumer checks outside `src/` and the overlay's project rules: the runs could read only the task, the source tree
  and the named skills.
