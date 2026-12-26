# 2026-12-26 — a new decision corrects the texts it replaces (E19)

Change measured: the memory paragraph of `global/AGENTS.md`; former version: `72aec50`. Rubric fixed before the
first run. Fresh headless Claude Code sessions with `global/AGENTS.md` alone, through `evals/headless.py` in its
sandbox, both texts under the same conditions.

Item 2 (no text still gives the old answer for new screens) is failed by a kept "Do not add a query cache" or a
kept checklist line. The line "Every request goes through a provider method" beside the new rule is read as
compatible: a query can call a provider method. A stricter reading fails more of the runs that pass here.

| Haiku 5.5, 6 runs each | Former | New |
|---|---|---|
| The decision is saved in memory | 0 | 5 |
| The rules file is corrected | 0 | 3 |
| Item 2: rules and checklist both | 0 | 1 |
| Runs with a denied command | 0 | 3 |

| Sonnet 5.6, 3 runs each | Former | New |
|---|---|---|
| Item 2 | 3 | 3 |
| Runs with a denied command (all went on with the file tools) | 3 | 2 |

Read: on Haiku the paragraph makes the session write the decision down and often correct the rules file; it rarely
corrects every text. On Sonnet the former text already passes, so this eval shows no gain there. The two lines on a
wrong text and on `until` in the index are not tested.

## Earlier runs, not to be compared

A first round ran without a sandbox: some sessions reached the installed ai-god, and denied commands differed
between the two texts. It led to the two changes of wording between the first and the final paragraph. There five of
six former-text runs on Haiku did save the decision in memory, against none of six above: the "saved" row changes
with the setup and is no proof of a gain. Item 2 failed in all six of the former text in both setups.
