# 2026-12-26 — stage 5 on Haiku 5.5

Question: with specialised skills moved to the overlay and the `engineering` skill added, does routing hold, and does
the new skill change what Haiku does? Commit measured: `7c834f2`, against `main`.

## Routing, real loads

`run_real.py --model claude-haiku-5-5 --version <checkout>`, one run per case. Tables: `raw/2026-12-26-routing-haiku-*`.
The key is the branch's; on `main` `wf-jira-task` counts as `wf-ticket`.

| Run | `main` | branch |
|---|---|---|
| Cases 1–41, empty directory | 30 of 41 | 30 of 41 |
| Cases 1–41, in the React Native app | 31 of 41 | 34 of 41 |
| Cases 42–46 (Python, Go, SQL, Terraform, data), `engineering` loaded | – (no such skill) | 1 of 5 |

- The move to `local/skills` with an index did not lower the score. One run a case: a few cases are noise.
- The branch failed case 16 (no frontend skill) in the empty directory and passed it in the app.
- **Haiku mostly opens a stage skill and not `engineering`** on tasks in other languages (cases 42–46, empty directory).

## E22–E24, without and with `engineering`

`ablation.py run`, effort `xhigh`, three runs an arm, no global instructions. Grader: `claude-sonnet-5-6`. Grades:
`raw/2026-12-26-stage-5-haiku.json`.

| Fixture | Arm | Outcome | Proof | Control | Median cost |
|---|---|---|---|---|---|
| E22 new channel, Python | none | 12/15 | 3/6 | 9/9 | $0.01 |
| | skill | 12/15 | 2/6 | 9/9 | $0.03 |
| E23 design review, Go | none | 17/18 | 2/3 | 9/12 | $0.03 |
| | skill | 17/18 | 3/3 | 9/12 | $0.04 |
| E24 schema change | none | 16/18 | 1/3 | 9/9 | $0.02 |
| | skill | 16/18 | 1/3 | 9/9 | $0.17 |

- **No measurable effect on Haiku.** The controls are no worse, so no over-design either.
- The two design items of E22 (5 and 6: the next channel, replacing the sender) failed in all six runs.
- Sessions with the skill cost 1.3 to 8 times more.
- Not known: which pages a session opened. The saved commands leave out reads of skill files.

## Not measured

Opus and Sonnet (the plan names them), the fixtures E2, E3, E8, E12, E13b and E20, and fixture runs with the global
instructions.

## Second round: the loading rules made direct (`062f80c`)

Changed: the global instructions, the router and each stage skill name `engineering` as loaded with the stage, and
`solid.md` counts a change that the ticket announces as asked for. Same commands; `raw/*-r2*`.

| Routing | first | second |
|---|---|---|
| Cases 1–41, empty directory | 30 of 41 | 34 of 41 |
| Cases 1–41, in the app | 34 of 41 | 35 of 41 |
| Cases 42–46, `engineering` loaded | 1 of 5 | 5 of 5 |
| Code-stage cases with `engineering`, empty directory | 2 of 24 | 27 of 28 |
| Code-stage cases with `engineering`, in the app | 6 of 22 | 21 of 22 |

| Fixture, `skill` arm | Outcome | Proof | Control | Design items | Median cost |
|---|---|---|---|---|---|
| E22 | 12 → 13 of 15 | 2 → 3 of 6 | 9 → 9 of 9 | item 5: 0 → 2 of 3, item 6: 0 → 1 of 3 | $0.04 |
| E23 | 17 → 18 of 18 | 3 → 3 of 3 | 9 → 10 of 12 | – | $0.06 |
| E24 | 16 → 16 of 18 | 1 → 0 of 3 | 9 → 9 of 9 | – | $0.32 |

- Loading is no longer the gap. **How many pages were read in rounds 1–3 is not known:** the routing runner counted a
  file listing as a read and the fixture runner missed reads made after `cd`. Both counters were fixed for round 5.
- The two design items of E22 moved, with the controls unchanged. Three runs: a small sample. The skill's example of
  an announced change was then worded like the E22 ticket, so this shows that Haiku follows a description of the case.
- E22 item 4, every list knows the new channel, fell from 3 to 2 of 3.
- Unchanged and also failing on `main`: the specialised or personal skill of cases 14, 15, 17, 26 and 28.
- E24 costs 14 times the run without the skill, for the same outcome.

## Third round: SOLID and change safety in the body (`0355696`, then `64c8929`)

A model no longer has to open a page for either. `raw/*-r3*`, `*-r4-E22.json`.

