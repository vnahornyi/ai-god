---
name: wf-retro
description: Use after every review, without being asked — once the developer has decided on the findings of their own task (before the fixes), has finished reviewing someone else's PR, or has triaged a colleague's comments on their PR.
---

# wf-retro — what the review says about the model, the skills and the plan

Without this skill the lesson of a review stays in the PR, and the same comment comes back on the next one.

| Review that just ended | Steps |
|---|---|
| `wf-review` of the developer's own task | 1, 2, 3, 4 |
| A colleague's comments on the developer's PR, triaged | 1, 3, 4; step 2 adds to the task's row when it exists |
| A P0–P2 defect of an already reviewed task, found later by a person, a bot or production and confirmed in the code | 1, 3, 4; step 2 adds it to "Found after review" in the task's row |
| `wf-peer-review` of someone else's PR | 3 and its promotion advice from 4: no implementer to judge, no log row |

A review with no findings still gets its retro: one line saying that there is no new lesson.

Capability: STRONG_GENERAL. Runs in the orchestrating session, not the implementing context, once the
developer has accepted or rejected the points — for their own task, before the fixes.

Git: the global instructions' Git rules apply in full. What this skill writes to memory is a judgement, not a
proved fact, so it is staged in the local overlay repo and waits for the developer's yes (Git rule 7).

## Inputs — all from the conversation

- **Review points:** findings, reader questions and human comments, with the developer's decision on
  each. A colleague's comment is verified first (`wf-review` → `references/review-contract.md` →
  Judging someone else's claim).
- **Implementer:** the `Implemented by` line of the implementation report (model and effort as the
  runtime reported them). Missing → ask the developer once; never guess.
- **Plan:** whether the task had one; read its Business rules and stop conditions from the plan file
  (the developer deletes plans, so it is normally still there). Gone → ask once for the relevant rows.
- **Findings:** each accepted finding with severity (P0–P3) and kind. Rejected findings are counted,
  not attributed.
- **Fix rounds and escalations** during implementation (`ai-workflow` → model policy).

## Step 1 — Attribute each accepted finding

| Cause | Test | Points to |
|---|---|---|
| `model` | A rule the implementer had loaded (skill, project rule, plan row) says what to do, and the code does otherwise | The implementer's model mapping |
| `skill` | No rule covers it, or the rule as written is ambiguous, contradicts another, or produces this code when followed literally | The skill file and section |
| `plan` | The plan left the decision open, or decided it wrong | `wf-plan` / the planning session |
| `spec` | The ticket or docs miss or contradict the requirement | The product owner |
| `check` | A mechanical violation that a lint rule, type, test or hook in the project could catch | The project's checks |

Test `check` first: a mechanical finding is `check` even when a rule text also covers it, because
a check stops it under every model and skill. Between `model` and `skill`, quote the rule line and
ask: *would a careful reader of exactly this text write the code under review?* Yes → `skill`. No →
`model`. An escalation after a failed meaningful attempt counts as one `model` signal.

## Step 2 — Log one row

