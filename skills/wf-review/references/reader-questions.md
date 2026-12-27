# Reader questions — can a colleague follow this change without its author?

Without this pass the agent approves code that works and that nobody but its author can explain: it
understands a condition after ten minutes of digging, calls it fine, and never says that the reader
had to dig.

Used by `wf-plan` (answer the questions in the plan), `wf-implement` (answer them in the code before
staging), `wf-review` and `wf-peer-review` (ask what is left unanswered). Read the change bottom up,
as a colleague who knows the product and the raw API data but not this task.

## Contents

- The questions
- Answer it yourself first
- What to do with the answer
- Reporting in a review

## The questions

**Word list first.** A second word for a known thing looks normal inside the diff, so it is never noticed
by reading. Write down every noun the change introduces in file names, exported names, types and
comments — a compound name is split, so `loadUserCard` gives "user" and "card" — and beside each the
word the base code, the types and the ticket use for the same thing. Take that word by count, not by memory: `rg -ci`
each candidate over the base branch's source, and write both counts in the row. Two words in one row is question 7.
In a review, show the rows that differ, with both counts, or say that none do.

Ask each one of every new or changed item it names. "Ask when" is the trigger; without it, move on.

| # | About | Question | Ask when | Usual fix |
|---|---|---|---|---|
| 1 | Purpose | Who calls this, and what does the user get from it? | the diff adds a module, a phase, a status or a type, and its consumer is not in the diff | name the consumer and the flow in the description, or move the code to its consumer |
| 2 | Condition | Which real input makes this part of the condition decide the result? | a condition has two or more parts, or compares with a stored value | drop the part nothing reaches; otherwise name the condition after the case, or write the case beside it |
| 3 | Guard, key | Which event in this app changes the guarded value while this code is mounted? | a guard, a cache key or a comparison protects from a change (session, user, id, language) | no such event → remove the guard; otherwise name the event |
| 4 | Parameter | Do two callers, or a test, pass different values? | a parameter gets the same value or expression everywhere | read it inside, or inline the constant |
| 5 | Option | Why does the option exist: what does the function do without it, for the input it is meant for, and should it do that for every caller? | a shared function gains an option or a flag, or a caller passes a value that makes the function skip one of its inputs (`bypassCache`, `force`) | fix the owner of the behaviour, one rule for every caller; the option stays only where callers really differ (`engineering` → The primary bias) |
| 6 | Layer | What raw data is this built from, who writes it, when is it true? | a new type, flag or phase stands between API, SDK or event data and the decision | normalise once, where the data arrives, or decide from the raw data (`engineering` → `references/data-and-contracts.md` → Who owns the fact) |
| 7 | Name | Does the codebase already have a word for this? Does the name agree with the value? | a new noun names an existing concept, or the name contradicts its value or its neighbour | the existing word (`rg -ci` it on the base); a name that says what the value holds |
| 8 | Comment | Is each claim true of the code, and does it say more than the name? | the diff adds or keeps a comment or a doc comment | delete what restates; correct what is false; for code whose reason is not visible: why it exists, when it acts, what ends it, one example situation |
| 9 | Owner | Which rule decides that this happens here and not there? | one event, request or effect is triggered from two places | one owner, or a split whose names state the rule |
| 10 | Source | Which sentence of the document requires this? | code, a comment or a description cites a document or ticket | quote the sentence; a link alone proves nothing |
| 11 | Extraction | What does the caller gain by not seeing this body? | a new helper, variable or constant has one use | inline it, unless it names a decision or hides a detail the caller should not know |

**Comment list.** Like the word list, a review shows each doc comment the diff adds or keeps, with its verdict: *true* or
*false* of the code (question 8), or *restates* when it says the name again and adds no rule, unit, side effect or
caller. A restating comment is an entry, not a pass.

A project rule or a recorded lesson decides where it speaks: read
`memory/<project>/review-lessons.md` and `decisions.md` in the local overlay (global instructions →
Project memory), when they exist, before asking.

## Answer it yourself first

A question is never sent as a guess. For each one:

1. Look in the callers, the later slices of the stack, the base branch, the tests and the documents.
2. Write down what you opened and what it showed. "This can never be true" needs the callers of every
   value in the condition: an event from an SDK or another entry point often reaches it.
3. Classify it:
   - **Answered in the diff** → drop it.
   - **Answered only outside the diff** (another slice, another module, a chat, the author's memory)
     → keep it, with the answer. The defect is that the reader cannot find it, not that the code is
     wrong; say so.
   - **No answer** → keep it as an open question, with what you checked.
   - **The answer shows a defect** (a wrong result, a second source of truth, a caller left with the
     old behaviour) → it is a finding: it goes through the finding contract with a failure scenario.

## What to do with the answer

| Stage | Action |
|---|---|
| `wf-plan` | Every new concept has a row in the plan's "New concepts" table; a row that cannot be filled is a concept to remove |
| `wf-implement` | Change the code first: remove, rename, inline, move. Write a comment only for a reason no code can show |
| `wf-review` | Decide the narrow change for each kept question and report it under **Reader questions** |
| `wf-peer-review` | Give the developer the question, the evidence and the suggested change; they write to the author |

## Reporting in a review

- A separate **Reader questions** list after the findings, without P0–P3: the questions never compete
  with defects and never block on their own.
- One root cause is one entry with all its anchors. A term used 40 times is one question, not 40.
- A cause already reported as a finding is not asked again: put the question into that finding.
- Each entry carries four things: `file:line` · the question in one sentence · what you checked and
  what it showed · the smallest change that would answer it, and how to keep it answered when the code
  changes next.
- Order by how much of the change stays unreadable without the answer: purpose and layers first,
  names and comments last.
- When most entries trace to one cause ("the flow from the widget event to the decision is not
  visible"), open with that sentence. It is the point the author needs.
- No entry for taste: when the trigger in the table is not met, the question is not asked.
- A point with a change scenario (`engineering` → SOLID) is a finding, not a reader question.
