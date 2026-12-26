# 0024 — Versions and releases come from the changelog

**Context.** The repo is public and is installed from `main`. A change can need an action from whoever uses
it, and nobody could say which state had worked. The commit history tells what changed in the files, not
what to do. A tag is a push, and agents do not push (0002).

**Decision.** This replaces the earlier "no changesets and no CHANGELOG".
- `CHANGELOG.md` has one entry per change that a user notices: what, for whom, what to do.
- Versions are MAJOR.MINOR.PATCH. The contract is the names of the skills, the layout of `local/` and the
  names of the operations in the adapters.
- A version heading on `main` is the release: CI makes the tag and the GitHub release once every check is
  green on Linux and macOS. The version is written nowhere else.

**Consequences.** A release is a commit that the developer approves like any other. Only the release job may
write to the repository. There is no Dependabot: each merged update would put `origin/main` ahead of the
local `main` and stop the push script. CI uses one action, pinned by its commit; look at it with a release.

**Source.** The developer, 2026-12-26; `.github/workflows/checks.yml`.