Append to `memory/<project>/implementation-log.md` in the local overlay (global instructions →
Local overlay; create it from the template below when
missing; `<project>` is the directory name of the repository's main checkout). One row per task, in English: a later review, PR or
slice of the task updates its row.

```markdown
---
name: implementation-log
description: One row per implemented task — implementer model, review findings by cause, verdict; read by wf-retro for model and skill advice
metadata:
  type: project
---

| Date | Task | Implementer | Plan | Dev est. h | Actual h | P0–P2 model | P0–P2 skill | P0–P2 plan | P0–P2 spec | P0–P2 check | P3 | Rejected | Escalations | Review: tier · rounds · tokens | Found after review (P0–P2) | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
```

`Dev est. h` is the developer's own estimate, and `Actual h` the developer's figure;
write `—` when either is unknown — never estimate them here. `Review` takes the tier from `risk-tier`,
the rounds (`wf-review` → Fixes and re-review) and the reviewers' tokens as the runtime reported them, or
`—`. `Found after review` starts at 0. A log without these two columns gets them with the next row, and its
old rows get `—`. `Note` names the skill section or rule
behind each `skill` finding.

## Step 3 — Record the lessons

First read `MEMORY.md`: an index line whose `until` has come goes, with its record.

Write to `memory/<project>/review-lessons.md` (create it from the template below; add its line to
`MEMORY.md`). The planner, the implementer and the reviewer read this file through `wf-review` →
`references/reader-questions.md`, so a line here changes the next task.

A point becomes a lesson when all three hold:

- the developer accepted it, or the code or a document proves it. An unverified claim is not a lesson;
- it applies beyond this PR: it can be worded as a rule with "applies when";
- no project rule file or lint rule already says it. When one does, the lesson is that the rule was
  missed: name the rule, do not restate it.

One row per rule. The same rule again → add the task and PR to `Seen` and sharpen the wording; never a second
row. A lesson that a later decision contradicts is corrected or removed.

```markdown
---
name: review-lessons
description: Rules learned from code reviews of this project, each with the evidence; read before planning, implementing or reviewing
metadata:
  type: feedback
---

| Rule | Applies when | Why (what went wrong) | Evidence | Seen |
|---|---|---|---|---|
```

`Seen` lists date, task and PR. Two or more tasks in `Seen` → advise promotion in Step 4 (the slices of a stack and the
later reviews of a task are one task): to the overlay's
`projects/<project>/rules.md`, or to the skill section it belongs to; after promotion the row is replaced
by a pointer.

### Decisions

For the developer's own task, also keep why the code is as it is. Write to
`memory/<project>/decisions.md` (same frontmatter, `type: project`; add its line to `MEMORY.md`), one row
per decision that a later reader would question or undo. The source is the plan's §3 and what the
developer said. A choice with no real alternative, such as using the component every screen uses, is not
a decision.

```markdown
| Date, task | Decision | Where (file, symbol) | Why, with the source of each number | Rejected, and why | Look again when |
|---|---|---|---|---|---|
```

A decision that replaces an old one updates that row, and the rules, skills and records of the overlay that it replaces
change with it (global instructions → Project memory). The memory never stands in for the code: a reason
the next reader of a line needs is also a comment at that line.

## Step 4 — Advise

Per task, always: one line per cause that occurred, with the concrete next action.

Across the **window** — the last five tasks in this log whose main implementer is of the same model family (its name
without the version), whatever the version and effort, by the date in their row, which an update does not change; five is the developer's rule from 2026-10-14:

| Condition in the window | Advice |
|---|---|
| Two or more tasks with an accepted P0–P2 `model` finding | Move implementation to a stronger mapping. Use the model policy's "Why switch" block and name the alternatives listed in the runtime adapter → Model mapping |
| The same skill section behind `skill` findings in two or more tasks | Change that skill: quote the rule, propose wording with "applies when / does not apply when", add or extend an `evals/` fixture, rerun the evals before staging |
| Five tasks and no accepted P0–P2 `model` finding | A cheaper mapping may be trialled: name it, run `evals/` on it first |
| Fewer than five tasks | Per-task advice only; say "window <family> n/5" |

When the task shipped as a stack, also read the last five rows of `memory/<project>/stack-log.md`
(written by `pr-stack` → Stack retro):

| Condition in those rows | Advice |
|---|---|
| Reviewers asked to join or split slices in two or more stacks | Change `pr-stack` §1 (worth a review alone, one sentence), with an E9-style fixture from the asked change |
| A `large` slice waited longest for its first review in two or more stacks | Tighten the `large` answer in the stack table: the split it needs, not why it is fine |
| Hours to first review grow with the number of slices | Fewer, larger slices: say so in the next Slice map |

A `plan` finding is advice for the next `wf-plan`, whatever the count. A `spec` finding is a question
for the product owner, not a model or skill signal. A `check` finding, whatever the count, is advice
for a check the agent runs itself before staging: read the project's lint, type and test configuration
first, then name the command and the line for the overlay's `projects/<project>/rules.md`.

A lesson seen a second time that a script or a lint rule could catch is advice for that check, not for
more text. A defect found after review whose cause is `skill` is advice for the smallest `evals/` fixture
that repeats the miss: it must fail on the current text first, and the text changes only if the result
improves. When five rows have the `Review` column, compare the tiers: defects found after review, rounds
and tokens.

**This retro writes to and advises on the local overlay and the skills only.** The project repo's rules,
documents, lint and CI are outside its scope unless the developer names them. Skill-change advice follows `docs/writing-for-agents.md` in the ai-god repo.

## Output

To the developer, in the session language (global instructions → Language), short:

```
Implementer: <model · effort>   Window: <family> n/5
Findings: model a · skill b · plan c · spec d · check g · P3 e · rejected f
Lessons: <new, or seen again, one line each — or "none">
Decisions: <recorded, one line each — or "none">
Advice: <one line per action, with the file or mapping named>
```

After a peer review the first two lines are left out. Then the staged memory changes. Never edit a skill of ai-god, an adapter, the plan or code from here (a project's
rules and skills in the overlay change only as a decision replaces them), and never switch the model — the developer decides, and skill changes go through the normal flow with evals.
