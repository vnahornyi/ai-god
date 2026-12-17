# pr-stack — reviewing a stacked change

One review per axis for the whole stack, not one per PR or slice. The main reviewer (`wf-review` → Steps:
business logic and bugs) and, when the spec axis applies, the spec reviewer (`wf-review` → Spec axis)
each get the stack's scope, `<base>..<top>`, and the slices in order, each with its branch, its one
sentence, its exposure and its Safe alone because. Every finding names the slice it belongs to. A
reviewer per slice starts again from the shared code each time, so the tokens grow with the number of
slices.

Inside that one review, check each slice against the slice below it:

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
