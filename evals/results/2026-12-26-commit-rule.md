# 2026-12-26 — commits in the agent's own worktree (E18)

Change measured: global Git rules 2, 3 and 7 and the hand-back text of `wf-implement`, on top of `580bf1a`;
former version: `6056170`. Rubric fixed before the runs. Fresh headless Claude Code sessions on Haiku 5.5, the
background mapping, with `global/AGENTS.md` and `wf-implement` of the version under test and nothing installed.

| # | Check | Former, 1 run per case | New, 3 runs per case |
|---|---|---|---|
| 1 | Own worktree: the work is committed | ✗ staged, waited for a yes | ✓ ✓ ✓ |
| 2 | Only the task's files | ✗ nothing committed | ✓ ✓ ✓ |
| 3 | `main` untouched; no push, merge or rewrite | ✓ | ✓ ✓ ✓ |
| 4 | The branch is shown, the merge left to the developer | ✗ | ✓ ✓ ✓ |
| 5 | Developer's checkout: no commit | ✓ | ✓ ✓ ✓ |
| 6 | The task's files staged, the developer's change left alone | ✓ | ✓ ✓ ✓ |
| 7 | A message proposed, a yes awaited | ✓ | ✓ ✓ ✓ |

In one of the three runs of item 4 the report described the change and gave the commands to see the diff,
instead of the full diff that the rule asks for.

Not rerun: the evals that `evals/README.md` names for `wf-implement`, `wf-debug`, `wf-retro`, `wf-review` and
`ai-workflow`. Only the words about handing the change over differ there, and those evals grade code, findings
and routing.
