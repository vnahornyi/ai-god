# Maintaining ai-god

This file is for work on this repo itself. The instructions every session gets, in every repo, are
`global/AGENTS.md`; they still apply here (Git rules, routing, the local overlay).

## One home per meaning

| Meaning | Home |
|---|---|
| Invariants for every runtime | `global/AGENTS.md` |
| What to do and when, agent-neutral | `skills/<name>/` |
| How a runtime does it; concrete model names | `adapters/<runtime>/` |
| Anything private (memory, project layer, company standards, personal settings) | `local/` — its own repo, never copied here |
| Measurements | `evals/` |
| What a version changes for its users | `CHANGELOG.md` |
| Why a settled choice was made; ideas rejected and when to reopen them | `decisions/` |
| Workflow terms | `docs/glossary.md` |

A meaning written in two homes is a bug: keep the one the table names and point to it.

## Before you hand a change over

- `tests/all.sh` passes: the syntax, `bin/lint-skills`, `bin/check-public`, every self-test and every
  scenario. The pre-commit hook runs the two gates; a failure is fixed, never bypassed.
- `main` has moved since you cut the branch → merge it into the branch and run `tests/all.sh` again. After the
  developer's yes this needs a new one only when you had to resolve a conflict.
- A change that a user of this repo notices has its entry in `CHANGELOG.md` → Unreleased.
- A change that adds or removes instruction text reports `bin/token-report` before and after.
- After the yes, merge in the main checkout (how your runtime gets there: its adapter → Worktrees); then
  `install.sh --check` passes.

## Changing a gate, a guard or their tests

- Make a table of the ordinary forms of what it must catch (bare, quoted, next to a dot or a dash, in a file name,
  inside another command) and run it over the table and over real text. One form found says nothing about the class.
  Where it has to tell, describe what is plainly fine and ask about the rest.
- It reads what the action uses, resolved once: the push address and not the fetch address, the checked commit and not
  the name of the branch.
- Before you hand it over, remove each check of every script you touched, in a clone, and see a test fail; a run
  without a change must pass first.

## Changing a skill

- Cite the observed failure (a session, a PR, an `implementation-log` row) or the eval the change
  fixes. A change with neither is not made.
- Adding, renaming or removing a skill updates the `ai-workflow` routing table in the same change;
  `bin/lint-skills` fails on a skill the router does not name.
- Rerun the evals `evals/README.md` names for the files you touched. Never edit a rubric to fit a
  result; add a fixture instead.
- Size limits, enforced by `bin/lint-skills`: frontmatter `name` (equal to the directory) and
  `description` only, description ≤ 1,024 characters (Agent Skills spec); body ≤ 500 lines (Anthropic
  skill-authoring guidance) and ≤ 5,000 tokens, counted as 20,000 characters, because Claude Code
  keeps only the first 5,000 tokens of an invoked skill after compaction. Reference files over 100
  lines open with `## Contents`. Put the rules that matter most at the top of a body.
- How to write and change anything an agent reads: `docs/writing-for-agents.md`. Agent-neutral
  wording: `docs/writing-for-agents.md` → "Agent-neutral skills".
