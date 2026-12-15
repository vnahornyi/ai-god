# 0014 — Reviews ask reader questions; every review ends with a retro that keeps its lessons

**Context.** A stack of ten PRs passed our own review with approvals and no remarks. A colleague then left
about twenty justified comments on it: two words for one concept, a guard against an event that cannot
happen, an option where the owner of the behaviour should change, comments that restate or contradict the
code, and layers over raw data that hide who sets a value. The project rules already covered most of
them. `wf-peer-review` reported "nothing else" beyond defects, and the AI review guard cut naming and
structure points. Nothing kept such comments for the next task.

**Decision.**
- One list of questions with triggers, `wf-review` → `references/reader-questions.md`, serves planning,
  implementation and both reviews. The agent looks for the answer first and shows what it checked.
- The questions are reported apart from findings and carry no severity.
- `wf-retro` runs after every review, including someone else's PR, and writes verified rules to the
  project's `review-lessons` memory. A rule seen in two PRs is proposed for a lint rule, project rule or
  skill.

**Consequences.** Review reports get longer by one list, and each entry must meet a trigger. This is not
the generic smell checklist of `out-of-scope/fowler-smell-baseline-in-review.md`: no smell catalogue, and
no point without evidence. The retro still never edits a skill.

**Source.** The developer, 2026-12-15; fixture `E12-reader-questions`.
