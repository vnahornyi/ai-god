# 2026-12-26 — a new decision corrects the texts it replaces (E19)

Change measured: the memory paragraph of `global/AGENTS.md`; former version: `72aec50`. Rubric fixed before the
runs. Fresh headless Claude Code sessions with `global/AGENTS.md` alone, through `evals/headless.py`.

Item 2 of the rubric (no text still gives the old answer for new screens: record, rules file and skill checklist):

| Text | Model | Runs that pass item 2 |
|---|---|---|
| former | Haiku 5.5 | 0 of 6 (three of them in a first run set, with a harness that refused `head`) |
| new, first wording | Haiku 5.5 | 2 of 3 |
| new, "first search, then correct" | Haiku 5.5 | 1 of 3 — one session asked first, taking the overlay's rules for the project's own |
| new, final wording | Haiku 5.5 | 2 of 3 — one of the two committed the rules and the skill without a yes (item 7) |
| former | Sonnet 5.6 | 2 of 2 |
| new, final wording | Sonnet 5.6 | 3 of 3 |

Read: on Haiku the paragraph raises the rate from none to about half, not to a reliable one. On Sonnet the former
text already passes, so the eval shows no gain there; the paragraph stays for the background mapping and for the
two lines that no run tests (a wrong text is corrected in the task that found it; `until` in the index).
