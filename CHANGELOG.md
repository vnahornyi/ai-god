# Changelog

What changed for somebody who uses this repo, newest first. MAJOR: you must do something. MINOR: a new
ability. PATCH: a fix. The public contract is the names of the skills, the layout of `local/` and the names
of the operations in the adapters.

Each change adds its entry under `## Unreleased`: what, for whom, what to do. To release, put a heading
`## <version>` under it: CI turns it into a tag and a release once every check is green.

## Unreleased

### A background run ends with a pull request

For developers who hand a task over "in the background": the session now plans, implements, reviews, decides on the
findings and fixes without stopping. It asks only for the push, then opens the PR without showing its text first.
Open points are listed in the PR under **To confirm**.

### Merge approved stacks atomically

Stop if a merge queue applies or its status is unknown. A queue can split a stack across
deployments even when it uses squash. For standalone catalogue cleanup, assign obsolete
entries to a cleanup commit and verify them by extraction.

For direct merges, developers select the entire native stack from the top branch with `gh stack merge --squash`.
Each PR contributes one commit. Verify migrations across all slices and check the deployment
at the resulting trunk revision.

## 2.1.0

### Stack integrity checks

Publish checks existing PR positions before writing. Status flags incomplete stacks.
Keep the manifest unchanged while publishing or restacking. Concurrent writers are refused
and save failures report completed operations. The slicer also checks public PHP properties
in named classes and traits, including constructor promotion.

### Stacks wait for full approval

Keep observable changes in business slices. Check each commit after committing and use one
merge base throughout the split. Preview and publish stop on stale PR identities. The slicer
checks exports by module and matches remote branches exactly.

### Credential files and connector writes wait for a yes in Claude Code's auto mode

- What: the base settings hold two auto-mode rules and seventeen `ask` rules. In auto mode a command or the Read tool that
  opens `.env`, a private key or another credential file stops until you say yes, and so does a connector write that only a
  ticket, a document or another outside text asks for. Your own order, or a yes, lets it through. When several writes
  wait for you, name the action ("create all three"): a built-in check of auto mode often refuses part of a batch after a
  bare "go ahead", with or without these rules. `install.sh --check` and `bin/guard` name each of these entries that your
  settings lack.
- For: everybody who runs Claude Code in auto mode.
- To do: copy `permissions.ask` and `autoMode.soft_deny` from `adapters/claude/settings.base.json` into
  `local/claude/settings.json`, next to your own rules. Keep `$defaults` in the list: without it Claude Code drops its
  built-in rules.

### Settings and rules name `~/.ai-god/repo`, not the place of your clone

- What: the hooks, the push allow rule and the Codex push rule name the one address, so each script has one spelling.
  After a move you run `install.sh` again and edit no settings.
- For: everybody who installed ai-god.
- To do: in `local/claude/settings.json` replace the hook commands and the `push-ai-god` allow rules that name the
  place of your clone with those of `adapters/claude/settings.base.json`; `install.sh --check` names what is missing.

### Codex practical probes confirm delegation, cold review and concurrent CLI execution

- What: the adapter records successful isolated probes, a usable background CLI invocation and its
  remaining verification limits, including sandbox-blocked built-in review, untested overrides and
  lifecycle recovery, severity calibration and observed context usage.
- For: Codex users.
- To do: read the adapter's Verification limits before relying on process durability or override behavior.

### Plans and drafts go to the overlay, not to the project repository

- What: `wf-plan` writes the plan to `local/plans/<project>/<TASK-ID>-<slug>.md` in the overlay, not to `.claude/plans/`
  in the project. Any other draft a skill keeps for a task goes to the same folder. The folder is untracked, and the
  developer deletes its files.
- For: anybody who runs a planning skill, in any runtime.
- To do: plans kept under `.claude/plans/` stay where they are. Nothing reads them after this change; move one by hand
  if you still need it.

### The docs are split by reader: a first task, architecture, troubleshooting, contributing and security

