# 0018 — A stack gets one review per axis, not one per slice

**Context.** The review skill starts cold reviewers per change. On a stack of five PRs of a mobile app,
the reviewers ran per PR, and each re-read the shared code, so the token cost grew with the number of PRs.
The developer asked for one review of the whole stack, and kept the axes apart: one reviewer checks the
spec, another the business logic.

**Decision.**
- A stacked change gets one main reviewer (business logic, bugs) and, when the spec axis applies, one spec
  reviewer. Each covers the whole stack: scope `<base>..<top>`, slices in order.
- Each finding names the slice it belongs to. The per-slice checks in `pr-stack/references/review.md` run
  inside those reviews.
- The takeover check reads the whole stack's top tree with one reader.

**Consequences.** Cost falls with the number of slices. A reviewer holds more code, so a slice may get less
depth than a reviewer of that slice alone would give. The evals of the review skill were not rerun: they
start subagents.

**Reopen when** a whole-stack review misses a per-slice defect that a per-slice review finds; cite the
fixture or the change.

**Source.** The developer, 2026-12-17.
