# Decisions

Why ai-god is shaped the way it is, so a settled question is not argued again in every session.

A decision gets a record when it is at least one of:

- **hard to reverse** — changing it touches every skill, adapter or the developer's habits;
- **surprising without context** — a newcomer (person or model) would "fix" it back;
- **a real trade-off** — the other option has genuine merit, and we chose against it.

Each record: context, decision, consequences, source — 30 lines at most. A record is changed only
by a new record that names the one it replaces.

`out-of-scope/` holds ideas we looked at and did not adopt, with the condition that would reopen
them. Before proposing one of those again, read its file.

| # | Decision |
|---|---|
| [0001](0001-no-handoff-or-state-files.md) | No handoff, state, segment, review or fixes-plan files |
| [0002](0002-ai-never-pushes.md) | The AI never pushes; commits go through the staged index |
| [0003](0003-styles-are-the-developers.md) | Style values are the developer's unless visual work is assigned |
| [0004](0004-retro-window-of-five.md) | Retro advice uses a window of five tasks per implementer |
| [0005](0005-router-is-model-facing.md) | The router is loaded by the model, not invoked by the user |
| [0006](0006-frontmatter-name-description-only.md) | Skill frontmatter is `name` and `description` only |
| [0007](0007-no-generic-book-rule-packs.md) | No generic rule packs without an observed failure |
| [0008](0008-no-ai-estimates.md) | No estimation skill; the developer estimates |
| [0009](0009-nothing-is-posted.md) | Nothing is posted on the developer's behalf |
| [0010](0010-english-working-language.md) | English is the working language; the session window is translated |
| [0011](0011-estimate-card-arithmetic-only.md) | A personal estimate card may add up the developer's numbers |
| [0012](0012-stacks-are-built-by-the-slicer.md) | Stacks are built by the slicer from slice-tagged commits; the developer publishes |
| [0013](0013-review-fixes-merge-up-the-stack.md) | Review fixes merge up the stack; a republish moves branches forward only |
| [0014](0014-reader-questions-and-review-lessons.md) | Reviews ask reader questions; every review ends with a retro that keeps its lessons |
| [0015](0015-decisions-memory-and-takeover-check.md) | The retro records decisions in project memory; a cold reader checks that the code can be taken over |
| [0016](0016-slices-cut-by-decisions.md) | A stack is cut by the reviewer's decisions, not by size |
| [0017](0017-slicing-eval-scores-per-unit.md) | The slicing eval also scores per unit, beside the line scores |
| [0018](0018-one-stack-review-per-axis.md) | A stack gets one review per axis, not one per slice |
| [0019](0019-approve-the-decisions-table-first.md) | The developer approves the decisions table before a stack is built |
| [0020](0020-short-stack-by-review-level.md) | A stack is split by who must review it |
| [0021](0021-finished-small-changes-and-visible-moves.md) | A business slice reads as finished small changes; moved code shows as moved |
| [0022](0022-review-depth-by-risk.md) | The risk of the changed paths sets how many reviewers run; a review loop ends after three rounds |
| [0023](0023-local-belongs-to-the-developer.md) | `local/` belongs to the developer: Core only needs it private and its named files in place |
| [0024](0024-releases-from-the-changelog.md) | A version heading in `CHANGELOG.md` on `main` is the release; CI makes the tag |
| [0025](0025-approve-results-not-steps.md) | The developer approves results: a branch, a staged set, a change of what limits the agent |
| [0026](0026-retro-window-by-model-family.md) | The retro window counts five tasks of a model family; a lesson repeats only across tasks |
| [0027](0027-solid-is-checked-with-evidence.md) | SOLID is checked in every paradigm; a violation needs a change scenario |
| [0028](0028-core-is-practice-narrow-is-local.md) | Core is general engineering practice; specialised skills live in `local/` |
| [0029](0029-evals-run-on-the-cheapest-class.md) | Evals run on the cheapest class only |
| [0030](0030-one-address-for-the-checkout.md) | Every text names the checkout by one link that `install.sh` makes |
| [0031](0031-plans-live-in-the-overlay.md) | Plans and drafts live in the overlay's untracked `local/plans/`, not in a project repository |
| [0032](0032-auto-mode-rules-guard-credentials.md) | Auto-mode rules and path rules guard credential files and connector writes, not a hook |
| [0033](0033-settings-name-the-one-address.md) | Settings, hooks and rules name `~/.ai-god/repo`, never the place of the clone |

| Out of scope | Reopen when |
|---|---|
| [Subagents that commit, merge or push](out-of-scope/auto-commit-subagents.md) | only the developer changes the Git rules |
| [Code-smell checklist as a review baseline](out-of-scope/fowler-smell-baseline-in-review.md) | a missed structural defect is on record |
| ["Call the Skill tool" phrasing](out-of-scope/call-the-skill-tool-phrasing.md) | a routing miss traces to wording |
| [A separate installed copy for the agents](out-of-scope/installed-copy.md) | sessions break each other through the checkout, or somebody has to stay on a version |
| [A state-transitions table in plans and reviews](out-of-scope/state-transitions-table.md) | a fixture from a missed defect fails on the current text and passes with it |
| [A status on every memory record and a script that checks names](out-of-scope/memory-check.md) | a stale name misleads a session although the correction rule is in force |
