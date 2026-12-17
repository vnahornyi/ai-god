# 0019 — The developer approves the decisions table before a stack is built

**Context.** `pr-stack` ran steps 1–6 without stopping. On a 23-slice stack the agent reused the cut
of the closed stack instead of applying the decisions rule, rejected the cold reviewer's findings with
"it adds slices", and cut one SDK boundary and one screen into many slices. The developer saw the cut
only after three builds and corrected it by hand: 23 → 38 → 9 slices (the boundary of the SDK, the
payment screen with its navigation and entry points, the checkout button, the cleanup).

**Decision.**
- The run stops once after the map and the independent check, with the decisions table: per slice the
  decisions, the two tests, `# kept`, what merged, the count. It builds only after approval.
- Decisions are judged at the business boundary (one SDK or service with its workarounds; one screen
  with its states, motion and entry points). The cut starts from the final tree, not from a closed
  stack. "It adds slices" never rejects a finding.
- The final stop stays one command, `slice publish`.

**Consequences.** Two stops per stack instead of one; a wrong grouping costs a table review, not
builds. A retro after a stack records the cut the developer changed.

**Reopen when** the table is approved unchanged on five stacks in a row.

**Source.** The developer, 2026-12-17; a 23-slice stack of a mobile payment feature.
