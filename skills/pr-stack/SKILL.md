---
name: pr-stack
description: Use when the developer asks to stack a PR ("stack PR 3225", "make a stack from this PR", split a branch or a large PR into stacked PRs or atomic slices that reviewers read layer by layer), when a planned task will ship as more than one pull request, or when a plan has a Slice map.
---

# pr-stack — a stack split by who must review it

Without this skill the agent writes everything on one branch, splits it by file afterwards, and
ships layers that only make sense together. With it, the agent's own bias is to cut too many slices:
every PR in a stack is one more branch to restack, one more review to repeat after a fix below it,
and a stack that is hard to maintain is worse than one large PR. The split exists to say what a
human must review — the data flow — who reviews it, and what the project's checks and AI reviewer
cover. The stack is a review device: the feature merges whole.

## Hard rules

- **One PR is the default.** A stack only when the change has a part only the agent needs to check
  (`refactor`, `cleanup`, or `tests` where the project layer allows) beside its `business` change, or
  `business` for more than one reviewer audience. Otherwise ship one PR whose commits are in reading
  order.
- **The shape sets the count, never a number.** One slice per review level, and per decision unit
  within `business` (Shape of a stack). That is usually four or five; a count is never a reason to
  join or split slices. More than five is a signal to recheck that each slice is its own level or
  unit, and `slice check` prints it.
- **A `business` slice is read as finished small logical changes** — one per commit, each understood
  and judged alone, none finished or corrected by a later one (fold follow-ups, test and format
  fixes into the change they serve). Smallness alone never adds a PR.
- **A `business` slice is one decision unit:** data that changes its source or shape, with every
  consumer that moves with it (requests leaving a critical path and the entity retyped by the same
  move are one unit). A unit is its own slice when it has its own audience, or its own data —
  a source or shape no other unit changes — and is correct on the trunk and approvable without the
  slices above; screens that show one data change are one unit. A shared reader or
  file joins units only when cutting them needs several intermediate versions. The
  sub-decisions inside a unit are commits, in reading order, each with its own data-flow rows.
  Decisions whose code the final tree wires inside one component (a layout that checks the version,
  loads the data and shows maintenance) are one unit: cutting them needs intermediate versions of
  that component, which is new code the author never wrote, so the slicer does not make that cut.
- **Moved code shows as moved.** A component or file the change splits or relocates does so in
  `refactor`, behaviour unchanged, and the old file leaves in the same slice (`--allow-destructive`);
  `business` then shows only what changed in the new files. Added there and deleted in `cleanup`,
  moved code reads as new. This is worth one intermediate version of the component (§2 Bridges).
- **The feature merges whole.** Only `refactor` merges as soon as it is approved; every other slice
  merges once the whole stack is approved, because a merged half of a feature blocks the release.
- **Every slice is atomic** — one logical change that is *whole* (the trunk with it and nothing above
  is correct), *single* (one review level and audience), *indivisible* (no part of it belongs to
  another level or audience) and *revertible* on its own.
- **Every slice is merge-safe alone.** The trunk with slices 1..k and nothing above stays correct for
  every k. The slicer proves it per slice with the project's verification command.
- **Destructive changes go last**, in the `cleanup` slice (Expand → migrate → contract). Beside a
  move (above), the one
  exception is a replacement whose old and new cannot coexist (a context retyped while its old
  methods stay): the removal goes in the replacing slice, with the developer's `--allow-destructive`,
  and the human does not review it: the body lists those files as the AI reviewer's, and a flow that
  disappears with them is a Data flow row (was → nothing).
- **Every commit belongs to one slice** through its `Slice: <n>-<slug>` trailer. A slice holds as many
  commits as its reviewer needs, in reading order.
- **The developer publishes.** Pushing, opening the stack, and every `gh stack` command that pushes,
  rewrites history or opens a TUI (`submit`, `push`, `sync`, `link`, `merge`, `rebase`, `modify`,
  `unstack`) are the developer's — in the automated run, as the one `slice publish` command. The
  agent never runs `slice publish`, `git push` or any of those (global instructions → Git rules 1
  and 4).
- **The slicer builds the stack**, never hand-made branches: `scripts/slice`.

Capability: designing the slices is planning (FRONTIER_REASONING); committing into them is
implementation (STRONG_GENERAL); running the slicer is mechanical.

