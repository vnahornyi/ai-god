# Out of scope — a separate installed copy for the agents

**Idea.** Agents read a read-only copy that only `install.sh` moves to the approved version, so an unfinished
edit in the checkout reaches no running session.

**Why not.** The developer accepts that an edit in the checkout acts at once: a finished ai-god changes
rarely, and the daily changes go to `local/`. Agents already work in a worktree of their own (global Git
rule 7). The copy would add a second place to look at and an update step of its own. A trial of it worked.

**Reopen when.** Sessions break each other through the live checkout, or somebody has to stay on one version
while the checkout moves on.
