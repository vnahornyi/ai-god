# Plan artifact template

## Contents

Sections of the template below:

- §1 Task
- §2 Context: what already exists
- §3 Problem framing & architecture decision
- §4a Slice map
- §4 Implementation steps
- §5 User-visible text and locales
- §6 Unit tests
- §7 Other checks
- §8 Manual QA cases
- §9 Regression checklist
- §10 Scope of work (no hours)
- §11 Verification checklist (before the PR)
- §12 Open questions and follow-ups

Copy this structure. Delete nothing; write `None` / `N/A` where a section does not apply. Every field
below is filled in; the template's own text, `…` and `<…>` must not remain in the plan.

**Language: write the plan in English** — the implementation model reads it. The summary in chat
goes in the session language (global instructions → Language). Quote docs and tickets verbatim in
their original language.

---

```markdown
# <TASK-ID> — <Task title>

> Task plan. The implementer starts from the task request and this file; everything it needs is here.
> Generated: <YYYY-MM-DD> · Base branch: `<branch>` · Base commit: `<short sha>`
> Lifecycle: `ai-workflow` §4 — one plan, corrected in place, deleted only by the developer. Never staged.

## 1. Task

**Scope:** <platform / package / service> — confirmed with the developer, not assumed.
Locales: … · Roles: … · Other: …

**Goal (one paragraph):** …

**Source of truth:** <ticket> · <docs> · <design link>

**Acceptance criteria**
- [ ] …

**Out of scope:** …

**Styles:** the developer's | the agent's — per the task or `local/profile.md`; every value from <source>

**Run mode:** background | interactive — <the reason, per `wf-plan` → run mode table>. Background:
the developer keeps these files free until the run hands back — <list from §4>.

## 2. Context: what already exists

| Area | Path | State | Use |
|------|------|-------|-----|
| … | `…` | implemented / partial / missing | reuse / extend / build |

**Reuse as-is:** `path` — why
**Lift to shared:** `path` — what moves, who else imports it
**Write new:** `path` — why it cannot be reused

**Shapes to copy:** `<kind of file>` → `path:lines`

**Rules that constrain this task** (cite the file):
- `<AGENTS.md path>`: …
- project rules / skill: …

⚠️ UNVERIFIED: <anything not confirmed in repo or docs> — settled by: <command, or steps on a device>

## 3. Problem framing & architecture decision

**What "solved" means:** whose problem · which cases · over what window · the observation that proves it.

> **After this ships, who still has the problem?** …

**Path of least resistance:** what it is · the limit that makes it partial.
**Architecturally right path:** what it is · its cost.
**Chosen:** which, why; for "both, sequenced" — the order and what triggers the second part.

Data flow in 3–6 bullets: request → state → UI, naming the state layer this repo actually uses.

### Business rules

Every business branch the task needs. The implementer codes each row literally and decides nothing
else.

| ID | Condition (input / state) | Expected (output / behaviour) | Source |
|----|---------------------------|-------------------------------|--------|
| BR-1 | `items.length === 0` | empty state with retry hidden | ticket AC-2 |
| BR-2 | `price === null` | row hidden, not "0" | design "Card / no price" |

Invariants: … (what must hold in every state, e.g. "label and action come from the same branch")

States enumerated per input: missing · empty · zero · error · stale — each has a row, or
"not reachable because …".

Any reachable state not in this table → stop condition.

### Behaviour changes

`None`, with the functions compared, or one row per existing symbol whose outcome changes for some input.

| Symbol | Input or state | Before | After | Asked for by | Each caller, and what its user sees now |
|--------|----------------|--------|-------|--------------|------------------------------------------|
| … | … | … | … | … | … |

### New concepts

`None` when the task adds none. One row per new type, flag, phase, guard, option or term.

| Name | Existing word in the repo (`rg` count) | Built from (raw data) | Who writes it, when | Who reads it | Why not the raw data |
|------|-----------------------------------------|-----------------------|---------------------|--------------|----------------------|
| … | … | … | … | … | … |

### Design check

SOLID on each new or reshaped unit (`engineering` → `references/solid.md`), one row per principle, the units named in
the answer. When no unit changes shape, the section holds only the sentence "no unit changes shape".

| Principle | Answer per new or reshaped unit | Evidence, or why it is not a violation |
|---|---|---|
| S | … | … |
| O | … | … |
| L | … | … |
| I | … | … |
| D | … | … |

## 4a. Slice map

`None — one PR` unless the change passes the stack test (`pr-stack` → Hard rules). Otherwise one row
per slice, bottom first, filled by `pr-stack` → `references/planned-stack.md`. Base
branch: `<base>` · branch prefix: `<prefix>` · verification per slice: `<command>` · first cleanup
slice: `<n | none>`.

| # | Slice id | Kind | Audience | Review | One sentence (no "and") | Exposure | Safe alone because | Files (hunks) | Steps | Size |
|---|----------|------|----------|--------|-------------------------|----------|--------------------|---------------|-------|------|
| 1 | `1-extract-price` | refactor | — | agent | … | dark | … | `…` | 1 | ~40 |

Data flow per decision step of a `business` slice, one row per flow: source → what → why → where
used (→ audiences affected, in a shared slice).

Removals across a client/server boundary: none | follow-up in §12 with its trigger.

## 4. Implementation steps

Every field is filled. The implementer decides nothing that is not written here.

### Step 1 — <title>

**Goal:** <one sentence about behaviour>
**Rules:** BR-1, BR-3 (or `none` for a step with no business branch)
**Slice:** `<n>-<slug>` from §4a (or `none` when §4a is None)
**Files:** `path/a.ext` (new) · `path/b.ext` (edit)
**Copy the shape of:** `path/existing.ext:40-85`
**Signatures / names:**
```
<signatures, type and message names in the project's language>
```
**Imports:** each new name with the file that declares it
**Logic:** pseudo-code or exact fragment for anything non-trivial
**Edge cases:** `[]` → empty state (BR-1) · `null` price → hide row (BR-2) · 403 → …
**Do not:** touch `path/x` · add dependencies · refactor neighbours · add a value with no source
**Stop if:** <each ⚠️ UNVERIFIED fact or place where the code may differ> → stop, report, do not improvise
**Done when:** `<command>` passes · <observable behaviour>
**Scope:** type `new logic | port | mechanical | contract` · files new/edit/delete `2/3/0` · diff `~60–100` lines · contract change `no` · consumers `7 (2 modules)` · check on `every place it runs` · unknowns `…` · depends on `backend: …` · tests `1 file, ~6 cases | on request`

### Step 2 — …

## 5. User-visible text and locales

New/changed strings, where each lives, every catalog it lands in, and the exact extract/compile
commands (from the project's planning skill, verified in its package scripts). Name which locale
needs human translation.

## 6. Unit tests

> Mark **proposed** when the project adds tests only on request.

| Test file | Subject | Cases |
|-----------|---------|-------|
| `<test file>` | `<unit>` | happy path; empty; API error; unauthorized |

Mocks needed and the existing mock helper to reuse. **Run:** `<verified command>`

## 7. Other checks (contract, snapshot, migration, load)

| Subject | Cases | Where the expected output lives |
|-----------|--------|--------------|
| `<subject>` | default; empty; error; large input | `<path>` |

**Run / update:** `<command to run>` · `<command to update>`

## 8. Manual QA cases

| # | Case | Preconditions | Steps | Expected |
|---|------|---------------|-------|----------|
| 1 | Happy path | … | 1. … 2. … | … |

Cover: every empty/loading/error state · offline/slow network · auth and roles · locales · the
platform matrix from §1 · themes · small/large screens · back navigation, deep links · data edges.

## 9. Regression checklist

| Touched module | Existing flow at risk | How to verify |
|----------------|----------------------|---------------|

Also: persisted/cached data and migrations · analytics events · deep links and push · back
navigation. Shared code → rows for every consuming platform, including its translation catalogs.

## 10. Scope of work (no hours)

The developer estimates from this section; it carries no hours and no estimate.

| Step | Type | Files n/e/d | Diff | Contract | Consumers | Check on | Unknowns | Depends on |
|------|------|-------------|------|----------|-----------|----------|----------|------------|
| 1 | … | … | … | … | … | … | … | … |

**Per step, in plain words:**
- Step 1 — what has to be read and understood first · what is written · what is verified and on which platforms · who has to agree on what · what would make it longer

**Most likely to blow the scope:** …
**Not in the steps but costs time:** reading into existing logic, review rounds, device testing, regression pass, coordination with …

## 11. Verification checklist (before the PR)

- [ ] `<typecheck>` · `<lint>` · `<tests>`
- [ ] Acceptance criteria in §1
- [ ] QA §8 · Regressions §9

## 12. Open questions and follow-ups

Number the questions 1, 2, 3 … across all rounds. Each question has all five field lines, in this order.
`[BLOCKING]` marks a question that must be answered before implementation.

1. [BLOCKING] <one-line question, ending with "?" and worded so that "yes" accepts the recommendation>?
   - Facts: <what the repo or the docs say, with `path:line`; "none found" when nothing exists>
   - Recommended answer: <yes | no | the value>
   - Reason: <why the recommendation holds>
   - If yes: <what the plan does when the answer is yes>
   - If no: <what the plan does instead>

- Follow-up: <item> — trigger: <what starts it>

`scripts/plan-check <plan.md>` checks the question fields, the step fields and the other rules in this
template; run it before the plan is reported.
```
