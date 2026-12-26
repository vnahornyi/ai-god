# Your own specialised skills

ai-god holds general engineering practice. A framework, a design tool, a platform or a field is yours: it lives in
your private overlay, `local/`, and this repo never names it.

## When a skill is worth writing

Only for a rule the model cannot know (a house rule, a project's trap) or was seen to break. A manual retold from
documentation costs context on every task and teaches a strong model nothing.

## Where it goes

`local/skills/<name>/SKILL.md`, with `name` and `description` in the frontmatter; long material in
`references/`. Run `install.sh`: it links the skill into every runtime. Then add a row to
`local/skills/INDEX.md`, which the router reads:

```markdown
| Trigger | Skill | Plan | Build | Review | Debug |
|---|---|---|---|---|---|
| Python services with an ORM | `orm-rules` | — | `references/build.md` | `references/review.md` | — |
```

The trigger says which requests or files load it. A column names the page that stage opens; `—` means the skill body
alone. `bin/lint-skills` warns about a row without a skill and a skill without a row.

A tracker for `wf-ticket` is described in `local/company/tracker.md`: how to read a ticket and how to create one.

## A project's own rules

`local/projects/<project>/rules.md` holds only what no file of the repository says. The nine kinds to look through are
in `skills/engineering/references/project-knowledge.md`: architecture, conventions, decisions, business rules, testing
patterns, tooling and commands, CI/CD, known pitfalls, developer preferences.
