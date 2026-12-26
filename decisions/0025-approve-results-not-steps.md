# 0025 — The developer approves results, not steps

**Context.** 26% of the developer's messages in ai-god sessions were plain confirmations, so the ones that
mattered looked like all others. At the same time agents discarded changed files with git more than a hundred
times without a question, and an edit of a file that limits the agent went unseen.

**Decision.** This replaces the approval part of 0002; that agents never push stands.

| What the agent does | The developer's yes |
|---|---|
| commits in its own worktree | one, for the whole branch |
| changes the developer's checkout or `local/` | each staged set, as before |
| records a fact that a command has proved, or the developer's own decision, in memory | none; it is named in the report |
| discards changed files with git | none; `bin/guard` keeps a copy, and asks when it cannot |
| edits a file that limits it, or publishes such a change | each time, asked by `bin/guard` |
| pushes ai-god or `local/` | included in the yes above |

**Consequences.** Checks happen at the moment of use: the push script takes the leak gate of `main`, the hook
compares the limiting files with the published version. A trial that read shell commands for writes misread
9 of 270 calls and was dropped. `bin/guard` works in Claude Code only; elsewhere the text rules stand alone.

**Source.** The developer, 2026-12-25 and 2026-12-26; `global/AGENTS.md` → Git rules 2, 3 and 7;
`evals/results/2026-12-26-commit-rule.md`.
