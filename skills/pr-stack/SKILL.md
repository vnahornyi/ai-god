---
name: pr-stack
description: Use when the developer asks to stack a PR ("stack PR 3225", "make a stack from this PR", split a branch or a large PR into stacked PRs or atomic slices that reviewers read layer by layer), when a planned task will ship as more than one pull request, or when a plan has a Slice map.
---

# pr-stack — atomic, merge-safe slices shipped as a stack of PRs

Without this skill the agent writes everything on one branch, splits it by file afterwards, and
ships layers that only make sense together: a reviewer cannot read one alone, and merging one alone
breaks the trunk. With it, the agent's own bias is the reverse of what it last corrected: it either
cuts code from its consumer or, defending a slice as "one sentence", leaves one slice holding most of
the change.

## Hard rules

- **Every slice is atomic** — one logical change that is *whole* (the trunk with it and nothing above
  is correct), *single* (one intent), *indivisible* (no part of it could stand as its own slice below
  it) and *revertible* on its own.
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

When the developer names a PR or branch to stack, run steps 1–2 and stop for the developer's approval of the decisions table (2.6); then run steps 3–6 without stopping and stop once more.

1. **Read.** `gh pr view <n> --json baseRefName,headRefName,title,body`; fetch both branches. The
   PR's base is the stack's base; the change is the diff from their merge base. Rebuild and build on
   that merge base, so every slice's diff on GitHub is only its own; the manifest's `base` stays the
   branch name. When the branch lags
   the base so far that its diff carries other work, stop: merging the base in is the developer's
   commit.
