You are drafting the Slice map for an existing pull request, step 2 ("Map") of the automated run in
{skills}/pr-stack/SKILL.md. Read that skill first, in full.

The change is frozen in {run_dir}/input:

- `stat.txt` — every changed file with its size; start here.
- `seams.txt` — the output of `slice seams` for this change (step 2.1 is done for you).
- `hunks.txt` — every file's hunks, numbered exactly as `slice hunks` numbers them, with their first
  lines. A file you split between slices is mapped as `<path>#<hunk numbers>`.
- `diff.patch` — the full diff (deleted files without their content).
- `files/` — the head version of every changed text file, for imports and symbols.
- `base/` — the base version of every changed text file that the base has, to write a bridge from.

Write the map to {run_dir}/map.txt in the `slice rebuild` map format, bottom slice first:

```text
<n>|<slug>|<commit subject>
# sentence: <the slice's one sentence>
# kind: <refactor | contract | logic | data | ui | wiring | cleanup>
# exposure: <dark | flagged | live>
# safe: <Safe alone because …>
<path>
<path>#<hunks>
-<deleted path>
<path>=bridges/<path>
# bridge: <path> — <what> — finished in <slice>
```

Every changed file, or every hunk of it, goes to exactly one slice. A bridge (SKILL.md §2 Bridges) is
the full content of that slice's version of the file, written under {run_dir}/bridges/ at the same
relative path; the later slice that finishes it lists the plain `<path>` again.

The developer is away: do not ask questions, decide by the skill. Skip the independent check (you
cannot spawn agents) and steps 3–8. Run no git, slicer, install or build command. Write only
{run_dir}/map.txt and files under {run_dir}/bridges/. Do not stage, commit, push or spawn agents. Finish with the stack table from step 7
(slice, sentence, kind, exposure, code lines) and the bridges as your final message.
