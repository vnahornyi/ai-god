# pr-stack — reviewing a stacked change

One review per axis for the whole stack, not one per PR or slice. The main reviewer (`wf-review` → Steps:
business logic and bugs) and, when the spec axis applies, the spec reviewer (`wf-review` → Spec axis)
each get the stack's scope, `<base>..<top>`, and the slices in order, each with its branch, its one
sentence, kind, audience, review level, exposure and Safe alone because. Every finding names the slice it belongs to. A
reviewer per slice starts again from the shared code each time, so the tokens grow with the number of
slices.

Check the combined tree against [Migration checks](atomic-merge.md#migration-checks).
Flag a missing migration or an incompatible rollout even if every slice compiles.

Inside that one review, check each slice against the slice below it:

- the diff matches its one sentence; a hunk that serves another slice's purpose is a finding naming
  the slice it belongs to;
- the exposure holds: a path users can reach in a `dark` slice, or an unflagged one in a
  `flagged` slice, is a finding;
- no deletion, rename or narrowed contract below the `cleanup` slices, apart from the two exceptions
  in `SKILL.md` → Hard rules; no client/server removal at all;
- moved code is not added in one slice and deleted in another, and no commit of a `business` slice
  is finished or corrected by a later one;
- tests and snapshots sit in the slice of the code they cover, or in the `tests` slice the project
  layer allows;
- an `agent` slice changes no behaviour; a behaviour change there is a finding naming the
  `business` slice it belongs to;
- each `business` slice holds one audience, and each decision commit's Data flow table matches its
  diff: a flow the diff adds or changes and the table lacks, a row the diff does not support, or a
  shared row that does not name an audience it affects, is a finding;
- the body's Review focus names the main file and the questions, and they match the diff;
- the slicer's `--verify` result and the PR's CI per slice (`slice status`), or the reason they did
  not run.

For a stack built by hand, or one that drifted, verify every parent link first:
[stacked-branches.md](stacked-branches.md).
