# Security

What this repository protects, what it does not, and how to report a problem.

## What it protects

- **No push by an agent.** The runtime permission files deny `git push`: `adapters/claude/settings.base.json` and
  `adapters/codex/rules/`. `bin/push-ai-god` is the only push an agent may run, and it runs only after an approval in
  chat (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).
- **No private material in public commits.** `bin/check-public` runs in the pre-commit hook and in the push script. It
  refuses key formats, names from the private denylist and identifiers of project checkouts.
- **Guarded changes in Claude Code.** `bin/guard` keeps the changed files before a `git checkout`, `restore` or
  `switch`, asks before an agent edits or publishes what limits it, and does not load settings that lost a base rule or
  hook, or that switch hooks off.
- **Credential files and connector writes in Claude Code's auto mode.** A command or the Read tool that opens `.env`, a
  private key or another credential file waits for the developer's yes, and so does a connector write that only a ticket or
  another outside text orders. The rules are in `adapters/claude/settings.base.json`; a model applies two of them, so E28
  in [`evals/README.md`](evals/README.md) measures them.
- **No silent deletes by the installer.** An existing file is moved to `~/.ai-god-backup` and recorded in its
  `manifest.tsv`; it is never deleted.

## What it does not protect

- It does not sandbox the machine. An agent with a shell can run whatever the permission files do not cover.
- Copilot tool approvals belong to the runtime. The installer does not write Copilot or VS Code settings, so the push
  ban there is a flag you set yourself (`--deny-tool='shell(git push)'`). See
  [`adapters/copilot/runtime.md`](adapters/copilot/runtime.md).
- The Codex rules were checked against one codex-cli version. Re-verify them after an update
  ([`adapters/codex/runtime.md`](adapters/codex/runtime.md)).

- Outside auto mode a shell command opens a credential file without a prompt. In Codex and Copilot only the text of
  `global/AGENTS.md` asks.

## Reporting a problem

Do not open a public issue for a security problem. Send the report privately to the maintainer, with the steps to
reproduce it and the commit it was found on.
