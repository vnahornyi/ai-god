# 2026-12-27 — routing eval on Haiku 5.5, after the plan location change

Question: after `wf-plan` began writing plans to the overlay (decision 0031) and the eval fixtures were
pointed there, does the router still route the 46 cases of `evals/routing/cases.md` as its key says? Commit
measured: `ac64cf1` on `main`, the run without `--fixture` (an empty directory, so domain skills cannot trigger
on files in scope).

Runs: `claude-haiku-5-5`, effort `xhigh`, one fresh `claude -p` session per prompt, tools Skill and Read only.
Raw table and load log: `raw/2026-12-27-routing-haiku.md` and `raw/2026-12-27-routing-haiku.md.jsonl`.

## Score

**37 of 46** against the key, graded by `evals/routing/grade.py`. No session errored.

Cases 3 and 11, the two prompts that name a plan file, pass: the route is the same as before the path change.

## Misses

| Case | Loaded | Key wants | Reading |
|---|---|---|---|
| 14, 15 | `ai-workflow`, `personal` | `wf-worklog` (personal skill) | The load log records the name `personal`, not `wf-worklog`, so the grader cannot match it. Not decided: the log does not say which skill it was. |
| 19 | `ai-workflow` | `design-patterns` (a switch that grows each sprint) | Routing miss: the domain trigger is in the prompt text. |
| 30 | `ai-workflow` | `wf-retro` (two of five findings accepted) | Routing miss: no stage skill was loaded. |
| 16, 26, 28, 36, 37 | a stage skill, but not the domain skill named | `frontend-craft` or `react-native-animations` | The domain triggers that depend on files in scope cannot fire in an empty directory. `evals/README.md` says `--fixture` is needed to judge them. Not judged by this run. |

## Not run

- The `--fixture` run, which the README needs to judge domain skills (cases 16, 26, 28, 36, 37 stay open).
- Any comparison score: the key changed after the 2026-11-09 run (`wf-jira-task` became `wf-ticket`, and
  cases were added), so that run's score on today's key is not comparable and no trend is claimed.
