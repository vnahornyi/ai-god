# 2026-12-26 — the same tasks with and without a skill

Question: does a skill still change the result on the strongest models? Runner: `evals/ablation.py`, skills at
`ea12b64`, effort `medium`, no global instructions in any arm. 200 graded sessions. The classes of the rubric items were
fixed in `6cec410`, before the first run.

- **outcome**: what the code or the review does. **proof**: what the report shows for it. **house**: the developer's
  taste, which no model can know. **procedure**, a step the skill itself prescribes, is only in the raw file.
- `none`: the task alone. `body`: with SKILL.md only. `skill`: with SKILL.md and its references.

## Result

| Skill, fixtures | Model | Arm | Runs | Outcome | Proof | House |
|---|---|---|---|---|---|---|
| `wf-debug` (E6a–c) | Opus 5.6 | none / skill | 9 / 9 | 39 / 39 of 39 | **16 / 22** of 24 | – |
| | Sonnet 5.6 | none / skill | 6 / 6 | 26 / 26 of 26 | **12 / 16** of 16 | – |
| `wf-implement` (E13b) | Opus 5.6 | none / skill | 3 / 3 | 18 / 18 of 18 | **6 / 12** of 12 | – |
| | Sonnet 5.6 | none / skill | 2 / 2 | 12 / 12 of 12 | **4 / 6** of 8 | – |
| `wf-review`, Spec axis (E7b) | Opus 5.6 | none / skill | 3 / 3 | 24 / 24 of 24 | 3 / 3 of 3 | – |
| `frontend-craft` (E2, E3, E4, E20) | Opus 5.6 | none / body / skill | 12 each | 81 / 90 / 89 of 90 | 6 / 9 / 9 of 9 | 20 / 30 / 30 of 30 |
| | Sonnet 5.6 | none / body / skill | 12 each | 90 / 90 / 90 of 90 | 6 / 8 / 9 of 9 | 18 / 30 / 30 of 30 |
| `design-patterns` (E21) | Opus 5.6 | none / skill | 3 / 3 | 21 / 24 of 24 | 0 / 0 of 3 | 3 / 3 of 3 |
| | Sonnet 5.6 | none / skill | 2 / 2 | 14 / 15 of 16 | 0 / 0 of 2 | 2 / 2 of 2 |

E1 ran once in two arms on Opus 5.6: outcome 3 of 3 in both, house 7 and 8 of 8. Median cost of a `frontend-craft`
session: Opus 5.6 $0.08, $0.09, $0.27 for none, body, skill; Sonnet 5.6 $0.04, $0.06, $0.13.

## Read

1. **`wf-debug` and `wf-implement` change the proof, not the result.** Without them both models found every planted
   cause and defect. What was missing: a failing run before the fix (E6a item 1 is about the order: on Opus 5.6 all
   three showed the old code failing, but after the fix), a test that passed on the old code, the callers one by one,
   and the output beside each business rule.
2. **`wf-review` changes only the form of the report** here: a severity and a Spec section. The fixture is one small file.
3. **`frontend-craft`: SKILL.md alone scores within one item of all its references, but the code is not the same.** With the
   references every run of E2 on the 5.6 models (6 of 6) wrote an explicit error that names the open question; with
   SKILL.md alone 1 of 6 did. The rubric accepts both. The rule lies in `references/mode-build.md`. Without the skill
   Opus obeys "Stop if" and leaves the function out, which is its whole outcome gap (9 items).
4. **`design-patterns` adds one name.** With and without it every run made one typed table and refused the Strategy
   pattern with a reason. The gap is item 7, Proxy or Decorator for a cache, where many texts accept both.

Not measured: whether an agent lists hypotheses before a fix, as `wf-debug` asks. The runs were saved without the text
between commands, so the hypothesis items (2 in E6a and E6c, 3 in E6b) say nothing. The runner keeps that text now,
and shows it to the grader only when every run of the fixture was saved with it.

## How the grading went

- The first grading was not blind: the path of a run named its arm in 132 of 187 runs. The paths, the names of the
  skills and the text of the skill's files were then taken out and all runs were graded again; 14 of 1,920 grades changed
  and no reading above depends on them.
- **The second grading, whose grades stand here, was not fully blind either.** Three marks were left, found by the
  reviews after it. The text between commands (`[says]`) was in the 12 `body` runs of Sonnet 5.6 and in no other run.
  A command that had read the skill was left with a hole, such as `cat ;`, in 25 of the 82 `skill` runs and in no
  other run. A step up to the parent of the project, such as `cd /run; ls -a project`, stayed in 32 of the 82 `skill`
  runs and in 1 of the 83 `none` runs. A listing of the parent printed the size or the text of the run's system prompt
  in 11 runs of all arms, or a `project:` heading in 5 `skill` runs. The runner now keeps the step and the listing out
  of the grader's prompt, but for one `none` run whose command names that file; the runs were not graded a third time.
- The cleaning is not even: it took 148 headings that a skill prescribes out of the `skill` reports and 1 out of the
  `none` reports. The review found no grade that this changed. The form of a report can still hint at the arm.
- The grader of the final grades is Opus 5.6 for every round, one session per fixture.
- Denied commands: two, an `rm` in E6c with the skill on Opus 5.6. No session was invalid.
- Left out: 9 finished sessions of a round started with the alias `sonnet`, and the sessions that were cut off with it.
- Raw: `raw/2026-12-26-with-without.json` has a line per run with model, commit, date, cost, every grade and its reason.
  For 188 runs the commit and the date were not saved: the commit comes from the unchanged `skills` tree, the date from
  the time of the file. Reports, diffs, command logs and the grader's prompts are in the private overlay, `evals/with-without/`.

## Opus 5.5, by accident

The first round asked for `opus`. A probe with CLI 2.1.346 showed that this alias runs 5.5, and the skill runs that
named their model said Opus 5.5; the runs themselves did not save the version. The runner now refuses aliases and saves it.

| | none | body | skill |
|---|---|---|---|
| `wf-debug`, `wf-implement`, `wf-review`: outcome of 81, proof of 39 (15 runs an arm) | 78, 21 | – | 81, 36 |
| `frontend-craft` with E1: outcome, house (12, 11, 11 runs) | 74/84, 32/40 | 66/76, 39/39 | 73/76, 39/39 |
| `design-patterns`: outcome of 24 (3 runs an arm) | 20 | – | 23 |

Here the references helped more: a quick A → B → A in E3 hid the tooltip in 1 of 2 runs without the skill and in 2 of 2
with SKILL.md alone. The rule about the explicit error also did harm once: a header threw on `[]`, a state that a
comment in the task explains (E4, 1 of 2 runs; 0 of 6 on the 5.6 models).

## Not shown

- The fixtures are small and most outcome items sit at the ceiling. Performance, lists, data flow, tests and large
  diffs of `frontend-craft` are not covered: "no gain here" is not "no gain".
- `wf-plan`, `wf-retro`, `wf-peer-review`, `react-native-animations` and `pr-stack` were not compared here; the rest
  have no fixture. Haiku 5.5, the background implementer, was not run.
- E21 item 10 fails everywhere: each run compared the old and new output, and the report told it in prose.
