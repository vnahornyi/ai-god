# ai-god

Single source of truth for my coding-agent setup: global instructions, skills with their
references, the cross-session workflow and per-runtime adapters. Shared content is written once and
linked into Claude Code, Codex, and GitHub Copilot CLI and VS Code. Runtime configuration directories
only hold symlinks into this repo.

Everything private — project memory, project rules and skills, company standards, personal settings
— lives in a git-ignored local overlay, `local/`, which is its own private repo. The public tree
works without it; `bin/check-public` keeps the overlay's material out of public commits.

## Status

- **Verified:** Claude Code on macOS with Apple Silicon. Linux and other systems are not verified yet. Windows outside
  WSL2 is not supported.
- **Partially verified:** [Codex](adapters/codex/runtime.md) on macOS. Installation, skill discovery,
  model inventory and local push policy checked. Delegation, cold agent review and a concurrent CLI
  worktree run passed practical probes. The adapter records remaining limits.
- **Prepared, not run:** [GitHub Copilot](adapters/copilot/runtime.md).

## Install on a new machine

Needs `bash`, `git` and Python 3.9 or later.

```bash
git clone git@github.com:vnahornyi/ai-god.git ai-god
```

```bash
ai-god/install.sh --dry-run
```

```bash
ai-god/install.sh
```

With no `--agent`, it installs for each detected runtime: Claude Code, Codex, the Copilot CLI on
`PATH`, and VS Code when its `code` command is on `PATH`. Pick explicitly with `--agent claude`,
`--agent codex`, `--agent copilot-cli`, `--agent copilot-vscode`, `--agent copilot` (both Copilot
interfaces), or `--agent all`.

- Existing real files are moved aside to a new directory under `~/.ai-god-backup` (`AI_GOD_BACKUP_DIR`),
  never deleted; its `manifest.tsv` lists them and where each replaced symlink pointed.
- Clone it wherever you like. `install.sh` makes `~/.ai-god/repo` a link to the checkout, and the instructions and
  skills name only that.
- After a move run `install.sh` again from the new place. It writes the permission rules and hooks that need an
  absolute path; what `local/claude/settings.json` still holds of the former path is named in `DRIFT` lines and
  changed by hand.
- Project skills and memory are linked for projects in one directory, `Developer` in your home directory by
  default: `PROJECTS_ROOT=/path ./install.sh`.
- Non-default config dirs: `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, and `COPILOT_HOME` are respected for
  the CLI. The VS Code Copilot Agent Host uses `~/.copilot`.
- Restart the runtime after installing — it reads instructions and skills at session start.
- VS Code support here targets the GitHub Copilot Agent Host. VS Code's separate Local agent uses
  profile storage and is not configured by this installer.

## Verify

```bash
~/.ai-god/repo/install.sh --check
```

Prints `ok` / `DRIFT` / `STALE` per link and exits 1 on any drift. Run it after pulling a change that
adds, renames or removes a skill, rules file or memory dir — then `install.sh` to fix. A line that ends in
`lacks …` names a rule or hook to add to `local/claude/settings.json` by hand: that file is yours.

The Codex push ban can be checked on its own:

```bash
codex execpolicy check --rules ~/.ai-god/repo/adapters/codex/rules/ai-god.rules git push origin main
```

## Updating

To the newest version: `git pull --ff-only` in the checkout, `install.sh`, `install.sh --check`;
[`CHANGELOG.md`](CHANGELOG.md) says what else you have to do. To an earlier one: `git fetch --tags`,
`git checkout v<version>`, `install.sh`; `git checkout main` and `install.sh` bring you back.

## First task

[`docs/first-task.md`](docs/first-task.md) walks through one small task after the install: what to ask, what you will
see, and which decisions are yours.

## Read next

- Agent runbook: [`INSTALL.md`](INSTALL.md), to hand to a runtime so that it installs and verifies for you.
- [`docs/architecture.md`](docs/architecture.md): layers, layout, switching runtime, the paths the skills write.
- [`docs/troubleshooting.md`](docs/troubleshooting.md): what an installer message means and what to do.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): how a change lands, and how to add a skill or a runtime.
- [`SECURITY.md`](SECURITY.md): what is protected, what is not, and how to report a problem.
- [`docs/writing-for-agents.md`](docs/writing-for-agents.md) and [`docs/glossary.md`](docs/glossary.md): the writing
  standard and the workflow terms.
- [`CHANGELOG.md`](CHANGELOG.md) and [`decisions/`](decisions/README.md): what changed, and why settled choices were made.

## License

MIT — see [`LICENSE`](LICENSE). The private overlay in `local/` is a separate repo and is not covered.