## Shape of a stack

Bottom to top; skip a kind the change does not have.

| Kind | Holds | Review | Slices |
|---|---|---|---|
| `vendor` | files copied in from outside (SDK binaries, bundled libraries) that nothing in the tree references yet; the body names the source, version and checksums; merges with the feature | agent | 0–1 |
| `refactor` | moves, splits, renames, extractions and unification (how a screen or route is opened, where providers live) that add no data and no decision; verification proves them | agent | 0–1 |
| `business` | behaviour and data flow: contract (API schema, generated clients, types), logic, state, UI, wiring (navigation, entry points, flags, the wired strings' catalogues) — as commits in that order | human | one per decision unit |
| `tests` | only when the project layer moves tests nobody reads (snapshots, screenshots) out of `business` | agent | 0–1 |
| `cleanup` | removals: dead code, modules, exports, fields nothing uses any more | agent | 0–1 |

- **Audience** — the reviewers of one part of the code. The project layer names them (a shared core
  and each platform, say); without one, the change has one audience. The shared audience's slice
  sits lowest; each row of its data flow names the audiences it affects, so each platform's reviewer
  reads its own slice and the shared rows that affect it, never another platform's slice.
- **human** — the audience's reviewer approves the slice's data flow: per flow its source, what is
  taken, why, and where it is used. The author checks every row before the stack leaves draft.
- **agent** — verification, CI and the project's AI reviewer cover it; a human reviewer only
  confirms it matches its sentence.
- A refactor a reviewer must judge (a new abstraction, a changed contract) is not `refactor`: it is a
  `business` decision. A unification that changes something observable (an analytics name, a log
  scope, focus order) stays `refactor`; its body lists each as a was → now row, and the author
  accepts it or fixes it in the code before the stack leaves draft.
- After a fix, only the slices whose own diff changed go back to review; `slice restack` reports
  them.

## The automated run — stack an existing PR

When the developer names a PR or branch to stack, run steps 1–2 and stop for the developer's approval of the decisions table (2.6); then run steps 3–6 without stopping and stop once more.

1. **Read.** `gh pr view <n> --json baseRefName,headRefOid,title,body`; fetch the base, and the PR
   head as `git fetch origin +refs/pull/<n>/head:refs/remotes/pr/<n>` (without a PR:
   `refs/heads/<branch>`). `pr/<n>` must equal `headRefOid`; it is the source below, never a local
   branch. The PR's base is the stack's base; the change is the diff from their merge base. Rebuild
   and build on that merge base, so every slice's diff on GitHub is only its own; the manifest's
   `base` stays the branch name. When the branch lags the base so far that its diff carries other
   work, stop: merging the base in is the developer's commit.
2. **Map.**
   1. Run `slice seams --base <merge base> --source pr/<n>`: the new-module units in import
      order, the additive hunks of changed files, the catalogues, and the author's commits.
   2. **Intents first.** Name the intent of each group of hunks in a few words, using the author's
      commits as hints. Sort them into the kinds and audiences of the Shape table.
   3. Draft the Slice map by §1 and §2 from the diff and its imports: every changed code file imports
      only changed files of its own or a lower slice — a lower file may import a higher one only when
      it uses nothing new from it (check the symbol, not the file). Write it as a `slice rebuild` map
      file (format: `scripts/slice --help`), each slice with the project's commit subject. A file two
      slices share is mapped by hunk, `<path>#1,3`, with the numbers `slice hunks --source
      pr/<n> <path>` prints.
   4. **Cut `business` into decision units, then into commits by decision.** One `business` slice
      per unit, the shared audience's lowest (a part it needs from a platform slice takes a bridge,
      §2 Bridges); a unit that touches two audiences is cut by audience. Inside each, write the behaviour changes as was → now rows and the decisions its
      reviewer must make about them; each decision is one commit — repeated `<n>|<slug>|<subject>`
      headers in the map — with its own data-flow rows, the commits in reading order. A decision is
      judged at its business boundary: one service or SDK with its platform workarounds, one screen
      with its states, motion and the entry points that open it. Line and file counts never decide
      a cut. Start from the final tree, never from the cut of a closed stack.
   5. **Independent check.** A cold reviewer (runtime adapter → cold reviewer) gets only the map — each
      slice's sentence, kind, audience, review level, exposure, Safe alone because and decision
      commits — the `seams` output, each slice's diff, and answers per slice: which hunks serve
      another sentence or another audience; which `agent` slice holds a behaviour change; which
      slice cannot be judged without the next one; and which commit mixes two decisions. Every answer
      is fixed in the map or rejected with the reason before step 3. One model drafting and
      checking its own grouping joins changes that only touch the same files.
   6. **Approval stop.** Show the decisions table and wait: per slice its kind, audience, review
      level, sentence and its decision commits, what merged from the closed stack or the author's
      PRs, and the slice count. Build only after the developer approves the table; a change to it
      restarts at 2.4.
