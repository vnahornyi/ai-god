# Architecture

How the repository is shaped: which layer holds which text, what each folder is for, and how each runtime reads the
shared parts. Read it before you add a file or change a link.

## Layers

```
                         SHARED — what, when, why
   global/AGENTS.md (invariants: git, facts, memory, overrides)
   skills/ai-workflow   (router: stage → skill, specialised skills through the index, capability classes, plan lifecycle)
   skills/wf-*          (stages: plan, implement, debug, review, peer-review, retro, ticket)
   skills/*             (engineering, worktree, pr-stack: any language; specialised skills: local/skills)
   local/ (private overlay, git-ignored): memory/<project>, projects/<project> (rules.md + project
          skills, linked only into that project), company/, claude/settings.json, public-denylist.txt
                                   │
                ┌──────────────────┼──────────────────┐
                ▼                  ▼                  ▼
    adapters/claude       adapters/codex       adapters/copilot
    Claude Code            Codex                 Copilot CLI + VS Code
    runtime + settings     runtime + rules       runtime capabilities
```

Three kinds of rule, three homes:

| Kind | Example | Lives in |
|---|---|---|
| Shared invariant | never invent facts · the developer approves every change · never push · plan is self-contained · review is independent · worklog is never padded · architecture checked against the real code | `AGENTS.md`, skills |
| Runtime-specific | how to use subagents and models · browser tools · permissions and sandbox · worktrees · context signal · how a session is started | `adapters/<runtime>/runtime.md` (+ settings/rules) |
| Model-specific | planning and higher-risk review need frontier reasoning · implementation and routine review need a strong general model · mechanical work needs a fast one | `skills/ai-workflow/references/model-policy.md` by class; concrete models only in the adapters' "Model mapping" |

The workflow is the invariant; runtime and model are details. One runtime is used at a time and the
developer switches between them deliberately (month to month). A task started in one continues in the
other, using the task conversation and repository state. A planned task has one plan file, kept until
the developer deletes it; no state, handoff, segment, review, or escalation files exist.

`global/AGENTS.md` tells every runtime to load `ai-workflow` first. The router names one stage skill and
only the other skills its triggers allow — "review this PR" loads `wf-review`, `engineering` and your own
matching skills (`docs/local-skills.md`), not planning or ticket skills. Skill descriptions are always in
context, so they stay short and say only when to use the skill, never how it works; routing between
neighbouring skills lives in the router's table (`docs/writing-for-agents.md` → Pointers and
descriptions). The routing eval in `evals/routing/` measures it.
The workflow never recommends another runtime; independence comes from a fresh session.

```
PLANNING ─▶ IMPLEMENTING ─▶ INDEPENDENT REVIEW ─▶ APPROVED FIXES (if any) ─▶ DONE
 FRONTIER      STRONG           FRONTIER decides each fix ─▶ STRONG implements it
                                fresh context; no implementation history
```

## Layout

