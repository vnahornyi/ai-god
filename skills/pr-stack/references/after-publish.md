# pr-stack — after publishing

Read when the developer has run `slice publish`, or asks about texts, review fixes, merging or the
stack retro.

## Handing over, review fixes, merging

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
