---
name: pr-stack
description: Use when the developer asks to stack a PR ("stack PR 3225", "make a stack from this PR", split a branch or a large PR into stacked PRs or atomic slices that reviewers read layer by layer), when a planned task will ship as more than one pull request, or when a plan has a Slice map.
---

# pr-stack — atomic, merge-safe slices shipped as a stack of PRs

Without this skill the agent writes everything on one branch, splits it by file afterwards, and
ships layers that only make sense together: a reviewer cannot read one alone, and merging one alone
breaks the trunk.

## Hard rules

- **The developer publishes.** Pushing, opening the stack, and every `gh stack` command that pushes,
  rewrites history or opens a TUI (`submit`, `push`, `sync`, `link`, `merge`, `rebase`, `modify`,
  `unstack`) are the developer's — in the automated run, as the one `slice publish` command. The
  agent never runs `slice publish`, `git push` or any of those (global instructions → Git rules 1
  and 4).
- **Every slice is merge-safe alone.** The trunk with slices 1..k and nothing above stays correct for
  every k. The slicer proves it per slice with the project's verification command.
- **Destructive changes go last.** Deleting, renaming or narrowing anything lives only in the
  contract slices at the top (Expand → migrate → contract).
- **One commit, one slice.** Every commit carries exactly one `Slice: <n>-<slug>` trailer.
- **The slicer builds the stack**, never hand-made branches: `scripts/slice`.

Capability: designing the slices is planning (FRONTIER_REASONING); committing into them is
implementation (STRONG_GENERAL); running the slicer is mechanical.

## The automated run — stack an existing PR

When the developer names a PR or branch to stack, run steps 1–6 without stopping, then stop once.

1. **Read.** `gh pr view <n> --json baseRefName,headRefName,title,body`; fetch both branches. The
   PR's base is the stack's base; the change is the diff from their merge base. Rebuild and build on
   that merge base, so every slice's diff on GitHub is only its own; the manifest's `base` stays the
   branch name. When the branch lags
   the base so far that its diff carries other work, stop: merging the base in is the developer's
   commit.
2. **Map.** Draft the Slice map by §1 and §2 from that diff and its imports: every changed code file
   imports only changed files of its own or a lower slice — a lower file may import a higher one only
   when it uses nothing new from it (check the symbol, not the file). Write it as a `slice rebuild`
   map file (format: `scripts/slice --help`), each slice with the project's commit subject. A file
   two slices share is mapped by hunk, `<path>#1,3`, with the numbers `slice hunks --source
   origin/<head> <path>` prints.
   **Independent check.** A cold reviewer (runtime adapter → cold reviewer) gets only the map — each
   slice's sentence, kind, exposure and Safe alone because — and each slice's diff, and answers per
   slice: which hunks serve another sentence, and which slice cannot be judged without the next one.
   Every answer is fixed in the map or rejected with the reason before step 3. One model drafting
   and checking its own grouping joins changes that only touch the same files.