3. **Rebuild** in a scratch clone (`git clone --local --no-checkout <repo> <scratch dir>`), on a branch
   at the base, after the project's setup (dependencies, compiled generated files). The clone has
   only local branches: fetch the PR head into it first (`git fetch <repo>
   +refs/remotes/pr/<n>:refs/remotes/pr/<n>`). When the base is not what the developer's
   checkout holds, `--setup` installs the base's own dependencies from its lockfile; copied ones fail
   `--verify` on the base itself. Keep the PR's author as the commits' author (`GIT_AUTHOR_NAME`,
   `GIT_AUTHOR_EMAIL` from its commits) when the code is someone else's:
   `slice rebuild --map <map> --source pr/<n> --after-each '<project hook>'`. It fails unless
   the result equals the PR.
4. **Build and verify** there: `slice build` as in
   [references/planned-stack.md](references/planned-stack.md) → Building the stack. A failure is a
   slicing defect: fix the map and repeat from step 3 in a fresh clone.
5. **Texts.** One title and body per slice from the project's PR template, each in its own file, by
   [references/after-publish.md](references/after-publish.md) → Texts: the roadmap, the review level,
   and for a `business` slice its data flow. The top slice's body ends with the map file in a
   collapsed block: it is the record of how the change was split.
6. **Manifest** for `slice publish` (JSON): `source` (the scratch clone), `remote`, `base`, `slices`
   bottom first, each `{branch, sha, title, body_file}` (`sha` from `slice build`). Check it from
   the developer's repo with `slice preview --manifest <manifest>`, which validates everything and changes nothing.
