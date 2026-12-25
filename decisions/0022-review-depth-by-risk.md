# 0022 — The risk of the changed paths sets the depth of a review

**Context.** Every change with acceptance criteria got two cold reviewers, whatever it touched. On a
61-file change one reviewer cost 161–372 thousand tokens. A tool PR went through three rounds of 8, 4 and 4
points: the second found the class of defect that the first fix had closed in one place only, and part of
the third was in code that a fix had added. Large teams vary the depth by risk and limit the rounds
(Cloudflare, "Orchestrating AI Code Review at scale"; Anthropic, "How the Claude Code team does code
review").

**Decision.**
- `risk-tier` computes the tier from paths and the project's list: two reviewers for `high`, one for
  `medium`, none for `low`. The agent never lowers it; the developer can name any tier.
- Line counts do not set the tier: no threshold has been measured here.
- A fix closes the class of the defect; the re-review reads the fixes only; after three rounds the
  developer decides.
- The retro logs the tier, rounds, tokens and the defects found after our review.

**Consequences.** Of the developer's last 32 merged feature PRs, 13 are `medium` and 19 `high`, so most
changes keep both reviewers. A wrong list hides a risk until the log shows a miss. Rejected: several
independent reviews of one diff, because of the cost; merging without a human, because nothing here
measures how often that would be wrong.

**Reopen when** a `medium` change has a P0–P2 found after review that the Spec reviewer would own, or five
logged tasks show no saving.

**Source.** The developer, 2026-12-25; `evals/results/2026-12-25-review-by-risk.md`.
