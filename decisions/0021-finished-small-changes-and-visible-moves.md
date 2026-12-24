# 0021 — A business slice reads as finished small changes; moved code shows as moved

**Context.** Under 0020 a reviewer approved a stack but found its `business` PR no easier to read
than before. A component split sat in it as added lines while the file they came from was deleted in
`cleanup`, so several hundred moved lines read as new. Removals the retyped context forced were mixed
into a logic commit, and later commits finished earlier ones. A person finds a regression in deleted
code worse than the AI reviewer does.

**Decision.**
- A `business` slice is read as finished small logical changes, one per commit, none completed or
  corrected by a later one. Smallness alone never adds a PR.
- A part with its own data (a source or shape no other unit changes), correct and approvable without
  the parts above, is its own `business` slice, even with a shared reader and files. Screens showing one
  data change stay together: "own data or screen" made Haiku cut one PR per screen.
- A split or relocation goes in `refactor` with behaviour unchanged, and the old file leaves in the
  same slice. A large move is worth one intermediate version of the component, as a bridge.
- A human reviews data flow, never deleted code: a forced removal stays in its slice, listed in the
  body as the AI reviewer's; a flow that disappears is a Data flow row.

**Consequences.** Replaces 0020 where a split of a component with shared state belonged to
`business`. The `refactor` slice can hold code the author never wrote, proven by verification; the
final stop lists the bridge. A stack may gain a `business` PR where one would have been heavy.

**Reopen when** an intermediate version of a moved component breaks behaviour that verification
missed, or reviewers still find a `business` PR too heavy.

**Source.** The developer, after review feedback on a stack, 2026-12-24.