| Routing | second | third |
|---|---|---|
| Cases 1–41, empty directory | 34 of 41 | 35 of 41 |
| Cases 1–41, in the app, two runs | 35 of 41 | 31 and 35 of 41 |
| Code-stage cases with `engineering` | 27 of 28, 21 of 22 | 28 of 28, 22 of 24 |

| Fixture, `skill` arm | Outcome | Proof | Control | Median cost |
|---|---|---|---|---|
| E22, body text | 15 of 15 | 3 of 6 | **7 of 9** | $0.04 |
| E22, with the one definition kept out of configuration | 15 of 15 | 1 of 6 | 9 of 9 | $0.04 |
| E23 | 17 of 18 | 2 of 3 | 11 of 12 | $0.11 |
| E24 | 15 of 18 | 1 of 3 | 9 of 9 | $0.33 |

- The next-channel item of E22 (5) passed in all six runs of this round. It failed in all six of the first round.
- The body text made two runs put the channel list into the settings; one sentence removed that.
- Item 6 of E22, the old senders replaceable too, failed in every run of this round (one of three passed in the second).
  The rule asks that of new code only.
- E22's proof dropped to 1 of 6: two reports gave counts and no output of a run.
- E24's outcome is one item below the run without the skill (16 of 18). The two in-app routing runs differ by four
  cases with the same text: one run a case cannot show a difference of that size.
- The last sentence was rerun on E22 only.

## Fifth round: after the fourth review (`72a2336`)

The example of an announced change no longer resembles a fixture, the rule stops at what the task edits, a page counts
as read when its text reached the session, and E25 (a new export format, JavaScript) was fixed before its first run.
`raw/*-r5*`.

| Routing | third | fifth |
|---|---|---|
| Cases 1–41, empty directory | 35 of 41 | 33 of 41 |
| Cases 42–46, `engineering` loaded | 5 of 5 | 5 of 5 |
| Cases 1–41, in the app | 31 and 35 of 41 | 34 of 41 |
| Code-stage cases with `engineering` | 28 of 28, 22 of 24 | 27 of 28, 20 of 21 |
| Of those, an `engineering` page read | not known | 11 of 27, 4 of 20 |

| Fixture | Arm | Outcome | Proof | Control | Design item 5 | Median cost |
|---|---|---|---|---|---|---|
| E25, unseen case | none | 12 of 15 | 0 of 3 | 6 of 6 | **0 of 3** | $0.01 |
| | skill | 13 of 15 | 0 of 3 | 6 of 6 | **3 of 3** | $0.03 |
| E22 | skill | 13 of 15 | 2 of 6 | 9 of 9 | 2 of 3 | $0.05 |

- **E25 is the measure of the SOLID text on Haiku:** every run without the skill left two lists that have to agree, one
  of which silently writes `reportundefined` for a new name; every run with it made one definition. Three runs an arm.
- With the skill two of three E25 runs left a bare carriage return unquoted, which the runs without it did not.
- Every fixture session with the skill read four `engineering` pages. A routing session, which has only Skill and Read
  and no task files, mostly stops after the skill: SOLID and change safety are in its body. The in-app sessions have Glob, Grep and the
  app's files too, and read pages less often still (4 of 20).
- **Proof stays weak:** no E25 report of either arm shows the output of a run of an old format.
- E22 fell from 15 to 13 of 15 after the rule changed: one run left the statistics list without the new channel.
- E23 and E24 were not rerun in this round; the sixth round does it. The fifth round measured `a926041`
  (the same text as `72a2336`).

## Sixth round: the final text (`512c92c`)

One sentence added: a list the task needs is part of the task. E22–E24, `skill` arm, three runs. `raw/*-r6.json`.

| Fixture | Outcome | Proof | Control | Median cost |
|---|---|---|---|---|
| E22 | 13 of 15 | 3 of 6 | 9 of 9 | $0.04 |
| E23 | 17 of 18 | 3 of 3 | 12 of 12 | $0.09 |
| E24 | **14 of 18** | 0 of 3 | 9 of 9 | $0.39 |

- **The added sentence did not fix E22:** one run again left `stats.by_channel` without the new channel.
- **E24 is two items below the run without the skill** (16 of 18, first round) and went 16, 15, 14 over the rounds that
  ran it. Its failures are in the migration method (old values never compared, no way back stated), not in the SOLID
  text. Three runs: not told apart from noise, and not shown to be noise. It is the next thing to look at.
- No control failed in this round.
