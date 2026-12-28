# Runtime adapter — Codex

HOW the shared workflow (`skills/ai-workflow`) runs in Codex. Shared rules are not repeated here.

**Status: partially verified.** On macOS, 2026-12-28, checked installation, instruction and skill
discovery, session tool schemas, model inventory, CLI help and local push policy with
codex-cli 0.180.0-alpha.5.1. Practical probes also completed delegated implementation, cold agent
review and a concurrent CLI run in a separate Git worktree. See Verification limits below.

## Verification limits

On 2026-12-28 an isolated page-counting fixture exercised these paths:

- A child with `fork_turns: "none"` wrote a function and passed four boundary assertions.
  The parent independently reran the assertions against the resulting file.
- A separate cold reviewer reproduced the planted partial-page defect against the supplied contract.
  The first attempt stopped without Git context; a Git fixture let the working-tree review proceed.
  Detection passed. Its P1/BLOCKER rating was excessive for this synthetic fixture, so severity
  calibration remains unverified.
- A separate `codex exec` session ran concurrently with the parent in its own branch and worktree.
  It wrote the function, returned exit 0 and emitted `turn.completed`. Four assertions passed again
  in the parent. This establishes concurrency within the active tool session.

The delegated agents inherited the parent model. The CLI used no explicit model override; its
exact model and effort were not verified. Model and reasoning-effort overrides were not exercised,
and child reports exposed no exact model ID or effort. Background survival after desktop closure,
restart/resume, cancellation and crash recovery remain untested. The supplementary built-in review
command could not initialize because app-server access was denied by the sandbox; the independent
agent completed its own code inspection and executable reproduction.

The CLI reported 129989 input tokens, including 108780 cached, and 978 output tokens for this small
probe. These are one run's usage, without a cost estimate or general performance claim. Startup
warnings about plugin icons and state database fallback did not prevent completion.

## Model mapping

Call `list_agent_models` before choosing an override. Check both ID and effort against its result.
These defaults reflect the session's model descriptions, without a comparative benchmark.
If a pair is missing, inherit the parent when suitable or report the gap before a required escalation.
The table cannot change the active session. Report its actual model and effort only when exposed.

| Class | Model | `model_reasoning_effort` | Notes |
|---|---|---|---|
| FRONTIER_REASONING | `gpt-6.3-astra` | `medium` | Default for planning, architecture decisions, complex investigation, and escalation questions |
| FRONTIER_REASONING — high-risk review or critical escalation | `gpt-6.3-astra` | `high` | Use for security, data-loss, architectural, or materially ambiguous decisions |
| STRONG_GENERAL | `gpt-6.1-terra` | `medium` | Default for implementation from a verified plan, ordinary fixes, refactors and tests |
| STRONG_GENERAL — complex implementation | `gpt-6.1-terra` | `high` | Only for unresolved cross-system behaviour, repeated failed attempts, or materially conflicting constraints |
| FAST_ROUTINE | `gpt-6-luna` | `low` | |

Use FRONTIER_REASONING for debugging and independent review. Keep FAST_ROUTINE to scripted
evidence and mechanical transformations. Do not use `ultra` for workflow stages.

## Run modes

Both run modes (`wf-plan`) use the STRONG_GENERAL row until a cheaper implementer is measured with
`evals/`. A `background` run follows `wf-implement` → `references/background.md`: create its worktree with the `worktree` skill
(`wt new <branch> --from <base> --no-open`, use the agreed base and follow sandbox permissions) and start a new Codex session in
`<repo>.worktrees/<branch>` beside the main checkout with the plan's absolute path.

The practical probe used `codex exec --ephemeral --no-subagents --sandbox workspace-write --json
-C <worktree> -o <result-file> <prompt>` through the shell tool, which returned a running session ID.
Keep stdout as JSONL and stderr separate. Poll that session while doing independent work, then check
exit status, `turn.completed`, the worktree diff and executable results. Supply closed stdin
(`< /dev/null`) when no additional prompt input is intended. Apply the active sandbox approval
policy to launching the CLI. A process-session ID does not establish durability after app closure.

## Capability discovery

| Capability | How to tell |
|---|---|
| Current model and effort | Use explicit session metadata. Configuration defaults may be overridden. |
| Subagents | Check the live collaboration tool schemas and delegation instructions. |
| Browser, signed-in | Check the selected browser's visible session when needed. |
| MCP servers | Discover available tools in the session before assuming access. |
| Git, filesystem | Check workspace roots and the real Git directory, including worktree metadata. |
| Sandbox / approvals | Follow the active policy for each operation. If a required write is blocked and escalation is unavailable, report the exact unfinished step. |
| Worktrees | Use the shared `worktree` skill for the repository layout. |
| Background / parallel | A parallel agent shares the checkout here. A separate run needs its own worktree. |
| Context / usage signal | See below. |

## Subagents

Delegate only when authorized by the active session instructions and requested by the developer
or applicable instructions. Inherit the model unless an override is explicitly requested by the
developer or applicable instructions. Use a self-contained brief with `fork_turns: "none"`.
Include “Do not spawn agents. Subagents never stage, commit, or push.” in every brief.

