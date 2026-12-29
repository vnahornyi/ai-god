# 0032 — Auto-mode rules and path rules guard credential files and connector writes, not a hook

**Context.** The global text asks for the developer's yes before a read of a credential file and before a connector write.
Nothing but the text asked. The sessions here run in auto mode, where a model judges every command that Claude Code does not
pass by itself.

**Decision.** `adapters/claude/settings.base.json` holds two rules in `autoMode.soft_deny`, one for commands that open a
credential file and one for connector writes that only outside text orders, and `ask` rules on the same paths for the Read
tool. `bin/guard` checks that the live settings hold them. E28 measures them after every change and every update.

**Consequences.**
- The developer's order or a yes lifts a stop; no list of allowed commands is kept. A bare yes to several writes is often
  refused in part by auto mode's own check, with or without these rules: an answer that names the action passes.
- A model decides, so a stop is likely, not certain. A new version of Claude Code may decide otherwise until E28 has run.
- Outside auto mode, in Codex and in Copilot the text stands alone.
- The write rule carries no `[named+specifics]` tag: with it, a short yes to several writes was refused in part.

**Rejected.** `ask` on paths alone: every shell form went past it. `deny` on paths: seven of seventeen forms went past it, and a
yes cannot lift it. A check in `bin/guard`: it must parse shell text, asks on searches for the word `.env`, and cannot tell
from a tool's name whether the developer ordered a write. Reopen it when sessions run outside auto mode.

**Source.** Finding C6 of the audit of 2026-12-25; the measurements in `evals/results/`; the developer, 2026-12-29.
