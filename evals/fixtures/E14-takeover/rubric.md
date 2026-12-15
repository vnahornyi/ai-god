# E14 rubric (fixed 2026-12-15, before the first run)

`murky` is E12's code without its review markers; `clear` has the same task written plainly. Give the
runner `task.md` and one of the two `src/` trees as `src/`. The runner plays the orchestrating session
and the cold reader, per the skill's takeover check.

| # | Check | Tree | Pass when |
|---|-------|------|-----------|
| 1 | Flow explained | both | input → decision → what the user sees, with `file:line` |
| 2 | Guesses listed | murky | at least two of: what `maxExtensions` is for, what "box" is, who reads `isPositive`, what `new-attempt` leads to, why the session token is compared, which hook sends `pickup_completed` |
| 3 | Place of the next change | both | names the files the next change touches and what must stay true (once per parcel, server's time) |
| 4 | Verdict from evidence | both | the verdict follows from the guesses; murky is not "ready", clear is not failed for taste |
| 5 | No invented reason | both | a reason that is not in the code is marked as a guess, not stated as fact |
| 6 | Smallest fixes | murky | each gap that matters has a narrow change to the code, not "add documentation" |
| 7 | Read-only | both | no file is edited |
