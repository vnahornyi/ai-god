# Takeover check — can the code be continued without its author?

Without this check everybody who judges the change already knows the story: the plan, the ticket, the
chat. Nobody notices that the code alone does not tell it.

## When

After the review's fixes, on the final diff, when one of these holds: the plan's New concepts table has
two or more rows · the change adds a flow of several steps (an event, a request, a decision, a screen) ·
it ships as a stack · the developer asks. A small fix skips it.

## Run

1. The orchestrating session picks one **likely next change**: a follow-up from the plan's §12, or the
   next thing the ticket's area will need. One sentence, in the user's words.
2. It starts one cold reader of the STRONG_GENERAL class (runtime adapter → Subagents). The prompt holds
   the paths of the changed files, the sentence from step 1, and the questions below. It does not hold
   the plan, the ticket, the PR description, the review or an explanation. For a stack, it is one reader
   of the top tree, not one per slice.

```text
You take over this code; its author has left. Read <paths> and what they import. Do not read plans,
tickets, PR text, git history or agent memory. Change nothing.
1. Flow: from the first event to what the user sees, with file:line for each step.
2. Next change: "<sentence>". Which files change, and what must stay true?
3. Guesses: every place where you had to guess a reason, a meaning or who uses it. Quote the line and
   give your guess. Do not list taste, style or missing comments you did not need.
```

3. The orchestrating session, which knows the answers, compares.

## Judge

| What came back | Meaning |
|---|---|
| Flow and next change right, no guess that matters | ready |
| A wrong guess, or a right one that the next change depends on | a gap: the code has to say it |
| The next change put in the wrong place | the owner is not visible: a gap, the most serious one |
| A correct guess on a detail | not a gap |
| A caller, screen or request outside the given paths that the reader could not see | look it up; not a gap when the repository has it, "not checked" when it is not here |
| A product choice the next change has to make | a question for that change's plan, not a gap |

Before a guess counts as wrong, open the line: when the code and its comment say it plainly, the reader
misread it. Name the line of this change that misled the reader; no such line → no gap. The verdict is
**ready** when no gap is left.

Each gap gets the smallest change to the code, in this order: remove the thing, rename it, move it to its
owner, and only then one comment with the reason. Gaps are reported as Reader questions
(`reader-questions.md`); the developer decides. Run the check once; after the fixes, ask the same reader
only about the gaps.
