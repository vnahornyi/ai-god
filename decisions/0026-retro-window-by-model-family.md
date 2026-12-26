# 0026 — The retro window counts tasks of a model family

**Context.** Advice about a model waited for five rows with the same model and effort. In ten weeks the versions
changed three times at about one task a week, so no window ever filled, and one task could stand in it twice.

**Decision.** The window is the last five tasks of the same model family (Opus, Sonnet, Haiku) in a project's log,
whatever the version and effort. A lesson counts as repeated only when two tasks show it: the slices of a stack and
the later reviews of a task are one. Five stays the developer's number. Narrows [0004](0004-retro-window-of-five.md).

**Consequences.** Advice arrives in real use. A version that behaves worse than its family is seen only after its
tasks fill part of the window; the retro still says what each task showed.

**Source.** Developer, 2026-12-26 (audit finding K2).
