# pr-stack — reviewing a stacked change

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
`frontend-craft` → [stacked-branches.md](../../frontend-craft/references/stacked-branches.md).
