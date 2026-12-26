# Glossary

One line per workflow term, in our own words, with the file that owns the full definition. Skills
use these terms as written here; a skill that needs more than the line points to the owner instead
of defining the term again.

## Routing and models

| Term | Meaning | Owner |
|---|---|---|
| stage skill | The one `wf-*` skill that decides what a task may do: plan, implement, debug, review, ticket, retro | `ai-workflow` → routing table |
| engineering practice | What holds in any language: framing, consumers, data and contracts, tests, SOLID, project knowledge | `engineering` |
| specialised skill | A developer's own skill about a framework, tool, platform or field, loaded beside the stage skill when its row in the index matches | `docs/local-skills.md`; decision 0028 |
| capability class | A model tier named by what it must do — FRONTIER_REASONING, STRONG_GENERAL, FAST_ROUTINE — mapped to concrete models only in the adapters | `ai-workflow/references/model-policy.md` |
| run mode | `interactive` (the developer is waiting or the work needs a device or back-and-forth) or `background` (independent, command-verified, decision-free) | `wf-plan` → Phase 3; adapter → Run modes |
| adapter | The one file per runtime that maps capabilities, models, subagents and the browser to that runtime's tools | `adapters/<runtime>/runtime.md` |
| local overlay | The private repo at `local/` with memory, project layers, company standards and personal settings; never copied into the public tree | `global/AGENTS.md` → Local overlay |
| project layer | Always-on rules and project skills for one repo, kept in the overlay | `global/AGENTS.md` → Project layer |

## Planning

| Term | Meaning | Owner |
|---|---|---|
| plan | The single disposable file a planned task may have; corrected in place, deleted by the developer, never staged | `ai-workflow` §4; decision 0001 |
| BR row | A row in a plan's §3 Business rules: one business branch, its expected behaviour and its source | `wf-plan` → Phase 3 |
| stop condition | A point where the implementer must stop and ask: every unverified fact and every place the code may differ from the plan | `wf-plan` → Phase 3 |
| slice | One pull request of a stack: one cohesive change, merge-safe alone, tagged on every commit with a `Slice: <n>-<slug>` trailer | `pr-stack` → §1 |
| Slice map | The plan's §4a: the slices bottom first, each with kind, audience, review level, one sentence, exposure and why it is safe alone | `pr-stack` → `references/planned-stack.md` |
| review level | Who must read a slice: `human` for a `business` slice, whose data flow its audience's reviewer approves; `agent` for `refactor`, `tests` and `cleanup`, covered by verification, CI and the AI reviewer | `pr-stack` → Shape of a stack |
| audience | The reviewers of one part of the code (a shared core, a platform); a `business` slice is one decision unit, and a unit that touches two audiences is cut by audience | `pr-stack` → Shape of a stack |
| exposure | How users see a slice: `dark`, `flagged` or `live` | `pr-stack` → §2 |
| expand → migrate → contract | Add beside the old, move consumers, remove the old last — the order that keeps every slice merge-safe | `pr-stack` → §2 |
| slicer | `pr-stack/scripts/slice`: builds the stack from slice-tagged commits and verifies every slice alone | `pr-stack` → `references/planned-stack.md` |
| restack | `slice restack`: merges each published slice into the one above after a review fix and verifies every tip; the developer's republish pushes fast-forwards only; reports which slices' own diffs changed and need review again | `pr-stack` → `references/after-publish.md` |
| Review focus | The part of a slice's PR body that names the file to read first, the reviewer's questions and the generated files to skip | `pr-stack` → `references/after-publish.md` |
| scope fields | The per-step facts the developer sizes work from: change type, files, diff size, consumers, platforms, unknowns, people, tests | `wf-plan` → Phase 3 |

## Review and retro

| Term | Meaning | Owner |
|---|---|---|
| change scenario | A change named by the task, plan, ticket or history, with the places it has to touch; what a design finding needs instead of a failing input | `engineering` → `references/solid.md`; decision 0027 |
| cold review | A review in a context that did not write the change and holds only task facts and source references | `wf-review` → Independence; adapter → Cold reviewer |
| Spec axis | The second cold reviewer, for `high` changes, that checks the diff against acceptance criteria and BR rows only | `wf-review` → Spec axis |
| risk tier | `high`, `medium` or `low`: how many reviewers a change gets, computed from its paths and the project's risk list | `wf-review` → Depth by risk; `scripts/risk-tier` |
| review engine | The runtime's built-in code-review command, used report-only for the bug hunt | adapter → Review engine |
| severity | P0–P3 by impact if shipped, not by size of the fix | `wf-review/references/review-contract.md` → Severity |
| kind | What a finding's fix is — architecture, security, contract, complex, mechanical, other — used to route the fix | `review-contract.md` → Severity |
| finding cause | Why an accepted finding happened: `model`, `skill`, `plan`, `spec` or `check` | `wf-retro` → Step 1 |
| automated check | A deterministic gate — lint rule, type, test, hook, permission deny — as opposed to a model's review | `docs/writing-for-agents.md` → Match the form to the failure; `wf-retro` → `check` |
| reader questions | The clarity pass over a change: purpose, conditions, guards, parameters, layers, names, comments — each answered from the code first, reported apart from findings and without severity | `wf-review/references/reader-questions.md` |
| review lessons | The project memory file with one row per rule learned in reviews, read before planning, implementing and reviewing | `wf-retro` → Step 3 |
| takeover check | A cold reader explains the finished change from the code alone and places the next change; what misled it is a gap in the code | `wf-review/references/takeover-check.md` |
| behaviour change | An existing function whose outcome differs after the change for at least one input, with its callers followed to what the user sees | plan template §3; `wf-implement` → Phase 2 |
| decisions memory | The project memory file with one row per decision a later reader would question: reason, rejected option, when to look again | `wf-retro` → Step 3 |
| implementation log | The project memory file with one row per reviewed task: implementer, findings by cause, verdict | `wf-retro` → Step 2 |

## Writing for agents

| Term | Meaning | Owner |
|---|---|---|
| pointer | A line that names material outside the context and says when to reach it | `docs/writing-for-agents.md` → Pointers and descriptions |
| primary bias | The default shortcut a skill exists to correct, stated in its first line | `docs/writing-for-agents.md` → Primary bias to correct |
| rule class | default, decision-changing, conflict-resolver, micro-decision, trigger, checklist-only, framing — decides what may be cut | `docs/writing-for-agents.md` → Rule classes |
| red loop | One command that fails on this bug and will pass once it is fixed | `wf-debug` → Phase 1 |