2. **Map.**
   1. Run `slice seams --base <merge base> --source origin/<head>`: the new-module units in import
      order, the additive hunks of changed files, the catalogues, and the author's commits.
   2. **Intents first.** Name the intent of each group of hunks in a few words, using the author's
      commits as hints. A slice is a set of intents a reviewer cannot judge apart; write its one
      sentence from them, never a sentence broad enough to cover a screen's worth of intents.
   3. Draft the Slice map by §1 and §2 from the diff and its imports: every changed code file imports
      only changed files of its own or a lower slice — a lower file may import a higher one only when
      it uses nothing new from it (check the symbol, not the file). Write it as a `slice rebuild` map
      file (format: `scripts/slice --help`), each slice with the project's commit subject. A file two
      slices share is mapped by hunk, `<path>#1,3`, with the numbers `slice hunks --source
      origin/<head> <path>` prints.
   4. **Cut by decisions, never by size.** Per slice, write its behaviour changes as was → now rows
      and the decisions its reviewer must make about them; moves, deleted code nothing references,
      generated files and catalogues add none. A decision becomes its own slice, however few lines it
      has, when it passes both tests: a reviewer could reject it while accepting the rest, and the
      trunk with it and nothing above is correct (a part blocked only by code the change rewrites in
      place takes a bridge, §2 Bridges). A decision that fails either test stays in its slice as its
      own commit, the commits in reading order, and the map records it as
      `# kept: <decision> — <the test it fails>`. Line and file counts never decide a cut; the
      `large` mark of `slice check` only says to look for such decisions. Start from the final tree,
      never from the cut of a closed stack. A decision is judged at its business boundary: one
      service or SDK with its platform workarounds, one screen with its states, motion and the entry
      points that open it. A part a reviewer could not accept without the rest of that boundary fails
      the first test. "It adds slices" is no reason to keep a decision inside another slice; failing
      a test is. Boundaries the author already drew (their own PRs) stay as drawn.
   5. **Independent check.** A cold reviewer (runtime adapter → cold reviewer) gets only the map — each
      slice's sentence, kind, exposure, Safe alone because, decisions and `# kept` lines — the
      `seams` output, each slice's diff, and answers per slice: which hunks serve another sentence;
      which slice cannot be judged without the next one; and which decision passes both tests of
      step 2.4 but is not its own slice. Every answer is fixed in the map or rejected with the reason before step 3. One model
      drafting and checking its own grouping joins changes that only touch the same files.
   6. **Approval stop.** Show the decisions table and wait: per slice its sentence, the decisions it
      holds, for each the two tests, what stays as a commit (`# kept`), what merged from the
      closed stack or the author's PRs, and the slice count. Build only after the developer approves
      the table; a change to it restarts at 2.4.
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
7. **The final stop.** Show the stack table — slice, its sentence, files, code size without generated
   files, exposure, the decisions for its reviewer, verification result, owners when the repository
   has CODEOWNERS — every `# kept` line, what was not verified, every bridge, the texts as one file, and exactly one command for the developer:

   ```bash
   cd <repo> && <skill dir>/scripts/slice publish --manifest <manifest>
   ```

   It fetches the branches from the clone, pushes them, opens a draft PR per slice on the branch
   below (or retitles that branch's open PR), links them into one GitHub stack and checks the stack
   through the API. It forces nothing and skips what is already done, so a rerun after a failure is
   safe. A slice inserted into a published stack moves an open PR onto a new base, which GitHub
   refuses inside a stack: publish then stops before changing anything, and the developer unstacks
   first. A change the developer asks for here restarts from step 2 with a new branch prefix.
8. **After.** When the developer says it ran, run `slice status --manifest <manifest>` (read-only):
   every PR's stack position and its CI checks. Report the stack link and, per slice, the checks
   that fail or are still running — CI runs what `--verify` did not (lint, tests). A failing slice
   is fixed as a review fix (§6). The original PR stays open until the developer closes it. When
   `slice status` shows every slice merged, write the stack retro row (§6).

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
  used — unless the module is a decision that passes both tests below (a set of rules, a check with
  its hook, a service): then it is its own `dark` slice right below, and its description names the
  consuming slice. A small helper, an optional prop or a style is never a slice
  of its own, nor are unrelated small additions "for later".
- **Cut by layer and by sub-feature.** The kinds below order the layers; within a kind, a
  sub-feature that is complete on its own (one flow, one state of a screen) is its own slice.
- **Every slice is worth a review on its own.** When a reviewer cannot judge a slice without opening
  the next one, join the two.
- **Tests and snapshots go with the code they cover**, in the same slice — never a slice of tests
  for code above it, never code whose tests arrive later.
- **Every changed file, or every hunk of it, belongs to exactly one slice.** A file two slices need
  is split by hunk, and the plan says which change goes where.
- **Small means few decisions, not few lines.** A slice's size is the number of independent
  decisions its reviewer must make; moves, deleted code nothing references, generated files and
  catalogues are proven by verification and add none. A decision that a reviewer could reject alone
  and the trunk could merge alone is its own slice, even a few lines long. One that is only accepted
  with the rest, or cannot merge without it, is a commit inside the slice, and the description lists
  it. Line counts never set the number of slices: cutting by them multiplied the PRs of a startup
  rewrite fourfold while one decision stayed buried in its largest slice.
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

### Bridges

A part that could stand alone below is often blocked only because the change rewrites code in place:
a type it needs is declared in a file a higher slice rewrites, or the change replaces a prop, export
or signature that the old code still uses. A bridge unblocks it — the slice below carries its own
version of a file (`<path>=<file>` in the map, the file kept next to the map), and a later slice
finishes it: that slice lists the plain `<path>` again, which brings the change's version. Two kinds
only:

- **Placed declaration** — the type, constant or pure function the part needs, declared in the part's
  own file; the slice that rewrites its final home moves it there.
- **Kept old API** — the old prop, export or signature beside the new one until its last consumer
  moves; removing it is not destructive, because the base never had the bridge.

A bridge adds no behaviour: until the finishing slice, the old consumer works exactly as before, with
the same messages. When it cannot, there is no bridge and the part stays with its consumer. The top
still equals the change, and each bridge is a map line
`# bridge: <path> — <what> — finished in <slice>`. Take one only when it is much smaller than the
part it frees. The stop lists every bridge; the developer agrees to them with the stack.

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

## 6. After publishing, and review

- Texts, review fixes (`slice restack`), merging, `slice status` and the stack retro:
  [references/after-publish.md](references/after-publish.md).
- `wf-review` of a stacked change: one review per axis for the whole stack, with the per-slice checks inside it:
  [references/review.md](references/review.md).
