---
name: wf-review
description: Use when the developer asks to review their own change ("review my diff/PR", a staged diff, a commit range) or to answer review comments and bot reviews on their own PR.
---

# wf-review — review your own change, cold

Without this skill the agent reviews a change in the context that wrote it, agrees with its own reasoning, and reports guessed premises as findings the developer then has to defend against.

Capability: FRONTIER_REASONING — the review assigns severity and decides the fix for every finding;
the fixing session only implements it (`ai-workflow` → model policy). Read `references/review-contract.md` before the diff.

**Load `engineering` first, in the same step as this skill**, and read the pages its stage table lists under Always for
this stage.

## Depth by risk

Before starting a reviewer, run `scripts/risk-tier` on the exact scope with the project's risk list (the
overlay's `projects/<project>/risk-paths`; no list → leave the option out). Say the tier and what decided it.

| Tier | Reviewers |
|---|---|
| `high` | the main reviewer, and the Spec reviewer when the Spec axis applies |
| `medium` | the main reviewer alone; it checks the acceptance criteria and Business rules too |
| `low` | none: run the project's own checks, show them and report "not reviewed: low". No retro |

The developer can name another tier or ask for a review of a `low` change; you never lower a tier
yourself. A stack has one tier, from its full range.

## Independence

The review never runs in the context that implemented the change. Launch a fresh session or a cold
subagent (runtime adapter → Cold reviewer) whose prompt holds only:

- the developer's request and acceptance criteria, stated neutrally;
- ticket and documentation identifiers — the reviewer retrieves them itself;
- the exact scope: working tree, `<base>..<head>`, or the PR number/URL;
- the project (so its rules and skills under the local overlay's `projects/<project>/` apply) and whether styles
  were developer-owned or assigned to the agent (the task or `local/profile.md` says).

Never pass implementation reasoning, confidence or candidate findings. Without a cold context, say
so and offer a new session or a clearly labelled non-independent check.

**Stacks.** A change that ships as a stack (`pr-stack`) gets its reviews once for the whole stack, not
once per PR or slice: the main reviewer and, when the spec axis applies, the spec reviewer, each with the
stack's scope and its slices in order. Each finding names the slice it belongs to.

**Spec axis.** When the change is `high` and has acceptance criteria or plan Business rules, launch a second cold
reviewer in parallel, the same way and with the same facts, plus the prompt line `Axis: spec`. A
change without them skips it. The Spec reviewer runs only "Spec axis" below; the main reviewer
runs the Steps.

## Steps (inside the cold context)

1. **Fix the scope** per the contract — untracked files read in full; snapshot `git status`.
2. **Establish intent** from the ticket, docs and project rules before reading code.
3. **Bug hunt — run the runtime's built-in code-review command** (runtime adapter → Review engine)
   on the same scope, at medium effort, high for high-risk changes, in its report-only form: nothing
   is posted to the PR and nothing is changed. Treat its output as candidate findings. When the
   runtime has no such command, do the bug hunt yourself per the contract.
4. **Design pass** — the main reviewer only, as a pass of its own: the five questions of `engineering` → SOLID over the changed units. A violation with a change scenario is a finding of kind
   `architecture`; nothing is written about a principle that holds.
5. **Add what the review engine does not know:**
   - acceptance criteria and documented business rules — each one implemented, or a finding (the
     Spec reviewer owns this when the Spec axis runs);
   - existing functions whose outcome changed for some input, read from the diff and not from the
     report: a change nobody asked for, or a caller that now shows the wrong thing, is a finding;
   - the PR description's claims against the diff;
   - the project's rules and skills (layering, imports, translation pipelines…);
   - style provenance (contract → "Style provenance");
   - "after this merges, who still has the problem?" (`engineering` → `references/problem-framing.md`);
   - the Review page of each specialised skill the router matched;
   - a diff that touches a security surface: `engineering` → `references/security.md`, every check its surfaces touch;
   - for a change with a Slice map or a stack of PRs, the per-slice checks in `pr-stack` → `references/review.md`.
6. **Reader questions** — run `references/reader-questions.md` over the whole diff, as a pass of its
   own after the bug hunt. The main reviewer owns it; the Spec reviewer skips it.
7. **Second pass** — kill every candidate the contract says to kill; merge duplicates between
   the review engine and steps 4 and 5. Then run every survivor through `references/ai-review-guard.md`;
   a finding the guard cuts is not reported. This step is mandatory — the developer acts on this
   report, so a guessed premise here becomes a wrong instruction on their PR.
8. **Report** one numbered list, P0 → P3, each with `file:line`, failure scenario, source of the expectation,
   the narrow fix, and `severity`/`kind` for fix routing; then the Reader questions, numbered too. End with exactly one outcome — findings /
   no findings / blocked — plus what was not verified.

## Spec axis (inside the second cold context)

Read the ticket, the acceptance criteria and the plan's Business rules first, then the diff. Report
three kinds, each quoting the spec line it rests on:

- **missing or partial** — a requirement with no code, or code that covers only some of its cases;
- **unrequested** — behaviour the diff adds that no spec line asks for;
- **implemented wrong** — code that does something other than what the line says.

A line too vague to judge is reported as a spec gap, not guessed. Run every finding through
`references/ai-review-guard.md` (Step 7) and report it as in Step 8, under a separate **Spec**
heading. The orchestrating session relays both reports unchanged; where they name the same line it
keeps one and says so.

## After the review

In a background run (`wf-implement` → `references/background.md`) the orchestrating session makes the decisions this
section leaves to the developer, and goes on to the fixes without waiting.

Findings and Reader questions go to the developer in the conversation. Fix nothing until they decide; accepted findings are
fixed directly (no fixes plan), exactly as the review decided them (`ai-workflow` → model policy →
Review → fix routing). The orchestrating
session ends the report it relays with `Retro: waits for your decision on` and the numbers of the findings and questions.
An order to fix, stage or commit is that decision, and so are fixes the developer made: it runs `wf-retro` first, then
does what was asked, and the report of the fixes says `Retro: done`. With no finding and no question there is nothing to
decide: it runs `wf-retro` at once and writes `Retro: done`.

### Fixes and re-review

1. **Fix the class, not the line.** For each accepted P0–P2, write the class of the defect in one line
   ("checked at one moment, used at another"), search the whole change for it and list each place as fixed
   or not affected, with the reason.
2. **Re-review only what moved.** The same reviewer, or a cold one when it is gone, gets the diff of the
   fixes, the earlier findings and the list from step 1. It does not read the rest of the change again.
   Fixes of P3 findings alone need no re-review. Run `risk-tier` again when a fix adds files.
3. **Stop after three rounds.** A round is one review with its fixes; a bot's review of the same PR counts.
   When the third still ends with an accepted P0–P2, stop and give the developer the choice: another
   approach, accept the named risk, or one more round.

After the fixes, a change that meets a trigger in `references/takeover-check.md` gets that check.
