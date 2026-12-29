# 0030 — One address for the checkout

Superseded in part by [0033](0033-settings-name-the-one-address.md): settings, hooks and the Codex push rule name the
address too.

**Context.** Instructions, skills and rules named the path of the author's clone. A model reads them as they are, so
for anybody with the clone elsewhere the memory, the profile and the project rules were silently not found.

**Decision.** `install.sh` makes `~/.ai-god/repo` a link to the checkout, and every text names only that.
`bin/lint-skills` fails on a `~/Developer` path in instructions, skills, adapters, README or INSTALL. Scripts find
themselves; files written for one machine (hooks, the Codex push rule) keep the real path.

**Consequences.** No text is generated per machine and the installed files stay links. After a move, `install.sh` is
run again. Project skills and Claude memory are still linked for one directory of projects (`PROJECTS_ROOT`).

**Source.** The developer, 2026-12-26.
