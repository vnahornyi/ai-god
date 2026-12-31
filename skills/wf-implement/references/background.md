# Background run — from plan to pull request without blocking the developer

A task the developer hands over "in the background" (a plan with `Run mode: background`, or their word for this
task) is taken from planning to a pull request without stopping for them. They push the finished branch and review
the final PR; everything between is the orchestrating session's work. How to start an implementer and which model
runs it: runtime adapter → Run modes. The rules below hold in every runtime.

## The whole flow

The orchestrating session runs each step itself and asks nothing in between:

1. **Plan** (`wf-plan`) when the task has none. Its question round and approval are answered from the sources.
2. **Implement** (`wf-implement`) in the run's worktree and commit each finished step there.
3. **Review** (`wf-review`): every review the risk tier requires, in cold contexts. The session takes the developer's
   decision on each finding and Reader question, fixes, and re-reviews by `wf-review` → Fixes and re-review.
4. **Retro** (`wf-retro`). Its memory records are staged; their yes is asked in the final report and holds nothing up.
5. **Hand over** the final branch and ask for the push.
6. **Open the PR** once the developer has pushed: the session writes the title and description and creates it
   without showing the text first.

## Open points

Nothing on the way waits for the developer: not a stop condition, an undecided business state, a failed attempt or a
third review round that still ends with a finding.

- Settle it from the task, the documents, the project memory and the existing behaviour, and correct the plan.
- When they support no answer, take the narrowest option that is easy to reverse.
- A failed attempt or a trial implementer that stops: escalate by the model policy and continue.
- Every such choice, assumption and open finding goes into the PR description under **To confirm**, with its
  `file:line` and what would change the answer.

What the global instructions reserve for the developer stays theirs: the push, comments and replies, connector
writes, credential files, rewriting history and deleting. A step that needs one is left out, the rest is finished,
and the PR names it.

## Isolation

- **Own working tree.** A separate worktree on its own branch cut from the base the developer names
  when asked, never the developer's checkout — two writers in one tree corrupt each other's diffs and
  staging. Create and prepare it with the `worktree` skill (`wt new <branch> --from <base> --no-open`; `wt setup` inside a
  worktree the runtime created) before the first verification command.
- **The plan travels by absolute path.** Plans live in the overlay (`ai-workflow` → §4), not in the worktree, so
  every worktree reaches them by the same path. Name the plan's absolute path in the start prompt.
- **Hands off the plan's files.** §2 and the steps list every file the run touches; the developer
  does not edit those files meanwhile. Needing a file outside that list is a stop condition.
- **No shared devices or servers.** A background run verifies with commands — typecheck, lint,
  tests — and leaves simulators, devices, dev servers and the browser to the developer. Work that
  needs them is interactive by definition.

## The implementer's part

A spawned implementer covers step 2 only.

- It follows `wf-implement` in full: stop conditions, business rules, verification, the report.
- It never waits on a question and never escalates on its own. A stop condition, an undecided state or a failed
  meaningful attempt (one under a trial mapping) ends its run with the question or the evidence in the report; the
  orchestrating session settles it by Open points and continues.
- It never commits. The orchestrating session reads the diff and commits in that worktree.
- It reports once, at the end. The developer gets no progress chatter.

## Handing back

1. Show what the branch holds, the verification and the review result, what **To confirm** will say, and the push
   command. This is the run's one stop.
2. After the push, create the PR against the base branch and give its link. Merging it is the developer's.
3. The worktree is removed on the developer's yes, and the plan stays (`ai-workflow` §4).
