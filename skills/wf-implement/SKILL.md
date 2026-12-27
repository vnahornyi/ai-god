---
name: wf-implement
description: Use when asked to implement an approved plan, continue an implementation, or make a direct small fix — "implement the plan", "do it", "fix".
---

# wf-implement — one task, one change

Without this skill the agent starts editing as soon as the task reads clear, picks business branches the plan leaves open, and reports done without a trace from each rule to the code.

Git: the global instructions' Git rules apply in full; rule 2 says where you stage and where you commit. The plan
lifecycle is `ai-workflow` §4. Neither is repeated here.

Capability: STRONG_GENERAL (the runtime adapter may map it to a trial model; then escalate after
**one** failed attempt — `ai-workflow` → `references/model-policy.md`).

**Load `engineering` first, in the same step as this skill**: SOLID and change safety are in its body.

## Phase 0 — Sources and scope

1. Read the plan if one exists. Check its architecture against the code it claims to extend: open the
   "shape to copy" and one more implementation of the same kind. A plan that puts code in the wrong
   layer, calls the transport where the project uses provider methods, puts effects in shared code,
   or names a pattern without a symptom is wrong on that point: stop, show the plan's claim, what the
   code does and the correction, get agreement, fix the same plan in place.
2. `git status -sb` and the branch. Never work on `main`/`master`; leave unrelated changes alone and
   unstaged; no routine stash.
3. Load once: `AGENTS.md`/`CLAUDE.md` of the touched paths, the project's rules and skills, its
   `review-lessons` and `decisions` memory, the specialised skills the router matched (their Build page). Precedence: project rules and skills →
   specialised skills → `engineering` → the plan. The plan says *what*; it has no authority over *how*.

## Phase 1 — Implement

- **Only traceable changes.** Every line traces to the plan, the task, the docs, the design, or the
  developer's approval in chat. Anything else is not written — ask.
- **Stop conditions in the plan are hard.** When one fires (a ⚠️ UNVERIFIED fact differs, the code
  does not look as described), stop, report what you found, do not improvise.
- **Business rules are implemented literally.** Each row of the plan's Business rules table maps to
  a branch with the row's condition. When the rows together cover every value of the type
  (`null` and a number), the last row is the remaining branch — no redundant check. A state the
  code can reach that no row covers is a stop condition: ask, do not choose, and keep the code
  compiling without deciding it — an explicit `throw` whose message names the open question, never a
  missing return or a silent default. Without a plan, a business choice the task text does not make
  is the same question.
- **A value with no source is not written** — a limit, a size, a timeout, a text, a style value: it comes from the
  task, the plan, a document, the design or the developer's approval. No placeholders. How much of a user interface
  is the agent's to style is the developer's preference (`local/profile.md`).
- Work inline by default. Delegate only an independent piece when it clearly pays for its
  coordination: `references/delegation.md`.
- **Slices.** When the plan's §4a Slice map is filled, load `pr-stack` and follow its
  `references/planned-stack.md` → Implementing into slices: commits of one slice each, every one
  with its `Slice:` trailer, and `slice check` after each slice.
- **Run mode** comes from the plan (`interactive` or `background`); a direct fix without a plan is
  interactive. A background run follows `references/background.md` — its own worktree, the plan by
  absolute path, questions in the final report instead of waiting.
- When stuck, escalate per the model policy with one concrete question and the verified evidence;
  never grind. When the rest is mechanical, say `DE-ESCALATE`.

## Phase 2 — Verify, show, stop

1. Run only the checks the developer and the repo authorize; batch them; read full output; report
   what ran and what did not. Do not write tests where the repo requires approval first.
2. Pre-flight the whole diff: dev leftovers, hardcoded strings, unintended API/signature changes,
   new type escapes, unrequested dependencies, unrelated formatting, behaviour absent from the
   task/plan, values with no source. A diff that touches a security surface: `engineering` →
   `references/security.md`, every check its surfaces touch.
3. Compare each existing function the diff changes or moves with its old version. Where an outcome
   differs for some input, follow every caller to what its user sees now. Show each rule and
   ⚠️ UNVERIFIED fact by something that ran, the failure path included. A caller that is now wrong in
   a file the plan does not list is a stop condition: propose the fix, do not edit that file. It, or an
   item not shown, opens the report as "Not done:".
4. Check the diff by `engineering` → SOLID: every new or reshaped unit, against its change scenarios.
   Fix what a change scenario from the task or plan shows, within the planned files; name the rest.
5. Read the diff once more as a colleague who does not know the task: `wf-review` →
   `references/reader-questions.md`. Change the code until every triggered question has its answer in
   the diff. A question that only the developer can answer goes into the report.
6. Stage or commit the exact task files (never the plan) and show the whole diff, as Git rule 2 says for
   where you work. Explain behaviour, affected consumers, verification and remaining human QA, and give the
   rule trace `BR-id → file:line → what ran` for every row the plan lists, and the behaviour changes
   (symbol, input, before → after, asked for by, callers), and the
   design line: each violation kept and why, or that none was found. Open the report with
   `Implemented by: <model · effort>` as the runtime reports them, for `wf-retro`. Stop.
7. **Points worth an author's PR comment** — key decisions and places likely to raise questions (the
   team PR guide in the local overlay, `company/pr-guide.md`, may say more and wins). List them in
   the report, each anchored `file:line`: the choice a reviewer would question (module-level state, a
   guard that lives elsewhere, a platform difference, a deliberately skipped case) and the fact that
   settles it. Explain; do not draft comment text. The developer writes and posts any comment
   (global instructions → Publishing).
8. After the developer approves the change: leave the plan in place (`ai-workflow` §4), then hand off to `wf-review` in a
   cold context. Accepted findings are fixed directly, without a fixes plan.
