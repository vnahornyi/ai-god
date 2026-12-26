# 0029 — Evals run on the cheapest class only

**Context.** Stage 5 planned runs on the two stronger classes beside the small model. They cost many times more, and
what a small model does with an instruction was the question worth answering.

**Decision.** Evals run their implementers and runners on FAST_ROUTINE only. No run on a costlier class is planned,
owed or proposed.

**Consequences.** An instruction is written until the small model follows it; how stronger models use it is not
measured. Earlier results with stronger classes stay as records.

**Source.** The developer, 2026-12-26.
