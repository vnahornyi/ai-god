# pr-stack — a stack planned before the code

Read when `wf-plan` fills a Slice map, when `wf-implement` works through one, or when the developer
says to build the stack from slice-tagged commits.

## Planning — the Slice map

When `wf-plan` finds that the change passes the stack test (`SKILL.md` → Hard rules), it fills the
plan's Slice map (plan template → §4a) and gives every step a `Slice:` field. Done when:

- the map follows `SKILL.md` → Shape of a stack: one slice per review level, one `business` slice per
  audience, each decision a step of its own — a finished small logical change; a move is a `refactor`
  step before the behaviour steps that use it;
- every step names exactly one slice, and every file in §4 appears in one slice — or the hunk split
  is written out;
- the slices follow the order of `SKILL.md` → Shape, and every dependency points down;
- every slice has its kind, audience, review level, one sentence, exposure and Safe alone because;
  every decision of a `business` slice lists its data-flow rows (source → what → why → where used);
- deletions and renames appear only in the `cleanup` slice at the top (`SKILL.md` → Hard rules names
  the two exceptions); a client/server removal is a
  follow-up, not a slice;
- the verification command each slice must pass is named, taken from the project (`AGENTS.md`, its
  project layer, `package.json` scripts) — tests only where the project allows running them;
- the stack's base branch and the branch prefix follow the project's branch rules.

## Implementing into slices

- Work on **one branch** cut from the stack's base. No stack exists yet, so nothing is rebased while
  you work.
- Implement slice by slice, bottom up. A slice takes as many commits as its reviewer needs, in
  reading order; every commit carries its slice's trailer as the last paragraph of the body, and
  holds one slice's files or hunks only:

  ```text
  <project subject line>

  Slice: 3-refund-method
  ```

- The commit subject follows the project's commit format, not the PR title: titles are set when the
  PRs are filled (`references/after-publish.md`).
- **Generated files** — i18n catalogues, snapshots, generated clients — are regenerated in each slice
  whose sources change them, never carried whole into one slice. New strings take their translations
  from the finished branch. A changed translation goes in the slice of the screen that shows it.
  For standalone catalogue cleanup, assign each obsolete entry to its cleanup commit and run
  extraction there even without code changes. Stop if the entry is still used.
- A change that belongs to a lower slice — a fix, a missing type — is its own commit with that
  lower slice's trailer, even after later slices exist. The slicer moves it into place.
- A deletion or rename is committed under the `cleanup` slice, never under the slice being worked on,
  unless it is one of those two exceptions.
- Review the staged diff before commit approval. After each commit run
  `scripts/slice check --base <base> --contract-from <n>` and report its table. It reads commits
  only. Resolve errors before continuing.
- The Slice map changes only in the plan, with the developer's agreement — like any plan deviation.
- For schema or data changes, record each migration and its compatibility evidence in the
  owning slice. Apply [Migration checks](atomic-merge.md#migration-checks) before building
  and check the resulting tips again after the build.

## Building the stack

After the last slice is committed and the developer said to build the stack:

```bash
<skill dir>/scripts/slice build --base <base> --prefix <prefix> \
  --contract-from <the cleanup slice, or one past the last slice when there is none> \
  --verify '<verification command>' [--setup '<prepare a fresh checkout>']
```

- It works in a temporary detached worktree: it cherry-picks each slice onto the ones below, runs
  `--verify` at every slice tip, and checks the top tree equals the work branch. Only when all of
  that passes does it create the branches `<prefix>/<n>-<slug>`. Nothing is pushed; the current
  checkout is untouched.
- `--setup` prepares the fresh worktree once (installed dependencies — for example the `worktree`
  skill's `wt setup .`); without it a verification that needs dependencies fails.
- Stop on failure. Check setup and dependencies against the failing revision, especially if a
  lockfile changed. A failing base blocks comparison. If the original tip fails in its own
  environment, report the implementation defect. Change the map only for a confirmed slicing
  error (missing lower dependency, incorrect order or premature removal), then rebuild from a
  fresh base. Reapprove changed decisions.
- Use `--allow-destructive` only after the developer agreed to
  that exact change in chat — for example a rename inside a `refactor` slice that moves every
  consumer with it.
- Use `--dry-run` to check without creating branches. Existing branch names are refused. Never
  delete them to rebuild: pick a new prefix.
- Report the stack table, what each slice was verified with, and what was not verified.

After publication follow [Atomic merge](atomic-merge.md) for the entire approved stack.
