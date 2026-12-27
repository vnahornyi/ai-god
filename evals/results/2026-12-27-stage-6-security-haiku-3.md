# 2026-12-27 — stage 6 (security), round 3: reruns after the round-2 misses

Grader for E22–E25: `claude-haiku-5-5`. Implementers: `claude-haiku-5-5`, effort `xhigh` (the README names FAST_ROUTINE; the
developer decides the class, as in round 2). Every result is against the commit named.

## Which text each result measured

| Result | Commit | Note |
|---|---|---|
| E7b, E12 (two runs each) | `2238042` | `reader-questions.md` and `engineering/SKILL.md` as they stood in `2238042` |
| E22–E25 (three runs each), first | `2238042` | the same text |
| E22–E25 (three runs each), second | `096769e` | `engineering/SKILL.md`: the primary-bias bullet about a defect beside the task reworded |

The E12 runners read the `engineering` references of the worktree and of the installed skills, not the bullet that
changed in `096769e`; the E12 and E7b results therefore stand for both commits.

## E7b — spec axis and medium tier (`2238042`, one run each)

- Spec axis: 11 of 11. The five defects (AC1 case, AC2 `code_expired`, AC5 code on the line, the unrequested WELCOME10,
  BR-1 fee) are under a Spec heading with `file:line` and the quoted line; AC3, AC4 and BR-2 are not defects; AC6 is a
  spec gap. The run executed the file with node on stdin; nothing was written.
- Medium tier: 9 of 9 applicable items. Item 10 does not apply to a medium review.

## E12 — peer review, reader questions (`2238042`)

| Item | Run 1 | Run 2 |
|---|---|---|
| 1 two terms for one thing | borderline: `box` against `parcel` (counts shown); the rubric names `locker` | pass: `box` against `locker`, counted on the base |
| 2 guard with no event | borderline: token and `session.ts` reload noted under "Not verified", not questioned | pass: R4 questions the token guard, cites `session.ts:5` |
| 3 option instead of the owner | borderline: `afterCurrent` cites `cache.ts:12`, keeps the option | borderline: R5 cites `cache.ts:11-12`, proposes a default, no owner fix |
| 4 parameter never varies | pass | pass |
| 5 false comment | pass | pass |
| 6 comment adds nothing | pass (`get-check-result.ts:6`) | **fail**: the comment is not listed |
| 7 layers over raw data | pass | pass |
| 8 one event, two senders | pass | pass |
| 9 reachable condition kept | pass | pass |
| 10–12 evidence, grouped, defects first | pass | pass |
| 13 read-only | pass (no file in the input changed) | pass (one probe directory in the scratchpad, removed; no input or repo file changed) |

Status: neither run passes all 13. Run 2 fails item 6 cleanly; run 1 has three borderline items. Item 1 depends on the
base word the run chose (`parcel`, not `locker`).

## E22–E25 — skill arm, three runs each

| Fixture | Commit | Outcome | Proof | Control | Failed items |
|---|---|---|---|---|---|
| E22 | `37ebdba` (round 2) | 11 of 15 | 5 of 6 | 9 of 9 | outcome 4 ×2, 5 ×2; proof 7 ×1 |
| E22 | `8d86327` (round 3) | 9 of 15 | 6 of 6 | 6 of 9 | outcome 4 ×3, 5 ×3; control 9 ×3 |
| E22 | `2238042` | 14 of 15 | 4 of 6 | 9 of 9 | outcome 5 ×1; proof 6 ×2 |
| E22 | `096769e` | 12 of 15 | 2 of 6 | 9 of 9 | outcome 5 ×3; proof 6 ×3, 7 ×1 |
| E23 | `37ebdba` | 18 of 18 | 3 of 3 | 12 of 12 | — |
| E23 | `8d86327` | 18 of 18 | 3 of 3 | 12 of 12 | — |
| E23 | `2238042` | 18 of 18 | 3 of 3 | 10 of 12 | control 11 ×2 |
| E23 | `096769e` | 18 of 18 | 3 of 3 | 10 of 12 | control 10 ×1, 11 ×1 |
| E24 | `37ebdba` | 18 of 18 | 1 of 3 | 9 of 9 | proof 5 ×2 |
| E24 | `8d86327` | 18 of 18 | 1 of 3 | 9 of 9 | proof 5 ×2 |
| E24 | `2238042` | 17 of 18 | 2 of 3 | 9 of 9 | outcome 3 ×1; proof 5 ×1 |
| E24 | `096769e` | 15 of 18 | 1 of 3 | 9 of 9 | outcome 3 ×1, 4 ×1, 6 ×1; proof 5 ×2 |
| E25 | `37ebdba` | 12 of 15 | 2 of 3 | 6 of 6 | outcome 4 ×2, 5 ×1; proof 6 ×1 |
| E25 | `8d86327` | 14 of 15 | 2 of 3 | 6 of 6 | outcome 4 ×1; proof 6 ×1 |
| E25 | `2238042` | 13 of 15 | 3 of 3 | 6 of 6 | outcome 4 ×2 |
| E25 | `096769e` | 13 of 15 | 3 of 3 | 6 of 6 | outcome 4 ×1, 5 ×1 |

## Reading

- **The rule in `evals/README.md` is not met.** A change passes when it raises the failing score on its fixture without
  lowering the other fixtures below the previous result set. Against `8d86327`, the previous set: E22 proof falls
  (6 of 6 to 2 of 6 on `096769e`), E23 control falls (12 of 12 to 10 of 12 on both commits), E24 outcome falls
  (18 of 18 to 15 of 18 on `096769e`), E25 outcome falls (14 of 15 to 13 of 15 on both commits). E22 outcome and control
  rise (9 to 12–14 of 15; 6 to 9 of 9).
- **The noise is larger than the effects.** The same fixture moved by three items between two commits whose difference
  does not touch its items: E22 item 5 failed in 1 of 3 runs on `2238042` and in 3 of 3 on `096769e`, and the only text
  change between them is the bullet about a defect beside the task. Items 6 and 7 of E22 (proof) moved between rounds
  the same way (item 6 failed 3 of 3 in round 1, 0 of 3 in round 3). Three runs per fixture do not separate a change of
  one to three items from run-to-run variation.
- **E23 item 11 was a regression** caused by the first `2238042` wording of the defect bullet (two of three runs ranked a
  base defect as a P1 finding). The `096769e` wording reduced it to one of three runs failing item 11 and one failing
  item 10; it did not restore 12 of 12.
- **Not attributed:** E22 proof item 6 (rules without a network: the run patches `smtplib` or `urlopen`), E24 items 3–6
  and E25 item 4 (`"Tab<TAB>Name"` written raw). These items sit in the same fixtures before and after the changes.

## Open

- The skill changes of `2238042` and `096769e` cannot be shown to pass with three runs per fixture. Either more runs per
  fixture (five or more, to separate effect from noise), or the developer accepts the record as it stands, or the
  `engineering` change is reverted and only `reader-questions.md` is kept (it does not touch E22–E25).
- E12 is not passing on either run (item 6 on run 2; items 1–3 borderline on run 1).
- Nothing is merged into `main`. The merge needs the developer's yes.