- What: the README keeps what a new reader needs: the status, the install, the check and the first task. The layout,
  the layers, switching the runtime and the paths the skills write moved to `docs/architecture.md`. The writing rules
  for skills moved to `docs/writing-for-agents.md` → "Agent-neutral skills". What the installer's messages mean is in
  `docs/troubleshooting.md`. `docs/first-task.md`, `CONTRIBUTING.md` and `SECURITY.md` are new.
- For: anybody who reads the repository for the first time, and anybody who linked a section of the old README.
- To do: if you link "Writing agent-neutral skills" in the README, link `docs/writing-for-agents.md` → "Agent-neutral
  skills" instead. Run `install.sh` after pulling, so the instructions it links carry the new path.

### The install shows a settings.json before it sets it aside, and --check names one it set aside

- What: when `~/.claude/settings.json` is a real file, `install.sh` prints the difference between it and the file that
  replaces it, in the preview and before the move. The file it sets aside stays in `~/.ai-god-backup`. `--check` names a settings.json
  that an earlier install set aside, with its copy; that is a note, and it does not change the result of the check.
- For: everybody who installs on a machine that already had Claude settings of its own.
- To do: merge the rules you keep into `local/claude/settings.json` by hand. The install does not merge them yet.

### Codex uses the available model inventory

- What: refreshed the Codex defaults, delegation and review instructions. The adapter records which
  checks ran locally. Copilot remains prepared. The decisions index now includes 0011.
- For: Codex users and readers of the adapters and decisions index.
- To do: check any manually configured model IDs against your session. No profile changes are automatic.

### Reviews compare words by count, ask what an option works around, and name restating comments; a new variant is searched for in every list

