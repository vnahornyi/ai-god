# 0028 — Core is engineering practice; what is narrow lives in the overlay

**Context.** Two thirds of the skill text was about one stack: React, Figma, on-device models, SEO. A developer of
another field installed them all, and plan and review read React pages for any task. Some of it retold documentation.

**Decision.** The public tree holds only practice that holds in any language and tool. A specialised skill is the
developer's own, in `local/skills/`, found through `local/skills/INDEX.md`. A rule of one developer (how much of a
user interface the agent styles, which browser opens a link) is in `local/profile.md`. `bin/lint-skills` fails when
Core names a framework, a UI library, a design tool, a tracker or a mobile platform. No public `optional/` directory.

**Consequences.** Removing public skills is a major version. The former texts stay at the tag `v1.1.0`. Fixtures that
measure a specialised skill stay public and take it with `ablation.py run --skills <dir>`. 0003 is now a preference of
the developer, not a rule of ai-god. Names that were public until now stay in
`evals/` and `bin/token-report`, which measure those skills.

**Source.** The developer, 2026-12-26.
