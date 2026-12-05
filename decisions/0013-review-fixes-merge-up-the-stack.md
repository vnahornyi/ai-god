# 0013 — Review fixes merge up the stack; a republish moves branches forward only

**Context.** After 0012 a fix to a published slice was handed over as `gh stack rebase --upstack`
and `gh stack push`: a history rewrite and a force push on every branch above the fix, both the
developer's to run by hand. GitHub's own guidance warns that the **Rebase stack** button on
github.com commits unsigned, as whoever clicked it. An audit against published review practice
(Google's small-CL guide, Meta's review-time work, GitHub's stacked-PR guide, commit-untangling
research) also found four gaps: one model drafted and checked its own slice grouping, a shared file
had to be split by hand, nothing read CI after publishing, and nothing measured how reviewers
received a stack.

**Decision.**
- `slice restack` merges each slice branch into the one above it in the clone that holds the stack,
  takes in commits already pushed to the PRs, verifies every tip, and moves nothing on a conflict or
  a failure. The developer reruns the same `slice publish`, which now pushes fast-forwards only and
  refuses any branch whose published commit the new one does not descend from. Nothing is forced.
- The map can split a file by hunk (`<path>#<hunks>`, numbered by `slice hunks`).
- A cold reviewer checks the Slice map against each slice's diff before the rebuild.
- `slice check` prints the code size without generated files with a `large` warning (400 lines or
  25 files — Google's guide calls ~100 lines usual and ~1000 too large; the SmartBear/Cisco study saw
  review yield fall past 200–400) and the CODEOWNERS owners per slice. Neither is an error.
- `slice status` (read-only) reports each PR's stack position and CI; the run ends with it.
- PR bodies carry a Review focus; the top body carries the map. A stack retro row goes to
  `stack-log.md`, and `wf-retro` reads it.
- The E9 rubric's item 3 conflicted with the first-consumer rule; the developer confirmed the rule
  (2026-12-05) and E9b carries the revised item. E9 stays as it was.

**Consequences.** Published stacks gain merge commits instead of rewritten ones; a squash merge into
the trunk hides them. A local slice branch may fall behind its published one; publish reports it.
The 400/25 thresholds are prompts, not limits, and should be revisited against `stack-log.md`.

**Source.** The developer, 2026-12-05 ("add all improvements" after the audit); GitHub, "Turn one
giant AI-generated pull request into a reviewable stack" (2026-08-04); Google eng-practices (small
CLs, CL descriptions, navigating a CL); Meta Engineering (2022-11-16); Atomizer (arXiv 2601.01233).