| Operation | Codex |
|---|---|
| Spawn a code-writing subagent | `spawn_agent` with `task_name`, the brief as message, `fork_turns: "none"`, `model`/`reasoning_effort` per class only when authorized |
| Spawn a read-only investigator | `spawn_agent` with an inspect-only brief — there is no read-only agent type, so the brief carries the fence |
| Wait for the result | `wait_agent` without an agent name, then inspect mailbox updates, only when the next step is blocked on it |
| Send a correction | `send_message` while the agent is active; `followup_task` to deliver a correction and start an idle agent |
| Continue a finished agent | `followup_task` with the next self-contained instruction |
| Release | No explicit release operation; a completed agent stays idle and needs no action |
| Escalate one question | `spawn_agent` with `fork_turns: "none"`, `model` + `reasoning_effort` for FRONTIER_REASONING, message = one self-contained question with verified evidence; answer only, do not edit code |

Agents share files here. Give writers disjoint paths, check their diffs and preserve unrelated edits.
A read-only brief is a behavioral instruction. Use a real sandbox if isolation is required.

## Cold reviewer

Independent review with `stay` uses a cold subagent. Do not fork the implementation conversation.
Send a concise, self-contained prompt with only the task request and acceptance criteria, ticket and
authoritative MCP references, exact diff range and changed-file scope, PR reference (or that no PR
exists), and the review contract. Tell the reviewer not to open or pixel-compare the same Figma file;
visual parity is human QA. Use FRONTIER_REASONING (`high` for the high-risk cases in Model mapping). The reviewer retrieves docs and PR description itself, then returns the review in its response. Do not write a review handoff or artifact file.

```text
You are the independent reviewer. Do not spawn agents or edit files. Subagents never stage, commit, or push. Review <diff scope> against
<task request and acceptance criteria>. Retrieve <ticket/docs references> through the configured
MCP and inspect <PR reference> (or note no PR exists). Load the wf-review skill and follow it.
Check the implementation, business rules, contracts, documented design behavior, regressions, and
PR description claims. Do not reopen Figma or compare pixels. Return only actionable findings plus
what you checked and could not verify.
```

Always use `fork_turns: "none"` for this subagent. Do not pass implementation conclusions,
confidence, or candidate issues. If independent review is unavailable, do not call a same-context
self-check independent.

## Browser

Follow global instructions → Browser use. Prefer an appropriate connected tool when available.
For browser work follow the live computer-use schema and its handoff rules. Verify sign-in through
visible UI. If access is unavailable, use the relevant skill's fallback.

## Review engine

`codex review --help` lists `--base`, `--commit` and `--uncommitted`. Choose the exact scope if
using the CLI for supplementary checks. Keep `wf-review` and `wf-peer-review` responsible for the
review contract and independent context.

## Context and usage signal

Use reported context and quota signals only when available. Treat them separately. After
compaction resume from the request, current diff and existing plan per `ai-workflow` §6.

## Start a session

The developer starts the runtime. Continue from the task request and, if implementation is still
underway, its single plan file. For a fresh implementation session, include the plan path in the
prompt. For review, use the cold-review prompt above; do not pass the plan file — the reviewer
establishes intent from the task and its sources.

## Permissions

- `adapters/codex/rules/ai-god.rules` → `~/.codex/rules/`: `git push`, `gh repo sync`, `git add .`/`-A`,
  `git commit --amend`/`--no-verify`, `git rebase`, `git reset --hard`, `git clean`, `git stash drop`/`clear`/`pop`/`apply` and
  `git branch -D`, `git stash push`/`save`/`-u` forbidden (a bare `git stash` cannot be matched apart from
  `git stash list`); `bin/push-ai-god` allowed (install.sh writes its absolute-path form to
  `~/.codex/rules/ai-god-push.rules`). Prefix rules match leading tokens only, so a
  flag placed after other arguments is not caught — the Git rules still apply.
- Check the installed rules with `codex execpolicy check --rules ~/.codex/rules/ai-god.rules git push`.
  Expect `forbidden`. This tests rule matching only. Follow the global Git rules in every shell.
- Claude's `bin/guard` hook does not run here. Preserve local edits before any destructive action.
- Leave user configuration unchanged. For an explicitly selected CLI model use `codex --model <id>`.
  Check `codex --help` for profile syntax on the installed version.

## Skills and instructions

- When skill names collide, resolve the installed link and read the ai-god version by path.
  For the router use `~/.ai-god/repo/skills/ai-workflow/SKILL.md`. Leave other copies intact.
- Skills: `~/.codex/skills/<name>` → `ai-god/skills/<name>`, one link per skill next to Codex's
  `.system` skills. Mention by name (`$ai-workflow`) or let the description trigger it.
- Global instructions: `~/.codex/AGENTS.md` → `ai-god/global/AGENTS.md`; project `AGENTS.md` files are read
  from the repo (`CLAUDE.md` is not, unless `project_doc_fallback_filenames` lists it).
- Project memory: not auto-loaded — `AGENTS.md` → "Project memory" tells the agent to read it.
