# Troubleshooting

Find the line that `install.sh` or `install.sh --check` printed, then the action beside it. The check exits 1 on any
`DRIFT` or `STALE` line.

## Installer messages

| Message | What it means | What to do |
|---|---|---|
| `DRIFT … (now: real file)` | A file sits where a link should be | `install.sh` moves the file to the backup and links |
| `DRIFT … (now: missing)` | A link is gone | `install.sh` |
| `STALE …` | A link points at a skill or rule that no longer exists | `install.sh` removes it |
| `DRIFT … lacks <rule or hook>` | `local/claude/settings.json` lost a rule or hook of the public base. Settings from before the one address lack the present hooks | add it by hand; `install.sh` never edits that file |
| `NOTE … was set aside in …` | An earlier install moved your `~/.claude/settings.json` to the backup, so its rules are not in effect | copy the rules you keep into `local/claude/settings.json` by hand |
| `diff <path> -> <file> (the first is set aside)` | The settings file that `install.sh` is about to set aside differs from the one that replaces it | read the diff before the install; the set-aside file stays in the backup |
| `moved <path> -> <copy>` | `install.sh` set an own file aside; nothing is deleted | the copy is in the folder the line names, and its `manifest.tsv` lists every move |
| `no runtime detected; pass --agent …` | No Claude Code, Codex, Copilot CLI or VS Code found | pass `--agent` with the runtime you use |
| `install.sh needs Python 3.9 or later` or `install.sh needs git` | A prerequisite is missing or too old | install it, then run again |
| `is not a git clone` | The checkout came as an archive: it gets no updates and has no leak gate | clone the repository instead |
| `is a linked worktree` | `install.sh` ran from a linked worktree | run the `install.sh` of the main checkout, the path the line names |
| `holds what ai-god keeps about this machine` | The checkout sits in `~/.ai-god` | clone to another directory; `~/.ai-god/repo` is the link to it |
| `skip … not git-ignored in <project>` | A project skill has no git-ignored place in that project | git-ignore `.claude/skills/<name>` there, then run `install.sh` |
| `drift found — run install.sh` | A check above reported drift | run `install.sh`, then `install.sh --check` |

## A file the agent discarded

A file that an agent discarded with `git checkout`, `restore` or `switch` in Claude Code is one line in
`~/.ai-god/kept.tsv`: time, repository, path, id. `git -C <repository> cat-file -p <id>` prints it. A path with
`(staged)` is the version from the index, where it differed from the file. git keeps such a copy for about two
weeks. Untracked files, and what `rm`, `git worktree remove --force` or a script deletes, are not kept.
