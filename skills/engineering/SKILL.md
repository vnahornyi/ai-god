---
name: engineering
description: Use together with the stage skill for every plan, implementation, fix, debugging or review of code, in any language; load it before the task's files are read.
---

# Engineering — what holds in every language

Without this skill the change is judged by the habits of one language and the file in front: a consumer nobody
opened, a second owner of one fact, a fix that covers only the case that was reported, a green test that never ran
the code.

## The primary bias

**The smallest change that solves it.** Establish what "solved" means first; then choose among the ways that do
solve it, at the narrowest layer that can.

- Between ways that are equally valid: fewest files, least contract change, lowest operational risk, easiest to
  revert. Not fewest lines.
- Keep the existing contracts unless the task asks to change them.
- No abstraction, option, fallback or retry that the task did not ask for. Duplication costs less than the wrong
  abstraction.
- A problem beside the task is named to the developer, not fixed.

## What wins when two texts disagree

The developer (chat, then `local/profile.md`), then the project (its rules, its memory, the idiom of the code around the change), then a
specialised skill, then this one. A rule here is the default where the project is silent.

## Before the first change

Read the nearest code that does the same kind of thing, find who uses what you are about to change, and find the
command that proves it works. What the repository states is read there, not remembered; the first time in a project,
answer the questions of `references/project-knowledge.md` that the task touches.

## Pages

**Read your stage's Always pages now, before the task's files**: a page not read is a check not made. The others when
the work has them.

| The work | Page |
|---|---|
| Deciding the shape of a change: a plan, or a fix whose narrow and durable forms differ | `references/problem-framing.md` |
| Changing something that others use; checking a change before it is handed over; saying what was verified | `references/change-safety.md` |
| Data, state, an API, a schema, storage, a migration, a job, an integration, a cache | `references/data-and-contracts.md` |
| Writing or reviewing tests, or believing what a run says | `references/testing.md` |
| Giving a unit its shape or changing it; reviewing one: **SOLID, mandatory** | `references/solid.md` |
| The first change in a project; where something learned is kept | `references/project-knowledge.md` |

| Stage | Always | Also, when the work has it |
|---|---|---|
| `wf-plan` | problem-framing, change-safety, solid | data-and-contracts, testing |
| `wf-implement` | change-safety, solid | data-and-contracts, testing, problem-framing |
| `wf-debug` | testing | data-and-contracts, solid |
| `wf-review`, `wf-peer-review` | problem-framing, solid | change-safety, data-and-contracts, testing |
