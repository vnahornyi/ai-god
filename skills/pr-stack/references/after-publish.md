# pr-stack — after publishing

Read at step 5 for the PR texts, and when the developer has run `slice publish` or asks about review
fixes, merging or the stack retro.

## Handing over

Publishing is `slice publish` (the automated run, step 7), run by the developer. It gives the
native GitHub stack — stack map, Rebase stack, merge from the top, stack-wide checks; a chain of PRs
with chained bases alone is not a stack. Without the script the same result takes the developer's
push, draft PRs each based on the branch below, and `gh stack link --base <base> <PR numbers>` (it
pushes nothing when given numbers) or **Create stack** on github.com. `gh stack submit` also works
but checks out stack branches in the developer's checkout.

## Texts

Titles and descriptions follow the project's PR template and language, one per slice, from the Slice
map. The title carries the task id and `<n>/<total>`. The body opens with:

1. **Roadmap** — one table of every slice in the stack, bottom first: `#`, title, kind, audience,
   review level (human / agent), its one sentence; this slice's row marked. Branch names, not PR numbers: the
   texts are written before the PRs exist, and GitHub's own stack map links them.
2. The slice's exposure and why it is safe to merge alone.
3. For a `business` slice, **Data flow** — one table per decision commit, in commit order, one row
   per flow it adds or changes: source → what is taken → why → where it is used, each
   `file:symbol`, and an unchecked box per row the author ticks after checking it. In the shared
   audience's slice each row also names the audiences it affects. The audience's reviewer approves
   these tables. An `agent` slice says instead what
   proves it (verification, CI, the AI reviewer) and that its review question is "it matches its
   sentence".

Then the template's sections: what changes and how it was verified, then **Review focus** — the file
to read first, two or three questions this slice's reviewer answers, and the generated files the
reviewer may skip. Claims from the original PR are carried only into the slices they concern, marked
as taken from it. They are the developer's own PRs: `slice publish` writes them, and the developer
runs it after seeing the exact text (global instructions → Publishing).

## Draft until checked

`slice publish` opens every PR as a draft. The author checks each data-flow row, then marks the
stack ready; a project's AI reviewer that skips drafts runs only from then on, once per slice.

## Review fixes, merging, retro

- **Review fixes after publishing.** In the clone that holds the slice branches (the manifest's
  `source`), commit the fix on the branch of the slice that owns it, with its trailer and the
  project's subject, then `git switch --detach`: restack refuses to move a checked-out branch. Then
  `slice restack --manifest <manifest> --verify '<command>' --setup '<setup>'
  --message '<project subject, {below} into {branch}>'`: it takes in commits pushed to the PRs
  meanwhile, merges each slice into the one above and verifies every tip; nothing moves on a
  conflict or a failure. With `--verify` it writes the new `sha`s into the manifest; `slice publish`
  refuses any other commit, so never edit a `sha` by hand to get past that. Per slice it reports
  whether its own diff (against the slice below) changed from the published one: only those slices go back to their reviewer and the AI reviewer;
  a slice that was only merged up keeps its review. Report that list at the stop. The stop is the
  same as step 7, with the same one `slice publish` command: a rerun pushes fast-forwards only and
  retitles the open PRs. Merging, not rebasing, keeps every
  published commit and needs no force. Never rerun `slice build` on a published stack: it would
  replace every branch. The **Rebase stack** button on github.com commits unsigned, as whoever
  clicked it.
- **Manifest safety.** Run one writer per manifest on a filesystem with advisory locking.
  Writers share a persistent empty `<manifest>.lock` file. Leave it in place.
  Keep the manifest unchanged until the command exits. On a conflict, check the reported branch
  and PR changes against GitHub and the local clone before retrying. Saving the result cannot
  roll back a push, PR edit or branch move.
- **Stack coverage.** An incomplete status exits with an error. Compare the manifest with the
  active stack, accounting for already merged PRs. Resolve missing PRs or inconsistent positions
  before publishing.
- **Merging** belongs to the developer. Merge bottom first after full stack approval.
  After a squash merge the developer runs `gh stack sync` to rebase the remaining slices.
  Before republishing, preview and publish check each recorded PR by number, head and base.
  If a PR closed, merged or changed branches, stop and reconcile the remaining stack with
  the developer before preparing a new manifest. Never recreate a merged slice.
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