| Repo path | What it is | Claude Code | Codex | Copilot CLI and VS Code |
| --- | --- | --- | --- | --- |
| `AGENTS.md` | Maintenance rules for this repo (read by sessions working inside it) | — | — | — |
| `global/AGENTS.md` | Global instructions | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | `~/.copilot/copilot-instructions.md` |
| `skills/<name>/` | Skills (`SKILL.md` + `references/` + `scripts/`) | `~/.claude/skills/<name>` (per skill; the directory itself is real, so claude.ai skill sync and `.trash` stay out of the repo) | `~/.codex/skills/<name>` (per skill, next to Codex's `.system`) | `~/.copilot/skills/<name>` |
| `adapters/claude/runtime.md` | How the shared workflow runs in Claude Code | `~/.claude/ai-god-runtime.md` | — | — |
| `adapters/codex/runtime.md` | How the shared workflow runs in Codex | — | `~/.codex/ai-god-runtime.md` | — |
| `adapters/copilot/runtime.md` | How the shared workflow runs in both Copilot interfaces | — | — | `~/.copilot/ai-god-runtime.md` |
| `adapters/_template/runtime.md` | Skeleton for a new runtime's adapter | — | — | — |
| `adapters/claude/settings.base.json` | Public Claude policy (deny `git push`, allow `bin/push-ai-god`, stop credential reads and connector writes that only outside text orders, start `bin/guard`, plugins); copied into `local/claude/settings.json` on first install | via `local/claude/settings.json` → `~/.claude/settings.json` (`--check` verifies every base entry is there) | — | — |
| `adapters/codex/rules/*.rules` | Codex execpolicy (forbid `git push`, allow `bin/push-ai-god`) | — | `~/.codex/rules/*.rules` | — |
| Copilot tool approvals | Runtime-managed; installer does not edit user settings | — | — | CLI flags and VS Code approval controls |
| `bin/push-ai-god` | The only push an agent may run: `main` of this repo and of `local/`, fast-forward only, after `bin/check-public`; `local/` only to a private repository | run by path | run by path | run by path |
| `bin/check-public` | Leak gate over text and file names: generic rules, key formats, the private denylist and identifiers from project checkouts; run by the pre-commit hook and the push script. In `local/` it only reports keys | run by path | run by path | run by path |
| `bin/guard` | Keeps the changed files before `git checkout`, `restore` and `switch`, or asks when it cannot; asks before an agent edits or publishes what limits it; does not load settings that lost a base rule or hook, or switch hooks off | hooks in `local/claude/settings.json` | — | — |
| `bin/lint-skills` | Frontmatter, size, link, router-coverage and leak-name checks for every skill | run by path | run by path | run by path |
| `bin/token-report` | Always-loaded, per-skill and per-flow instruction sizes (overlay names redacted) | run by path | run by path | run by path |
| `.githooks/pre-commit` | Runs `bin/check-public --staged` and `bin/lint-skills` (`core.hooksPath`, set by `install.sh`) | — | — | — |
| `tests/` | `all.sh` runs every check of this repo; scenarios for `install.sh` and `bin/push-ai-god` in temporary homes, with stand-ins for `git push` and `gh` | not linked | not linked | not linked |
| `CHANGELOG.md` | What each version changes for a user and what to do; `.github/workflows/checks.yml` makes the release | not linked | not linked | not linked |
| `CONTRIBUTING.md`, `SECURITY.md` | How a change lands; what is protected and how to report a problem | not linked | not linked | not linked |
| `evals/` | Fixed tasks, rubrics and results for measuring skill changes (`evals/README.md`) | not linked | not linked | not linked |
| `decisions/` | Why settled choices were made, and rejected ideas with the condition that reopens them | not linked | not linked | not linked |
| `docs/` | `first-task.md`, `troubleshooting.md` and `architecture.md` (this page), `writing-for-agents.md` (the writing standard), `glossary.md` (workflow terms) | not linked | not linked | not linked |
| `local/projects/<project>/rules.md` | Always-on project rules | read via `AGENTS.md` → Project layer | same | same |
| `local/projects/<project>/skills/<name>/` | Project skills | `<project>/.claude/skills/<name>` (only if git-ignored there) | `~/.codex/skills/<name>` | `~/.copilot/skills/<name>` |
| `local/projects/<project>/checkout` | Path of the project checkout; `bin/check-public` reads its identifiers | — | — | — |
| `local/projects/<project>/worktree-include` | Git-ignored paths `wt setup` clones into a new worktree (`skills/worktree`) | read by the script | same | same |
| `local/memory/<project>/` | Project memory, `MEMORY.md` index | `~/.claude/projects/<slug>/memory` (auto-loaded) | not linked — `AGENTS.md` tells the runtime to read it | not linked — `AGENTS.md` tells the runtime to read it |
| `local/plans/<project>/` | Plans and drafts a skill keeps for a task; untracked, the developer deletes them | read by the planning skills | same | same |
| `local/company/` | Company standards the skills read when present (implementation standard, PR guide) | read via `AGENTS.md` → Local overlay | same | same |
| `local/skills/<name>/` | Your specialised and personal skills, indexed by `INDEX.md` (`docs/local-skills.md`): private, linked next to the public skills | `~/.claude/skills/<name>` | `~/.codex/skills/<name>` | `~/.copilot/skills/<name>` |
| `local/profile.md` | Private settings: `session_language`, `ticket_language` (`global/AGENTS.md` → Language) | read via `AGENTS.md` → Language | same | same |
| `local/style/` | The developer's code-style examples and locale data the public skills read when present | read via the skills that name it | same | same |
| `local/public-denylist.txt` | Private regexes for `bin/check-public` (names, orgs, ticket prefixes, internal domains) | — | — | — |

Only `adapters/` and runtime permission files are runtime-specific. The Copilot adapter covers both
the CLI and the VS Code Agent Host; their model, context, and approval controls still differ.

Project-scoped skills inside a project repo (e.g. `<project>/.claude/skills`) stay in that repo and are not
mirrored here.

## Switching runtime (e.g. monthly)

1. In the old runtime, leave a concise task summary in the conversation. Keep the single plan file only if implementation is incomplete; no handoff file is needed.
2. Link the new runtime and verify:

   ```bash
   ~/.ai-god/repo/install.sh --agent copilot
   ```

   ```bash
   ~/.ai-god/repo/install.sh --check
   ```

3. First session in the new runtime: compare its adapter's "Model mapping" with the models it
   actually offers; update the table if it drifted (a change like any other).
4. Continue each open task from its task conversation and its one plan file, if it is still being implemented.

## Paths the skills write

Plans and drafts a skill keeps for a task go to the overlay: `local/plans/<project>/<TASK-ID>-<slug>.md`, reached as
`~/.ai-god/repo/local/plans/<project>/`. The overlay and the public tree both leave the folder untracked, so nothing in
it is committed; the developer deletes its files. Projects keep no plan folder of their own. No workflow state, segment,
handoff, review or escalation files exist. Personal skills in the overlay may keep their own config there.
