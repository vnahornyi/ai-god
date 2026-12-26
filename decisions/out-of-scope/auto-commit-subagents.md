# Out of scope — subagents that commit, merge or push on their own

**Idea.** Let implementation subagents commit their work (or enable auto-merge) so parallel tasks
finish without the developer.

**Why not.** The orchestrating session reads a subagent's diff before anything is committed, and the
developer sees the whole branch before it is merged (decision 0025). A subagent that commits or merges
would skip the first or both. Subagents never stage, commit or push (global Git rule 5).

**Reopen when.** Never by an agent's proposal. Only the developer can change the Git rules, in chat.
