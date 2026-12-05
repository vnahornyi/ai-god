# 0012 — Stacks are built by the slicer from slice-tagged commits; the developer publishes

**Context.** Large changes were shipped as hand-made chains of PRs. One such chain of six PRs broke in
two places: a branch had been cut from an old parent commit, so fixes made lower down were missing at
the tip and review triage went wrong both ways. GitHub now has native stacked PRs (`gh stack`), and
its official agent skill lets an agent push, submit and rebase on its own, and builds layers by
committing on stacked branches while working, which means rebasing upstack after every lower fix.

**Decision.**
- Slices are designed in the plan (§4a Slice map) and every commit carries one `Slice:` trailer.
  Implementation happens on one branch, so nothing is rebased while working.
- A deterministic script, `pr-stack/scripts/slice`, builds the stack in a temporary worktree,
  verifies every slice alone and checks the top tree equals the work branch. It creates local
  branches only and never overwrites one.
- Every slice is merge-safe alone. Removals go only in the top cleanup slices, and a removal across
  a client/server boundary waits for a later task.
- `gh stack` commands that push, rewrite history or open a terminal UI are the developer's and are
  denied in the runtimes that have a permission layer. The official skill is not installed.
- Stacking an existing PR is one automated run that ends in one command for the developer,
  `slice publish`: fetch, push, draft PRs with their texts, `gh stack link`, API check. The developer
  chose this over an AI-push exception to Git rule 1 (2026-12-04); the agent is denied the command.

**Consequences.** One extra trailer per commit. A slicing mistake shows up as a failed build that
names the slice, not as a broken trunk. Branches are created by cherry-picking approved commits, so
the stack's commits are new objects with the same content. After publishing, fixes go to the
owning slice branch, and the developer runs the upstack rebase.

**Source.** The developer, 2026-12-04; `gh stack` docs and github/gh-stack `skills/gh-stack`.
