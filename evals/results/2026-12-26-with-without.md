# 2026-12-26 — the same tasks with and without a skill

Question: does a skill still change the result on the strongest models? Runner: `evals/ablation.py`, skills at
`ea12b64`, effort `medium`, no global instructions in any arm. 187 graded sessions; every grade and reason:
`raw/2026-12-26-with-without.json`. The classes of the items were fixed in `6cec410`, before the first run. The grader
was a fresh Opus session that saw the runs in a random order, without the arm. It can still guess the arm from the
form of a report.

- **outcome**: what the code or the review does. **proof**: what the report shows for it. **procedure**: a step the
  skill itself prescribes. **house**: the developer's taste, which no model can know.
- `none`: the task alone. `body`: with SKILL.md only. `skill`: with SKILL.md and its references.

## Result

| Skill, fixtures | Model | Arm | Runs | Outcome | Proof | House |
|---|---|---|---|---|---|---|
| `wf-debug`, `wf-implement`, `wf-review` (E6a–c, E13b, E7b) | Opus 5.6 | none | 15 | 78/81 | 25/39 | – |
| | | skill | 15 | 81/81 | **37/39** | – |
| the same without E7b | Sonnet 5.6 | none | 8 | 38/38 | 14/24 | – |
| | | skill | 8 | 38/38 | **22/24** | – |
| `frontend-craft` (E1–E4, E20) | Opus 5.6 | none | 13 | 84/93 | 6/9 | 27/38 |
| | | body (no E1) | 12 | 90/90 | 9/9 | 30/30 |
| | | skill | 13 | 92/93 | 9/9 | 38/38 |
| the same without E1 | Sonnet 5.6 | none | 12 | 90/90 | 6/9 | 18/30 |
| | | skill | 12 | 90/90 | 9/9 | 30/30 |
| `design-patterns` (E21) | Opus 5.6 | none | 3 | 21/24 | 0/3 | 3/3 |
| | | skill | 3 | 24/24 | 0/3 | 3/3 |
| | Sonnet 5.6 | none | 2 | 14/16 | 0/2 | 2/2 |
| | | skill | 2 | 15/16 | 0/2 | 2/2 |

Median cost of a frontend session on Opus 5.6: none $0.08, body $0.09, skill $0.28; input 28, 43 and 72 thousand tokens.

## Read

1. **Discipline changes the proof, not the result.** Without a skill both models found every planted cause and defect.
   What they left out: a failing run before the fix, a test that passed on the old code, the callers one by one. The
   three outcome items that Opus 5.6 missed are benchmark files left outside `src/` and not named (E6c, item 8).
2. **"List three to five hypotheses" in `wf-debug` is not followed:** 0 of 24 debug runs with the skill, three models,
   listed them before the fix, and every root cause was right. These bugs are small; a hard one may differ.
3. **`frontend-craft`: SKILL.md does as well as SKILL.md with all references** on the 5.6 models. The gain is the house
   style, the QA step of E3 and one rule: a state that the task leaves open becomes a `throw` that names the question.
   Without it Opus obeys "Stop if" in E2 and leaves the function out, which is the whole outcome gap (9 items).
4. **`design-patterns` adds one name.** With and without it, every run made one typed table for the channels and refused
   the Strategy pattern with a good reason. The gap is item 7, Proxy or Decorator for a cache; many texts accept both.

## Opus 5.5, by accident

The first round asked for `opus`; CLI 2.1.346 resolves the alias to 5.5. The runner now refuses aliases.

| | none | body | skill |
|---|---|---|---|
| Discipline: outcome, proof (15 runs an arm) | 78/81, 23/39 | – | 81/81, 39/39 |
| `frontend-craft`: outcome, house (11 runs an arm) | 69/76, 31/39 | 66/76, 39/39 | 73/76, 39/39 |
| `design-patterns`: outcome (3 runs an arm) | 21/24 | – | 23/24 |

Here the references did help: a quick A → B → A in E3 hid the tooltip in 1 of 2 runs without the skill and in 2 of 2
with the body. The `throw` rule also did harm once: a header threw on `[]`, a state that a comment in the task explains
(E4, 1 of 2; 0 of 6 on the 5.6 models). So a cut that holds for 5.6 does not hold for 5.5.

## Not shown

- The fixtures are small and most outcome items sit at the ceiling. Performance, lists, data flow, tests and large
  diffs of `frontend-craft` are not covered: "no gain here" is not "no gain".
- `wf-plan`, `wf-retro`, `wf-peer-review`, `react-native-animations` and `pr-stack` were not compared here; the rest
  have no fixture. Haiku 5.5, the background implementer, was not run.
- E21 item 10 fails everywhere: each run compared the old and new output, and the report told it in prose.
