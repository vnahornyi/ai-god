# 0023 — `local/` belongs to the developer

**Context.** The overlay collects very different private things, some of them sensitive. An audit proposed
to split it up and to hold it to the rules of the public tree.

**Decision.** What lies in `local/` and how tidy it is are the developer's business. Core asks for two
things only: the overlay's origin is a private repository, and the files Core reads by name keep their
place (`profile.md`, `company/`, `style/`, `skills/`, `projects/<project>/`, `memory/<project>/`,
`claude/settings.json`, `public-denylist.txt`). Checks on what it holds report; they never block.

**Consequences.** `bin/push-ai-god` refuses to push `local/` when `gh` cannot confirm that its origin is
private, and only names key-like strings in its commits. The boundary is held on the public side:
`bin/check-public` blocks. No agent proposes to move, split or clean up the overlay.

**Source.** The developer, 2026-12-25.
