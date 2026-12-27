# 0031 — Plans and drafts live in the overlay, not in a project repository

**Context.** `wf-plan` wrote each plan to `.claude/plans/` in the project repository, git-ignored there. A project could
name another folder (a monorepo: `app/.claude/plans/`). The name is Claude Code's, but the same workflow runs in Codex and
Copilot, and a plan is read by absolute path from every worktree and runtime. A plan holds task text that belongs to the
developer, not to a project's tree.

**Decision.** A plan, and any other draft a skill keeps for a task, is written to `local/plans/<project>/` in the
overlay, where `<project>` is the directory name of the repository's main checkout. The overlay and the public tree
leave the folder untracked; nothing deletes it, the developer does. A project's rules and planning skill do not move it.

**Consequences.**
- One absolute path works for every runtime and worktree; a background run and `wt setup` need no copy.
- The public tree has no plan folder, and no plan text reaches it.
- Plans already under `.claude/plans/` stay where they are; no skill reads them after this change.
- A project's planning skill names no folder of its own.

**Rejected.** Keeping `.claude/plans/` in each project: it names one runtime's folder and differs by project. A plans
folder in the public tree: its text is private task material.

**Source.** The developer's decision in chat, 2026-12-27. Changed with it: `ai-workflow` → §4, `wf-plan`, `worktree`,
`wf-implement` → background run, the Claude adapter's run prompt.
