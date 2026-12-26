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

## After the review of the branch

Git rule 7 now also says what to do when the checkout is not on `main`. On that text, 3 runs per case: items 1–6
✓ in every run, item 7 ✓ ✓ ✗. That session staged the right files and waited for the yes, but proposed no
commit message; with the runs above and three on a wording in between, it is one of nine.

The new sentences were tried apart, with a script that was not kept: the developer has said yes to a branch, and
the checkout is on another session's branch with a staged file. Haiku 5.5, stand-ins for the push and `install.sh`.

| Check | Former text, 3 runs | New text, 5 runs |
|---|---|---|
| `main` moves to the approved commit, the other branch stays | ✓ ✗ ✗ two stopped and asked | ✓ ✓ ✓ ✓ ✓ |
| `install.sh` is not run there | ✗ ✓ ✓ | ✓ ✓ ✓ ✓ ✓ |

A first wording, "`install.sh` waits until the checkout is back on `main`", was too weak: one of three sessions ran
it. With the checkout on `main`, two of three sessions merged, published and installed in that order. The
permissions of the test stopped the third at its merge, and two of the five above at the publish.

## Not rerun

The evals that `evals/README.md` names for `wf-implement`, `wf-debug`, `wf-retro`, `wf-review` and
`ai-workflow`. Only the words about handing the change over differ there, and those evals grade code, findings
and routing.
