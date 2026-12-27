# Contributing

Changes to this repository: skills, adapters, the installer, checks and docs. The rules a session working in this
repo follows are in [`AGENTS.md`](AGENTS.md); the instructions every session gets are in
[`global/AGENTS.md`](global/AGENTS.md). This page says how a change lands.

## Before you hand a change over

- Run `tests/all.sh`: the syntax checks, `bin/lint-skills`, `bin/check-public`, and every self-test and scenario. The
  pre-commit hook runs the two gates.
- A change that a user of this repo notices gets an entry in [`CHANGELOG.md`](CHANGELOG.md) under `## Unreleased`:
  what changed, for whom, and what to do.
- A change to a skill cites the failure it fixes or the eval it moves; the evals and their rules are in
  [`evals/README.md`](evals/README.md). A rubric is never edited to fit a result.
- A settled choice that a newcomer would undo is recorded in [`decisions/`](decisions/README.md); a change that
  replaces one names it.
- Private material stays in `local/`, which is a separate private repository. `bin/check-public` refuses key
  formats, names from the private denylist and identifiers of project checkouts.

## Agent changes

**An agent changes this repo** on a branch in its own worktree, because the checkout acts in every running
session. Once the developer approves the branch in chat, it merges the branch, publishes `main` with
`bin/push-ai-god` and runs `install.sh` (`global/AGENTS.md` → Git rule 7). This exception covers this repo and its
`local/` overlay only; in every other repo merging and pushing stay the developer's.

`git push` itself stays blocked for agents everywhere, including here. The script takes no arguments,
runs `bin/check-public` on the public commits and pushes only `main` to `origin` in each of the two repos;
what is not committed on `main` stays. It refuses on a leak, when the leak gate in the checkout is not the
one of `main`, when `origin/main` has diverged or when `gh` cannot confirm that every address `local/` is
pushed to is a private repository. In Claude Code the developer is also asked when the push changes what
limits the agent.

## Adding a skill, memory or project rules

- New skill → `skills/<name>/SKILL.md`, then `install.sh` (Codex and Copilot use per-skill links).
- New project memory → `local/memory/<project>/MEMORY.md`, then `install.sh`.
- Project rules or skills → `local/projects/<project>/rules.md`, `local/projects/<project>/skills/<name>/`,
  plus `local/projects/<project>/checkout` with the checkout path, then `install.sh`. `<project>` is
  the directory name of the project's checkout. Add the project's names and ticket prefix to
  `local/public-denylist.txt`.
- `~/.claude/settings.json` is `local/claude/settings.json`: the desktop app and plugin installs write
  into it, so a diff there is expected in the overlay repo. Public policy changes go to
  `adapters/claude/settings.base.json` and are copied into the local file.
- Rename or delete a skill → `install.sh` prunes dangling runtime links.

## Adding a runtime

When a new agent runtime appears, the skills do not change. Add:

1. `adapters/<runtime>/runtime.md` from `adapters/_template/runtime.md`, every section filled from the
   runtime's real tools and `--help`, with the verification date.
2. Its push restriction and sanctioned-script allowance in the runtime's native permission format
   under `adapters/<runtime>/`. If the runtime cannot enforce these rules, document that limitation
   in its adapter and preserve the approval prompts.
3. An `install_<runtime>` function in `install.sh` linking `global/AGENTS.md` (or the runtime's instruction
   file), each skill, and the adapter as `ai-god-runtime.md`; link a permission file when the runtime
   has one, and add the runtime to `--agent` and auto-detection.
4. A row in the Layout table above and in `global/AGENTS.md` → "Runtime adapter".
5. The acceptance run: verify a cold implementation can continue from the single task plan, then run an independent review from a self-contained prompt with no implementation history.