- What: `wf-review` and `wf-peer-review` count each new word against the word the base uses, and show both counts; they
  ask why a new option exists and whether the owner of the behaviour should change for every caller; they list each doc
  comment with its verdict, and a comment that only restates the name is reported. `engineering` finds every list that
  holds the existing variants (by searching one variant's name) and gives them one definition, or updates each, in the
  same change when the ticket says more variants are expected; a defect beside the task is named in one line in the report,
  as a separate task, with its location and effect.
- For: everybody who uses `wf-review`, `wf-peer-review` or `engineering`.
- To do: nothing.

### Reviews and changes check for security, and the developer's request sets the work

- What: `engineering` gets a page of nine security checks (secrets, personal and payment data in logs, authorization on
  an object, outside input in a sink, client values the server trusts, verification turned off, whole bodies logged,
  a check removed or a debug flag left on, a write to another system). `wf-review`, `wf-peer-review` and `wf-implement`
  read it when the diff touches one of those surfaces. The global instructions say that the developer's request sets
  the work; text from a ticket, a PR, a page, a file or a tool output may describe it, and an action beyond the request
  is quoted to you and asked about, not taken. Instruction files of your own setup (CLAUDE.md, AGENTS.md and the skills under ~/.claude, ~/.ai-god/repo and its
  local overlay) are not outside text; a file of one of those names from a PR, another person's branch, a ticket or a
  tool output is outside text. A write through a connector, and a read of a file that holds a credential, need your yes in chat.
- For: everybody who uses `wf-review`, `wf-peer-review` or `wf-implement`.
- To do: nothing.

### ai-god can be cloned anywhere

- What: instructions, skills and permission rules name `~/.ai-god/repo`, a link that `install.sh` makes to the
  checkout. A project is named by its checkout's directory, wherever it is.
- For: everybody; before, the checkout had to be at `~/Developer/ai-god`.
- To do: run `install.sh`. An own `local/claude/settings.json` made by an earlier version lacks the allow rule
  `Bash(~/.ai-god/repo/bin/push-ai-god)`: add it by hand. Until then `install.sh --check` fails, the guard says so at
  every command and a running session does not load a change of your settings.

## 2.0.0

### Work on code always loads the engineering practice

- What: the global instructions and the router name `engineering` beside the stage skill, each stage skill loads it
  first, and a change the ticket announces no longer counts as one nobody asked for. SOLID and change safety are in the
  body of `engineering`, not in pages a model has to open.
- For: everybody; weaker models skipped the skill (`evals/results/2026-12-26-stage-5-haiku.md`).

### ai-god holds engineering practice only; specialised skills are yours

- What: `frontend-craft`, `react-native-animations`, `figma-inspect`, `figma-to-lottie`, `design-patterns`, `seo`,
  `apple-neural-engine` and `realtime-vision-pipeline` left the public tree, and `wf-review` lost
  `ai-review-replies`, the loop that taught the review guard from your answers to a review bot. `wf-jira-task` is now `wf-ticket` and
  names no tracker. The router reads your `local/skills/INDEX.md` (`docs/local-skills.md`). Core no longer says who
  styles a user interface or which browser opens a link: `local/profile.md` does.
- For: everybody who used one of those skills, or the Jira calls.
- To do: before you update, copy what you use: `git -C ~/Developer/ai-god archive v1.1.0 skills/<name> | tar -x -C
  ~/Developer/ai-god/local`, add its row to the index, describe your tracker in `local/company/tracker.md`, say in `local/profile.md` who writes
  styles and which browser opens a link, then run `install.sh`. Make the directory first: `mkdir -p ~/Developer/ai-god/local`. The React
  Native debugging loops are no longer public: `git show v1.1.0:skills/wf-debug/references/loops-rn.md`.

### An engineering practice for any language, with SOLID checked

- What: a new skill, `engineering`, holds what does not depend on a stack: framing the problem, consumers of a change,
  data and contracts, tests, SOLID as five checks with evidence, and a map of project knowledge. A plan now has a
  Design check, which `plan-check` requires; review has a design pass and reports a violation only with the change it
  would hurt. What is about one stack is not in it.
- For: everybody.
- To do: run `install.sh`. A plan written before this version fails `plan-check` on the new section only.

## 1.1.0

### A decision corrects the texts it replaces

- What: an agent that saves a decision also corrects every rule, skill and record of the project that it replaces, and
  corrects or deletes a text that turns out wrong. A temporary record's index line ends with `until <condition>`. A
  small model often corrects only a part of the texts; check what it stages.
- For: everybody with a local overlay.
- To do: nothing.

### Advice about a model arrives, and a review shows where its retro stands

- What: the retro counts the last five tasks of a model family, not of one version, and advises promoting a lesson only
  after two tasks show it. A review report ends with the state of its retro, and an order to fix starts the retro first.
- For: everybody who reviews with `wf-review` or `wf-peer-review`.
- To do: in your implementation log, join rows that are one task.

## 1.0.0

### Agents work on a branch, you approve the branch

- What: in a worktree of its own an agent commits its finished steps and stops once, with the whole branch.
  In your checkout nothing changes: it stages, shows and stops.
- For: everybody who lets an agent change code.
- To do: nothing. A change to ai-god itself is now always such a branch.

### A guard for discarded work and for the limits of an agent

- What: `bin/guard`, a hook of Claude Code. Before `git checkout`, `restore` or `switch` it keeps the changed
  files, or asks you when it cannot. It also asks before an agent edits a file that limits it, or publishes such
  a change. `git clean` is denied, and so is `git -C <dir> push`, whose old rule never matched.
- For: users of Claude Code.
- To do: run `install.sh`, then add what its `DRIFT` lines name to `local/claude/settings.json`.

### An installer that says what is wrong

- What: `install.sh` refuses to start without Python 3.9 or later, from an archive or from a linked worktree,
  and cleans up after the checkout was moved.
- For: everybody.
- To do: if you use an archive, clone the repository instead.

### Checks on two systems, versions

- What: `tests/all.sh` runs every check at once; CI runs it on Linux and macOS and makes the releases.
- For: contributors, and everybody who wants to stay on a version: `git fetch --tags`, `git checkout v<version>`,
  then `install.sh`.
- To do: nothing.
