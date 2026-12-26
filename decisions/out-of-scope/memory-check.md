# Out of scope — a status on every memory record and a script that checks names

**Idea.** Every record carries a status, a date and what it replaces, and `bin/memory-check` reports records that
name files or symbols the code no longer has.

**Why not.** Only confirmed facts are stored, so a status would always read the same. A trial script over one
project's memory and rules gave 18 reports, 8 of them right, and reached 4 of 10 wrong records; the others held
a wrong number, a wrong reason or a finished story. Correcting a text when a decision is saved or when the text
turns out wrong is where both texts are already open.

**Reopen when.** A stale name misleads a session although the rule of correction is in force, or records are read
by somebody who did not write them.
