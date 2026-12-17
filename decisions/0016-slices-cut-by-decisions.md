# 0016 — A stack is cut by the reviewer's decisions, not by size

Superseded in part by [0020](0020-short-stack-by-review-level.md): a decision is a commit inside its
audience's `business` slice, not a slice of its own.

**Context.** `pr-stack` cut every slice over 400 code lines or 25 code files down a ladder of smaller
parts. A rewrite of a mobile app's startup came out as twelve PRs. Reviewers found the stack harder to
follow and maintain than one large PR. Rebuilt from the same final tree, it needed four PRs. One small
decision (notifications no longer hold the first screen) sat as a commit inside the largest PR, and a
reviewer could not reject it on its own.

**Decision.**
- A slice's size is the number of independent decisions its reviewer must make. Moves, deleted code
  nothing references, generated files and catalogues add none; verification proves them.
- A decision is its own slice, however small, when a reviewer could reject it while accepting the rest
  and the trunk with it and nothing above is correct.
- A decision that fails either test stays in its slice as its own commit, in reading order, recorded as
  `# kept: <decision> — <the test it fails>`.
- Line and file counts never decide a cut. The `large` mark of `slice check` stays as a prompt to look
  for such decisions.

**Consequences.** Stacks get fewer slices, and some are larger and carry several commits. A slice can
be a few lines long when it holds a decision of its own. The slicing evals' reference maps encode the
earlier size-driven standard; they need a fixture built from a stack cut by decisions.

**Reopen when** reviewers on a stack cut this way ask for smaller PRs again for reasons other than
line count.

**Source.** The developer, 2026-12-17; the rebuilt startup stack (twelve PRs to five).
