# 0017 — The slicing eval also scores per unit, beside the line scores

**Context.** The eval weights pairwise precision and recall by changed lines. The slicing rule (0016)
says a slice's size is the number of decisions its reviewer makes, not its lines. On a real mobile-app
stack, the one decision the rule had to split was a small change of about seven lines. A map that joined
it into the next slice still scored 1.00 at two decimals. Counted per unit, the same join scores 0.97.

**Decision.**
- Each grade table adds two columns: precision and recall per unit. The line columns keep their values;
  a regression check on two fixtures showed the same numbers before and after.
- The pass rule reads the unit pair the same way as the line pair.
- Units are hunks. A decision inside one large new file is one unit, so the eval cannot split it: build
  the fixture from a base where that file already exists.

**Consequences.** A map that passed on the line scores can fail on the unit scores. Tables recorded before
this change have no unit columns; regrade them before comparing.

**Reopen when** a unit score contradicts what a reviewer would decide on a fixture.

**Source.** The developer, 2026-12-17.