3. **Rebuild** in a scratch clone (`git clone --local --no-checkout <repo> <scratch dir>`), on a branch
   at the base, after the project's setup (dependencies, compiled generated files). The clone has
   only the repository's local branches: fetch the PR head into it first (`git fetch <repo>
   +refs/remotes/origin/<head>:refs/remotes/pr/<n>`). When the base is not what the developer's
   checkout holds, `--setup` installs the base's own dependencies from its lockfile; copied ones fail
   `--verify` on the base itself. Keep the PR's author as the commits' author (`GIT_AUTHOR_NAME`,
   `GIT_AUTHOR_EMAIL` from its commits) when the code is someone else's:
   `slice rebuild --map <map> --source origin/<head> --after-each '<project hook>'`. It fails unless
   the result equals the PR.
4. **Build and verify** there: `slice build` as in §5. A failure is a slicing defect: fix the map and
   repeat from step 3 in a fresh clone.
5. **Texts.** One title and body per slice from the project's PR template (§6), each in its own file.
   The top slice's body ends with the map file in a collapsed block: it is the record of how the
   change was split.
6. **Manifest** for `slice publish` (JSON): `source` (the scratch clone), `remote`, `base`, `slices`
   bottom first, each `{branch, title, body_file}`. Check it from the developer's repository with
   `slice preview --manifest <manifest>`, which validates everything and changes nothing.
7. **The one stop.** Show the stack table — slice, its sentence, files, code size without generated
   files, exposure, verification result, owners when the repository has CODEOWNERS — the slices
   `slice check` marks `large`, each with why it is still one sentence or the split it needs, what
   was not verified, the texts as one file, and exactly one command for the developer:

   ```bash
   cd <repo> && <skill dir>/scripts/slice publish --manifest <manifest>
   ```

   It fetches the branches from the clone, pushes them, opens a draft PR per slice on the branch
   below (or retitles that branch's open PR), links them into one GitHub stack and checks the stack
   through the API. It forces nothing and skips what is already done, so a rerun after a failure is
   safe. A change the developer asks for here restarts from step 2 with a new branch prefix.
8. **After.** When the developer says it ran, run `slice status --manifest <manifest>` (read-only):
   every PR's stack position and its CI checks. Report the stack link and, per slice, the checks
   that fail or are still running — CI runs what `--verify` did not (lint, tests). A failing slice
   is fixed as a review fix (§6). The original PR stays open until the developer closes it.

Done when the developer has the stack link, or the stop is open with a verified build.

## 1. What a slice is

A slice is one pull request: one cohesive change a reviewer reads with one question in mind.

- **One sentence without "and".** The slice's purpose fits one sentence. Needing "and" means two
  slices.
- **One reason to change.** Everything in it changes for the same reason; a reviewer from one
  audience can judge all of it.
- **Refactoring apart from behaviour.** A slice that restructures code changes no behaviour, and its
  review question is "nothing changed". The behaviour change comes in a later slice.
- **Mechanical apart from meaningful.** Renames, moves, generated files and catalogue updates go in
  a slice of their own, or in the slice whose source they are generated from; never mixed into logic.
- **Dependencies point down.** Code in slice k uses only code from slices ≤ k.
- **A new module, hook or prop goes in the slice of its first consumer**, so the reviewer sees it
  used. A slice of code nothing uses yet is allowed only for one cohesive unit (a set of hooks, a
  service) that would make its consumer's slice too large to read; its description names the slice
  that consumes it. A slice of unrelated small additions "for later" is never one.
- **Every slice is worth a review on its own.** When a reviewer cannot judge a slice without opening
  the next one, join the two.
- **Tests and snapshots go with the code they cover**, in the same slice — never a slice of tests
  for code above it, never code whose tests arrive later.
- **Every changed file, or every hunk of it, belongs to exactly one slice.** A file two slices need
  is split by hunk, and the plan says which change goes where.
- **No size limit.** The plan shows each slice's expected size; the one-sentence rule decides the
  split, not a line count. `slice check` marks a slice `large` above 400 lines or 25 files of code
  without generated files — a prompt to recheck the sentence, answered in the stack table.
- **A one-slice change is an ordinary PR.** A stack is used only when there are two or more slices.

Kinds, bottom to top: `refactor` → `contract` (API schema, generated clients, types) → `logic` →
`data` (state, providers) → `ui` → `wiring` (navigation, entry points, flags, i18n catalogues
of the wired strings) → `cleanup` (the contract slices: removals). Skip kinds the task does not have.

## 2. Merge-safe alone

Each slice declares how users see it:

| Exposure | Meaning |
|---|---|
| `dark` | The code exists but nothing reachable calls it |
| `flagged` | Reachable only behind a feature flag that is off by default |
| `live` | Users can reach it |

- A slice is `live` only when everything users reach through it is complete: the `wiring` slice
  that finishes a new feature, or a migrate slice that moves one consumer group whole. The parts of
  a new feature below its `wiring` slice are `dark` or `flagged`.
- Several `live` migrate slices may leave users with a mixed state between merges (one screen in
  the new format, another still in the old one). Say so in their Safe alone because. When the
  mixed state is unacceptable, ask the developer whether to merge those slices in one release or
  join them into one slice.
- `flagged` uses the project's own flag mechanism (its project layer names it). Without one, the
  slice is `dark`.
- Each slice carries one line **Safe alone because** — why the trunk is correct with it and without
  everything above. What the verification command cannot see (API consumers, stored data, deep
  links, analytics) is answered here.

### Expand → migrate → contract

1. **Expand** — only add: the new function beside the old one, the new field beside the old one,
   the new endpoint beside the old one. Nothing is deleted or renamed.
2. **Migrate** — move consumers to the new thing, one cohesive group per slice; the old thing still
   works, so each slice can be reverted on its own.
3. **Contract** — remove what nothing uses any more. These are the top slices; the slicer rejects a
   deleted or renamed code file or a removed export below them.

Destructive means removing or narrowing something still referenced: a module, an export, a field, a
route. Deleting a file nothing references (a parked copy, a note) is not; it goes in the slice of the
change it belongs to.

**Across a client/server boundary.** A server field, endpoint or behaviour that a released client
version still uses is not removed in this stack, even at the top: old builds keep calling it. The
removal becomes a separate later task, recorded in the plan's follow-ups with its trigger (the
minimum supported client version no longer uses it). Server expand slices sit below the client
slices that consume them.

## 3. Planning — the Slice map

When `wf-plan` finds two or more concerns by the rules in §1, it fills the plan's Slice map (plan
template → §4a) and gives every step a `Slice:` field. Done when:

- every step names exactly one slice, and every file in §4 appears in one slice — or the hunk split
  is written out;
- the slices are ordered by kind and every dependency points down;
- every slice has its one sentence, exposure, and Safe alone because;
- deletions and renames appear only in `cleanup` slices at the top; a client/server removal is a
  follow-up, not a slice;
- the verification command each slice must pass is named, taken from the project (`AGENTS.md`, its
  project layer, `package.json` scripts) — tests only where the project allows running them;
- the stack's base branch and the branch prefix follow the project's branch rules.

## 4. Implementing into slices

- Work on **one branch** cut from the stack's base. No stack exists yet, so nothing is rebased while
  you work.
- Implement slice by slice, bottom up. Each staged set holds one slice's files or hunks only; the
  commit message follows the project's format, with the trailer as the last paragraph of the body:

  ```text
  <project subject line>

  Slice: 3-refund-method
  ```

- The commit subject follows the project's commit format, not the PR title: titles are set when the
  PRs are filled (§6).
- **Generated files** — i18n catalogues, snapshots, generated clients — are regenerated in each slice
  whose sources change them, never carried whole into one slice. New strings take their translations
  from the finished branch; a changed translation goes in the slice of the screen that shows it.
- A change that belongs to a lower slice — a fix, a missing type — is its own commit with that
  lower slice's trailer, even after later slices exist. The slicer moves it into place.
- A deletion or rename is committed under a `cleanup` slice, never under the slice being worked on.
- Run `scripts/slice check --base <base> --contract-from <n>` (as in §5) before every staged-set
  handoff. It is read-only. Report its
  table; fix any error before asking for the commit.
- The Slice map changes only in the plan, with the developer's agreement — like any plan deviation.

**Splitting an existing branch** is the automated run above; a file split between slices is mapped
by hunk (`<path>#<hunks>`). The original branch is never rewritten or deleted; the rebuilt commits
reach the developer's repository only through `slice publish`, which the developer runs.

