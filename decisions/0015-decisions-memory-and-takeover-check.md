# 0015 — The retro records decisions in project memory; a cold reader checks that the code can be taken over

**Context.** Code written by an agent has to stay maintainable by a developer without the agent. Three
things were missing: the reason for a choice was lost with the chat, nobody checked the code without
knowing its story, and a change could alter an existing caller without a word.

**Decision.**
- `wf-retro` writes each decision that a later reader would question to the project's `decisions`
  memory. The retro's scope is that memory, the project layer and the skills.
- A reason that the next reader of a line needs is still a comment at that line. The memory does not
  replace it.
- After the fixes of a larger change, a cold reader explains it from the code alone (takeover check).
- The plan lists behaviour changes. The implementer follows them to every caller and does not edit a file
  outside the plan to repair one.

**Consequences.** The memory is for the agent, so the code itself has to carry what its next reader needs;
the takeover check tests that. A separate file with proof tables was written and removed: on
`E13b` the old skill found the same defects without it. Only its stop rule changed what the runner did.

**Source.** The developer, 2026-12-15; fixtures `E13b`, `E14`, `E15`.
