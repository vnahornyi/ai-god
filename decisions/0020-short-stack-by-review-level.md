# 0020 — A stack is split by who must review it

**Context.** Cut by decisions (0016), stacks still reached nine PRs. Every PR is a branch to restack and
a review to repeat after a fix below it, and a stack of that length was harder to maintain than one
large PR. The team's AI reviewer ran on every PR of every stack. The team agreed that the split
should show what a human must review — the data flow: where it comes from, what is taken, why, and
where it is used — who reviews it, and what the checks and the AI reviewer cover. A merged half of a
feature blocks the release, and the project has no feature flags, so a feature merges whole.

**Decision.**
- One PR is the default. A stack only when the change has a part only the agent needs to check
  beside its business change, or business for more than one reviewer audience.
- Kinds, bottom to top: `refactor` (agent) → `business` (human), one slice per decision unit (the data that changes and
  every consumer moving with it; a unit touching two audiences is cut by audience), the shared one lowest → `tests` (agent, only where the project layer allows) → `cleanup` (agent). The project
  layer names the audiences; a platform's reviewer reads its own slice and the shared data-flow rows
  that affect it.
- The shape sets the count. Four or five is usual; no number is a reason to join or split slices.
  More than five is a signal `slice check` prints, never an error.
- Unification (how a screen is opened, where providers live) is `refactor` even when it changes an
  analytics name or a log scope; its body lists each as a was → now row.
- Each decision inside a `business` slice is its own commit with its own Data flow table. A heavy
  `business` slice is accepted: it is the one a human must read. The author checks every row while
  the stack is a draft; the audience's reviewer approves the tables.
- Only `refactor` merges early; the rest merges once the whole stack is approved.
- Every PR body opens with a roadmap of the whole stack: kind, audience and review level per PR.
- After a review fix, `slice restack` reports which slices' own diffs changed; only those are reviewed
  again.
- Tests stay with their code by default; the `tests` slice is a project exception for tests nobody
  reads in review (snapshots, screenshots).

**Consequences.** 0016's two tests no longer make a decision its own slice: a decision is a commit. A
change finished before slicing never needs to be split into new tasks. `slice rebuild` takes several
commits per slice from repeated map headers. The slicing evals' reference maps predate this shape; a
fixture cut by it is needed before they grade it. Dead code a change leaves behind moves to
`cleanup`.

**Reopen when** reviewers ask for a `business` slice to be split for a reason other than its audience,
or stacks of this shape are still reported as hard to maintain.

**Source.** The developer, after a team meeting, 2026-12-17.
