# First task

Do this after the install in the [README](../README.md#install-on-a-new-machine) and `install.sh --check`, once the
runtime is restarted. It takes one small task from start to finish.

## 1. Choose a task

- The safest first run is a review of a change you already have: ask for a review of your diff, or of your PR. It loads
  `wf-review`, which reviews in a fresh session and changes nothing.
- To change code, ask for a plan first: name the task, or say "plan" with its ID. A plan is one file, written before any
  code.

## 2. What you will see

- **The plan.** One markdown file in the project's `.claude/plans/` folder, unless the project names another place. Its
  questions marked `[BLOCKING]` must be answered before the implementation starts.
- **The stop after staging.** The implementation stages the changed files and shows them with `git diff --cached`. It
  commits nothing until you approve the staged set.
- **The review.** It runs in a fresh session with no history of the change. It lists each finding with its `file:line`,
  and it fixes nothing until you decide which findings to fix.

## 3. What is yours to decide

- The answers to the plan's questions, which settle its business rules.
- The staged set: commit it yourself, or answer yes for that exact set.
- Which review findings to fix.
- Every push. Agents do not push; you run the push yourself.

If something does not match, see [troubleshooting](troubleshooting.md).
