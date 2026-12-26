# Data, state and contracts

Read this when the change touches state, derived values, a cache, an API, a schema, storage, a migration, a worker,
an integration or a payload.

**Settle the contract before the implementation.** A plan that details the code and leaves "the other side will
return it" as one sentence has deferred the part that can void the estimate.

## Contents
- [Who owns the fact](#who-owns-the-fact)
- [Missing is not a value](#missing-is-not-a-value)
- [Request and response](#request-and-response)
- [Freshness and concurrent writes](#freshness-and-concurrent-writes)
- [Storage and migrations](#storage-and-migrations)
- [Workers, jobs, integrations](#workers-jobs-integrations)
- [Caches, indexes, generated files](#caches-indexes-generated-files)
- [What a plan carries](#what-a-plan-carries)

## Who owns the fact

Write down the producer, every consumer, where the value is validated, where it is stored, and what the source of
truth of the contract is (a schema file, a generated client, hand-written types, a document). What is current, what
is intended, what is a migration state, what is not supported. A question the repository and the documents cannot
answer is a dependency on someone else, and goes into the risks.

- **One owner per fact.** It publishes; consumers ask for a change and do not write into it. Two places that can
  write one fact will disagree, and the report will say "sometimes it shows the old value". Tells: two writable
  copies; two jobs that sync each other; a module writing into another's storage.
- **A value whose meaning the owner defines is not recomputed by a consumer**: prices, taxes, eligibility,
  permissions. Formatting and order are the consumer's own.
- **Every representation of a fact needs a reason**: a boundary it crosses, a lifecycle, a consumer that needs that
  form. A shape that only renames fields is one more place to forget.
- **Derive, do not carry.** A cheap, deterministic value is computed where it is used. Storing it needs a reason:
  a snapshot with audit meaning, a contract someone else owns, or a measured cost.

## Missing is not a value

Never turn "missing" into a legitimate value in silence. A default of zero, an empty string or an empty list states
that absent and zero mean the same.

| Erased difference | What it says |
|---|---|
| no rating yet, rated zero | a new item is bad |
| price unknown, free | a paid item is free |
| not loaded, empty | nothing was found, while loading |
| the request failed, no results | an empty result instead of a retry |

Keep the absence, return a result that tells the cases apart, or fail, and let the consumer choose what to show.
Check the consumers that aggregate, sort and report too: a silent zero ruins an average.

## Request and response

- Status codes and error shapes, with the ones a consumer must tell apart.
- Required, optional and nullable **per lifecycle state**: a draft, an imported and an old record do not have the
  shape of a published one. Do not tighten a shared type to the case in front of you.
- A new enum value reaches consumers that do not know it: every switch over it needs a defined default.
- Who owns pagination, sorting and filtering.
- Permissions and tenant scope.
- Is there a deployed client that keeps sending the old shape?
- An empty string and a null are often validated differently: normalise at one place and confirm the other side
  accepts what you send.
- **Every field a response gains has a consumer.** Internal notes, permissions, other users' data and personal
  fields end up in logs, crash reports and client tools.

## Freshness and concurrent writes

- "There is data for X" and "data for X was fetched for this use" are two facts. A claim about availability, price,
  permission or "no results" rests on the second.
- A freshness mark is keyed by the requested identity, not by "a request is running", and is settled by failure too.
  A matching identity proves the data is about the right entity, not that it is current.
- In a group of requests, each settles its own mark: a failed sibling must not settle it.
- **A save of the whole entity writes back everything read earlier.** Send the changed fields, or lock and reload.
- Anything that holds an entity holds its key, and the reader compares it with the one it asks for.

## Storage and migrations

- Ownership, nullability, uniqueness, foreign keys, the indexes the new query needs.
- Is there a **backfill**, and what do readers see for rows not yet filled?
- Is the change destructive (a dropped column, a tighter constraint, a changed enum), and how do you go back?
- Old and new code run at the same time during a release: add, write both, move the readers, then remove.
- Transaction boundaries, and what a partial failure leaves.
- Retention of anything personal.

A different table or storage shape is proposed only for a concrete problem of integrity, speed, privacy or upkeep.

## Workers, jobs, integrations

- Registration, scheduling, routing: a timer, a one-off job and a consumer have different rules.
- Retry and acknowledgement, **idempotency**: what happens when one message arrives twice.
- Where a silent failure shows, and whether anybody sees it.
- Outbound: timeouts, rate limits, idempotency keys, verification of callbacks, what a partial failure means to the
  user.
- No secrets, tokens, payment or personal data in logs, with enough context left to debug.
- A synchronous external call on a path a user waits on is a product decision.

## Caches, indexes, generated files

- What invalidates it, what is seen until then, and whether the key holds everything that varies (language, role,
  tenant, flag).
- Fan-out and queries in a loop.
- Generated types, schema documents, fixtures and mocks are claims, as old as their last generation. Confirm against
  the running behaviour; name the command that regenerates, the files not edited by hand, and who updates the
  documents.

## What a plan carries

The operation with its request and response and the nullability by lifecycle; the errors a consumer tells apart and
what each does; the migration or backfill with the way back; the generation commands in order; the dependency on
another team with the concrete thing awaited; what can regress on **every** consumer, not only the one in scope.
