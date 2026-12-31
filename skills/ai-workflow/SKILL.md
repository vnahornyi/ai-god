---
name: ai-workflow
description: Use first for every task request — plan, implement, fix, debug, review, PR walkthrough, ticket, worktree — to pick the one stage skill, the other skills and the capability class. A pure question that needs no tool use goes without it.
---

# AI workflow — router

Without this router a session loads whatever skill a description resembles, or none, and skips the
stage's discipline. Pick the stage, load everything its Load column names in one step, then the other skills whose trigger
matches (§2), and nothing else. Concrete models and runtime operations live in the runtime adapter (`AGENTS.md` → Runtime
adapter).

## 1. Stage → skill

| The developer asks | Load | Do not load |
|---|---|---|
| A plan, "plan TASK", a task too large or ambiguous to start | `wf-plan` and `engineering` | review skills, personal skills |
| Implement a plan, "do it", a direct small fix | `wf-implement` and `engineering` | planning, review skills |
| Stack a PR, or split an existing branch or PR into stacked PRs | `pr-stack` → The automated run (it plans, rebuilds and verifies; no plan file) | `wf-plan`, `wf-implement`, review skills |
| Why it crashes or fails, "debug", a crash, a failing or flaky test, slower or janky since a change — the cause is unknown | `wf-debug` and `engineering`; the fix it leads to is handed over through `wf-implement` Phase 2 | `wf-plan` |
| Review my diff / my PR | `wf-review` and `engineering` | planning, implementation, personal skills |
| Automatically, after every review: the developer has decided on the `wf-review` findings, has finished a `wf-peer-review`, or has triaged a colleague's comments on their PR | `wf-retro` | planning, implementation, personal skills |
| Go through someone else's PR | `wf-peer-review` and `engineering` (it reads `wf-review` → `references/ai-review-guard.md` directly) | `wf-review` itself; planning, implementation, personal skills |
| Look at review comments, "what do I answer", review threads or a bot's review on the developer's own PR | `wf-review` → `references/ai-review-guard.md` (and the Review page of a matching specialised skill) | planning, implementation, personal skills |
| How many hours, an estimate | a personal skill from the local overlay that structures an estimate, when one exists; it only adds up the developer's numbers. Otherwise no skill: estimates are the developer's. Point to the plan's §10 scope inputs, or offer `wf-plan` when there is no plan | every other `wf-*` skill |
| Create or describe a ticket | `wf-ticket` | implementation, review, personal skills |
| Anything a personal skill in the local overlay (`local/skills/`) describes — worklogs, timesheets | that skill, by its description | every `wf-*` skill |
| A pure question that needs no tool use | no stage skill; a specialised skill only when the question is in its area | every `wf-*` skill |
| Work on the ai-god repo itself (a skill, an adapter, the router) | the repo's root `AGENTS.md` and `docs/writing-for-agents.md`; `wf-implement` for the change | third-party skill-writing skills |

A request that spans stages runs them in order (plan → implement → review → retro), loading each
stage's skill when that stage starts.

## 2. Other skills

Load one only when the active stage skill or the files in scope trigger it:

| Trigger | Skill |
|---|---|
| Code in scope of any other request | `engineering` (with the stages of §1 it loads always) |
| A background run, parallel work in another checkout, or "worktree" / switching worktrees / opening one in VS Code | `worktree` |
| A change that ships as two or more PRs: planning one, a plan with a Slice map, splitting a branch or large PR into stacked PRs, or reviewing a stack | `pr-stack` |
| Any review output — `wf-review`, `wf-peer-review`, the runtime's review engine, or an AI reviewer's comments on a PR | `wf-review` → `references/ai-review-guard.md`: every finding or comment passes its gates before it reaches the developer |
| Project-specific skills | Whatever the project exposes (local overlay `projects/<project>/skills`, linked into the project) |

**Specialised skills** — a framework, a design tool, a platform, a field — are the developer's own, in the overlay.
When `local/skills/INDEX.md` exists (global instructions → Local overlay), read it and load every row whose trigger
matches the request or the files in scope, with the page its column names for this stage. No index or no match → go
on without one. A specialised skill adds to `engineering`; where they disagree, `engineering` → What wins.

## 3. Stage → capability class

| Stage | Class |
|---|---|
| Planning, contract or architecture decisions | FRONTIER_REASONING |
| Debugging — hypotheses and the root-cause call | FRONTIER_REASONING |
| Implementation from an agreed plan | STRONG_GENERAL |
| Independent review — severity and the fix decision for every finding | FRONTIER_REASONING |
| Fixing accepted findings, exactly as the review decided | STRONG_GENERAL |
| Ticket text, retro | STRONG_GENERAL |
| Mechanical steps, evidence collection, script output | FAST_ROUTINE or inline |

Implementation also has a **run mode** — `interactive` (the developer waits or iterates) or
`background` (independent, runs while the developer does other work) — chosen in the plan by
`wf-plan`; the runtime adapter → Run modes maps each to a model and says how a background run starts.

Escalation, de-escalation, review→fix routing and fallbacks: `references/model-policy.md`.

## 4. Plan lifecycle — the only place it is defined

- A direct, small request gets no plan file.
- A planned task gets exactly one plan file, written by `wf-plan` after planning. An epic gets one
  plan per task the developer asks to plan, never an epic overview.
- Where: `~/.ai-god/repo/local/plans/<project>/<TASK-ID>-<slug>.md`, in the overlay, which the public tree and the
  overlay both leave untracked. `<project>` is the directory name of the repository's main checkout. The same path
  works from every worktree and every runtime. Any other draft a skill keeps for the task goes to the same folder.
  Nothing deletes these files; the developer does.
- One task is one implementation segment. Correct the same plan in place after agreement; never a
  `-v2`, a handoff, a fixes plan, a state, segment, review or escalation file.
- Never delete a plan — the developer deletes plans themselves. After implementation, authorized
  verification and the developer's approval of the complete diff, run `wf-review`; the risk of the
  change sets its depth. The developer decides the findings; then `wf-retro` runs, before the fixes, and
  reads the plan's Business rules. Findings and fixes stay in the conversation; retro
  writes only project memory: `implementation-log`, `review-lessons` and `decisions`, and the overlay texts that a
  decision replaces (`wf-retro` → Decisions).
- Never stage or commit a plan.
- A background run takes every stage and decision above itself and ends with a PR: `wf-implement` →
  `references/background.md`.

## 5. Every change is traceable

Each line written must trace to the task, the plan, documentation, the design, or the developer's
approval in chat. What traces to none of them is not written: stop and ask. The same holds for a value: a limit, a
timeout, a size or a style with no named source is not written.

## 6. Moving context

- Continue from the task conversation, the plan if one exists, `git status` and the current diff.
  Do not re-verify facts the plan already verified.
- A context switch (new session, cold subagent, near a usage limit) carries one compact prompt: the
  exact next action, completed work, open decisions, source links, verification so far. No file.
- Recommend a new session only when it improves independence, capability or context quality.
  Independent review always runs cold. The developer steers with `stay`, `switch` or `auto`.