7. **The final stop.** Show the stack table — slice, kind, audience, review level, its sentence,
   files, code size without generated files, exposure, the decision commits, verification result,
   owners when the repository has CODEOWNERS — what was not verified, every bridge, the texts as one
   file, and exactly one command for the developer:

   ```bash
   cd <repo> && <skill dir>/scripts/slice publish --manifest <manifest>
   ```

   It fetches the branches from the clone, pushes them, opens a draft PR per slice on the branch
   below (or retitles that branch's open PR), links them into one GitHub stack and checks the stack
   through the API. It forces nothing and skips what is already done, so a rerun after a failure is
   safe. A slice inserted into a published stack moves an open PR onto a new base, which GitHub
   refuses inside a stack: publish then stops before changing anything, and the developer unstacks
   first. A change the developer asks for here restarts from step 2 with a new branch prefix.
8. **After.** The stack stays draft until the author has checked every data-flow row; the developer
   then marks it ready, which is when a project's AI reviewer that skips drafts runs. When the
   developer says it ran, run `slice status --manifest <manifest>` (read-only): every PR's stack
   position and its CI checks. Report the stack link and, per slice, the checks that fail or are
   still running. A failing slice is fixed as a review fix (after-publish). Merging follows the hard
   rules: `refactor` early, the rest together. The original PR stays open until the developer closes
   it. When `slice status` shows every slice merged, write the stack
   retro row.

Done when the developer has the stack link, or the stop is open with a verified build.

## 1. What a slice is

A slice is one pull request: one cohesive change a reviewer reads with one question in mind.

- **One sentence without "and".** A slice's purpose fits one sentence — for a `business` slice, its
  audience's part of the change; each of its decision commits fits one sentence of its own.
- **Refactoring apart from behaviour.** A `refactor` slice changes no behaviour, and its review
  question is "nothing changed". The behaviour change comes in `business`.
- **Mechanical apart from meaningful.** Renames, moves, generated files and catalogue updates go in
  the `refactor` slice, or in the slice whose source they are generated from; never mixed into logic.
- **Dependencies point down.** Code in slice k uses only code from slices ≤ k.
- **A new module, hook or prop goes in the slice of its audience**, in the commit of its first
  consumer when they share an audience, so the reviewer sees it used; a shared module's data-flow
  row names the slices that consume it.
- **Every slice is worth a review on its own.** When a reviewer cannot judge a slice without opening
  the next one, join the two.
- **Tests and snapshots go with the code they cover**, in the same slice — unless the project layer
  names tests that go to a `tests` slice. A test or snapshot that fails without the change stays
  with it either way, or the slice fails its verification.
- **Every changed file, or every hunk of it, belongs to exactly one slice.** A file two slices need
  is split by hunk, and the plan says which change goes where.
- **Decisions, not lines.** Moves, deleted code nothing references, generated files and catalogues
  are proven by verification and add no decision. Line counts never set the number of slices or
  commits: cutting by them multiplied the PRs of a startup rewrite fourfold while one decision
  stayed buried in its largest slice.

## 2. Merge-safe alone

Each slice declares how users see it:

| Exposure | Meaning |
|---|---|
| `dark` | The code exists but nothing reachable calls it |
| `flagged` | Reachable only behind a feature flag that is off by default |
| `live` | Users can reach it |

- A slice is `live` only when everything users reach through it is complete; a slice below the one
  that wires a new feature for users is `dark` or `flagged`. The feature still merges whole (hard
  rules): exposure proves the trunk is correct between merges, it does not license merging early.
- `flagged` uses the project's own flag mechanism (its project layer names it). Without one, the
  slice is `dark`.
- Each slice carries one line **Safe alone because** — why the trunk is correct with it and without
  everything above. What the verification command cannot see (API consumers, stored data, deep
  links, analytics) is answered here.

### Expand → migrate → contract

1. **Expand** — only add: the new function, field or endpoint beside the old one.
2. **Migrate** — move consumers to the new thing; the old thing still works.
3. **Contract** — remove what nothing uses any more, in the `cleanup` slice at the top; the slicer
   rejects a deleted or renamed code file or a removed export below it. Dead code the change leaves
   behind goes there too, so the `business` diff holds only what a human must read; its Safe alone
   because names what the compiler cannot see (deep links, analytics, native config).

### Bridges

A part that could stand alone below is often blocked only because the change rewrites code in place:
a type it needs is declared in a file a higher slice rewrites, or the change replaces a prop, export
or signature that the old code still uses. A bridge unblocks it — the slice below carries its own
version of a file (`<path>=<file>` in the map, the file kept next to the map), and a later slice
finishes it: that slice lists the plain `<path>` again, which brings the change's version. Three kinds
only:

- **Placed declaration** — the type, constant or pure function the part needs, declared in the part's
  own file; the slice that rewrites its final home moves it there.
- **Kept old API** — the old prop, export or signature beside the new one until its last consumer
  moves; removing it is not destructive, because the base never had the bridge.
- **Moved first** — the base's code in the change's new file layout, for the `refactor` slice of a
  move; the slice that changes the behaviour lists the plain paths.

The same holds when one file carries the calls of several slices: the slicer cuts only the hunks
of the final diff, so the lower slice's version of that file is a bridge written by hand.

A bridge adds no behaviour: until the finishing slice, the old consumer works exactly as before, with
the same messages. When it cannot, there is no bridge and the part stays with its consumer. A moved-first
bridge may be as large as the move. The top
still equals the change, and each bridge is a map line
`# bridge: <path> — <what> — finished in <slice>`. Take the other two only when much smaller than
the part they free. The stop lists every bridge; the developer agrees to them with the stack.

**Across a client/server boundary.** A server field, endpoint or behaviour that a released client
version still uses is not removed in this stack, even at the top: old builds keep calling it. The
removal becomes a separate later task, recorded in the plan's follow-ups with its trigger (the
minimum supported client version no longer uses it). Server expand slices sit below the client
slices that consume them.

## 3. Planned stacks, publishing and review

- A stack planned before the code — the Slice map, implementing into slices, `slice build`:
  [references/planned-stack.md](references/planned-stack.md).
- Texts, review fixes (`slice restack`), merging, `slice status` and the stack retro:
  [references/after-publish.md](references/after-publish.md).
- `wf-review` of a stacked change: one review per axis for the whole stack, with the per-slice checks
  inside it: [references/review.md](references/review.md).