## 5. Building the stack

After the last slice is committed and the developer said to build the stack:

```bash
<skill dir>/scripts/slice build --base <base> --prefix <prefix> \
  --contract-from <first cleanup slice, or one past the last slice when there is none> \
  --verify '<verification command>' [--setup '<prepare a fresh checkout>']
```

- It works in a temporary detached worktree: it cherry-picks each slice onto the ones below, runs
  `--verify` at every slice tip, and checks the top tree equals the work branch. Only when all of
  that passes does it create the branches `<prefix>/<n>-<slug>`. Nothing is pushed; the current
  checkout is untouched.
- `--setup` prepares the fresh worktree once (installed dependencies — for example the `worktree`
  skill's `wt setup .`); without it a verification that needs dependencies fails.
- Read every failure as a slicing defect, not noise:
  - a slice that fails `--verify` depends on a higher slice;
  - a commit that does not apply needs a higher slice — retag or split it;
  - a destructive change was found below the contract slices.
  
  Fix the slicing, then build again. Use `--allow-destructive` only after the developer agreed to
  that exact change in chat — for example a rename inside a `refactor` slice that moves every
  consumer with it.
- Use `--dry-run` to check without creating branches. Existing branch names are refused. Never
  delete them to rebuild: pick a new prefix.
- Report the stack table, what each slice was verified with, and what was not verified.

## 6. Handing over, review fixes, merging

Publishing is `slice publish` (the automated run, step 7), run by the developer. It gives the
native GitHub stack — stack map, Rebase stack, merge from the top, stack-wide checks; a chain of PRs
with chained bases alone is not a stack. Without the script the same result takes the developer's
push, draft PRs each based on the branch below, and `gh stack link --base <base> <PR numbers>` (it
pushes nothing when given numbers) or **Create stack** on github.com. `gh stack submit` also works
but checks out stack branches in the developer's checkout.

Titles and descriptions follow the project's PR template and language, one per slice, from the Slice
map: the title carries the task id and `<n>/<total>`; the body opens with the slice's position, the
branches below and above, its exposure and why it is safe to merge alone, then what changes and how
it was verified, then **Review focus**: the file to read first (the main part of the change), two or
three questions this slice's reviewer answers, and the generated files the reviewer may skip.
Claims from the original PR are carried only into the slices they concern, marked
as taken from it. They are the developer's own PRs: `slice publish` writes them, and the developer
runs it after seeing the exact text (global instructions → Publishing).

- **Review fixes after publishing.** In the clone that holds the slice branches (the manifest's
  `source`), commit the fix on the branch of the slice that owns it, with its trailer and the
  project's subject. Then `slice restack --manifest <manifest> --verify '<command>' --setup '<setup>'
  --message '<project subject, {below} into {branch}>'`: it takes in commits pushed to the PRs
  meanwhile, merges each slice into the one above and verifies every tip; nothing moves on a
  conflict or a failure. The stop is the same as step 7, with the same one `slice publish` command:
  a rerun pushes fast-forwards only and retitles the open PRs. Merging, not rebasing, keeps every
  published commit and needs no force. Never rerun `slice build` on a published stack: it would
  replace every branch. The **Rebase stack** button on github.com commits unsigned, as whoever
  clicked it.
- **Merging** is the developer's, bottom first. A merged lower slice retargets the ones above; after
  a squash merge, `gh stack sync` rebases them.
- **Stack retro.** When the developer says the last slice merged, read each PR's `createdAt`,
  `reviews` and `comments` (`gh pr view <n> --json …`, read-only) and append one row to
  `memory/<project>/stack-log.md` in the local overlay, staged and handed back like any memory row:

  ```markdown
  | Date | Task | Slices | Large | Hours to first review, per slice | Join/split asks | CI fails | Note |
  |---|---|---|---|---|---|---|---|
  ```

  A join/split ask is a reviewer asking to merge two slices or split one; the Note names which.
  `wf-retro` reads this file for advice on §1. Numbers only from the API, never estimated.
- **Reading stack state** without a terminal UI: `slice status` or `gh stack view --json` only. Exit
  code 9 means stacked PRs are not enabled for the repository: tell the developer.
- Not supported: forks, and hosts without stacked PRs. There the slicer's branches are still a
  valid chain of PRs, each based on the branch below.

## 7. Review of a stacked change

`wf-review` adds per slice, with the slice's diff against the one below:

- the diff matches its one sentence; a hunk that serves another slice's purpose is a finding naming
  the slice it belongs to;
- the exposure holds: a path users can reach in a `dark` slice, or an unflagged one in a
  `flagged` slice, is a finding;
- no deletion, rename or narrowed contract below the `cleanup` slices; no client/server removal at
  all;
- tests and snapshots sit in the slice of the code they cover;
- the body's Review focus names the main file and the questions, and they match the diff;
- the slicer's `--verify` result and the PR's CI per slice (`slice status`), or the reason they did
  not run.

For a stack built by hand, or one that drifted, verify every parent link first:
`frontend-craft` → [stacked-branches.md](../frontend-craft/references/stacked-branches.md).
