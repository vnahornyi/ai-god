# Changelog

What changed for somebody who uses this repo, newest first. MAJOR: you must do something. MINOR: a new
ability. PATCH: a fix. The public contract is the names of the skills, the layout of `local/` and the names
of the operations in the adapters.

Each change adds its entry under `## Unreleased`: what, for whom, what to do. To release, put a heading
`## <version>` under it: CI turns it into a tag and a release once every check is green.

## Unreleased

## 1.0.0

### Agents work on a branch, you approve the branch

- What: in a worktree of its own an agent commits its finished steps and stops once, with the whole branch.
  In your checkout nothing changes: it stages, shows and stops.
- For: everybody who lets an agent change code.
- To do: nothing. A change to ai-god itself is now always such a branch.

### A guard for discarded work and for the limits of an agent

- What: `bin/guard`, a hook of Claude Code. Before `git checkout`, `restore` or `switch` it keeps the changed
  files, or asks you when it cannot. It also asks before an agent edits a file that limits it, or publishes such
  a change. `git clean` is denied, and so is `git -C <dir> push`, whose old rule never matched.
- For: users of Claude Code.
- To do: run `install.sh`, then add what its `DRIFT` lines name to `local/claude/settings.json`.

### An installer that says what is wrong

- What: `install.sh` refuses to start without Python 3.9 or later, from an archive or from a linked worktree,
  and cleans up after the checkout was moved.
- For: everybody.
- To do: if you use an archive, clone the repository instead.

### Checks on two systems, versions

- What: `tests/all.sh` runs every check at once; CI runs it on Linux and macOS and makes the releases.
- For: contributors, and everybody who wants to stay on a version: `git fetch --tags`, `git checkout v<version>`,
  then `install.sh`.
- To do: nothing.
