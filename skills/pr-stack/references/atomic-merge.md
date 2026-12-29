# Atomic merge of a native GitHub stack

Use the agreed target branch as the stack trunk. Keep one PR per slice for review. For direct merges only,
the developer lands the whole stack in one [atomic operation](https://docs.github.com/en/pull-requests/reference/stacked-pull-requests#merge-methods).
Squash produces one commit per PR on the trunk. No integration branch or extra PR is needed.

## Migration checks

Before approving the map, identify the migration paths, runner and rollout order from the project.
Check the source history and each successive slice, including review fixes. For example, from the
repository root, with the actual merge base, source tip and migration directory:

```bash
git log --no-renames --name-status <merge-base>..<source-tip> -- <migration-dir>
git diff --no-renames --name-status <lower-tip> <slice-tip> -- <migration-dir>
git diff --no-renames --name-status <merge-base> <stack-tip> -- <migration-dir>
```

Use the merge base below the first slice. Record each expected migration ID, path and owning
business slice. After build, after restack and before merge, verify every expected file and its
reviewed contents in the top tree. Check for version collisions against the current trunk.
Stop on missing, unexpected, overwritten or duplicate migrations. A final-commit diff alone
can miss a migration added earlier. Resolve intentional replacements in the map before proceeding.

The running backend and workers must still read and write during rollout and after a code rollback.
Check defaults, constraints, locks and backfill ordering. Document recovery for partial execution.
If a change drops, renames or narrows a live contract, defer it to a later deployment after old
readers and writers are gone and required data has been migrated. This also applies to cleanup.

## Before handing over the merge command

1. For a deployment branch, check the target workflow. It must deploy the resulting trunk revision on a trunk
   push, without deploying each PR closure. Keep per-PR CI. Report missing or unknown deployment
   coverage separately. Never infer a successful migration from a typecheck.
2. Run `slice status --manifest <manifest>`. From the top slice branch in the correct repository,
   compare `gh stack view --json` with the manifest and actual PR heads. Confirm the trunk, every
   PR number, order, head branch and approved SHA. Stop on incomplete coverage, drift, partial
   merges or a stack already queued. A successful status alone does not establish readiness.
3. Confirm every PR is open, ready, approved and passing required checks. Verify GitHub allows
   squash and reports a linear stack. If GitHub requires a rebase, stop for the developer.
   After any rewrite, reconcile the manifest with freshly verified tips and repeat the migration,
   review and CI checks. Never substitute new SHAs by hand or force-push.
4. Check every PR with `gh pr view <number> --json autoMergeRequest` in the target repository.
   Require an explicit null for each. An existing [auto-merge request](https://docs.github.com/en/pull-requests/reference/stacked-pull-requests#auto-merge)
   can land a prefix or race the manual merge. Stop if any request exists or cannot be verified.
   Flag this risk as soon as the stack is published, before marking drafts ready.
5. Inspect the branch protection and rulesets applying to the trunk. Stop unless you can confirm
   that no merge queue applies. Even a squash queue can land PRs in separate groups and
   [ignores the CLI merge method](https://docs.github.com/en/pull-requests/reference/stacked-prs-cli-commands#gh-stack-merge).
   Report the blocker to the developer. Never change settings, disable auto-merge or bypass rules.
   Recheck all conditions after the developer resolves a blocker.

Only then give the developer this command, from the verified top branch in an interactive terminal:

```bash
gh stack merge --squash
```

The agent never runs it. Confirm the entire stack through the top PR and the squash method in
the prompt. Cancel on any mismatch. Never merge a prefix or fall back to individual PR merges.
Cancel if the prompt offers queueing. If GitHub unexpectedly queues the stack, report the
risk of partial deployment immediately and check which PRs and revisions have landed.

## After merge

Verify all PRs are merged. For a deployment branch, identify the resulting trunk SHA from the top PR and check the actual
push-triggered deployment runs for this landing, including any intermediate revisions. Record
the run links, count, head SHA and migration results. Expect one deployment for a single trunk
push. Atomic Git integration does not guarantee one workflow run or a transactional database
rollout. Report missing, duplicate, failed or unverified runs. Do not retry deployments or
migrations automatically.
