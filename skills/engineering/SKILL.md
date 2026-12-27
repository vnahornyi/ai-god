---
name: engineering
description: Use together with the stage skill for every plan, implementation, fix, debugging or review of code, in any language; load it before the task's files are read.
---

# Engineering — what holds in every language

Without this skill the change is judged by the habits of one language and the file in front: a consumer nobody
opened, a second owner of one fact, a fix that covers only the case that was reported, a green test that never ran
the code.

## The primary bias

**The smallest change that solves it.** Establish what "solved" means first; then choose among the ways that do
solve it, at the narrowest layer that can.

- Between ways that are equally valid: fewest files, least contract change, lowest operational risk, easiest to
  revert. Not fewest lines.
- Keep the existing contracts unless the task asks to change them.
- No abstraction, option, fallback or retry that the task did not ask for. Duplication costs less than the wrong
  abstraction.
- A problem beside the task is not fixed and is not a finding of this change: the report names it in one line as a separate task, with `file:line` and its effect.

## What wins when two texts disagree

The developer (chat, then `local/profile.md`), then the project (its rules, its memory, the idiom of the code around the change), then a
specialised skill, then this one. A rule here is the default where the project is silent.

## Before the first change

Read the nearest code that does the same kind of thing, find who uses what you are about to change, and find the
command that proves it works. What the repository states is read there, not remembered; the first time in a project,
answer the questions of `references/project-knowledge.md` that the task touches.

## SOLID on units of change — mandatory

The developer's standard for every paradigm. A **unit** is whatever changes on its own: a function, a module, a
class, a component, a table, a query, a service, a pipeline step. The principles are not explained here; this section
says what to check, what proves a violation, and when to leave the code alone.

Two limits stand above the table. The change stays as small as the task: this says where **new** code goes, not that
old code is refactored. A variant that nobody asked for is no reason for an abstraction.

**A change the task itself announces is asked for.** "A second supplier joins next quarter", a follow-up in the ticket
or the plan:

- the next variant would have to edit two or more places that must agree → give them one definition now, in the same
  task (one table or one function), in the module that owns the variants and not as a new setting, and nothing more: no
  base class, registry or factory;
- your new code would put a mechanism (a network call, a query, a clock) inside a business rule → the mechanism gets a
  function of its own, so the rule runs without it.

The places that must agree are found by search, not read off the ticket. Grep the code for one existing variant's name
in quotes (for a channel, `"email"`): every list, tuple, dict or branch that holds it is one of those places. A ticket
that expects more variants ("we expect more channels later") announces the change, even when it names one file. A list
that drops an unknown variant without an error (a count, a lookup with a default) hides the gap, so it is part of the
change.

A list or a switch that must know the new variant for the task to work is part of the
task, named or not. This covers what the task edits anyway. A place it does not touch, or a file outside the plan, is
named and proposed, not changed; the places the search above finds are not such a place. Where the task does edit them,
naming the gap instead of closing it leaves the violation in place.

### The five questions

| | Question about each new or reshaped unit | Evidence that it is broken | Not a violation |
|---|---|---|---|
| S | Whose request would change it? | two unrelated requests, from the task or the history, edit the same unit | a long unit with one reason to change |
| O | What has to be edited to add the next variant? | one more variant edits two or more places that must agree | one switch in one place that fails when a case is missing |
| L | Does every implementation keep what callers rely on: empty, error, units, order, side effects? | a caller has to know which implementation it got | a difference that the contract states |
| I | Does the caller receive only what it uses? | a change of an unused field or option forces a change, or a leak, in the caller | a small shared record used whole |
| D | Can the business rule run without the network, the database, the clock? | the rule imports or builds the mechanism | a direct call in code that holds no rule; an interface with one implementation is itself the smell |

### Where each form of code hides it

| Form | Look at |
|---|---|
| Classes and types | subtypes that throw, ignore or return less; wide base types |
| Functions and modules | flag parameters; one list of variants kept in two files; a rule that opens its own connection |
| Data | one table or record edited for two purposes; a column whose meaning depends on another |
| Services | a consumer that needs the producer's internals; a deployment that must happen in two places at once |
| Pipelines and configuration | a step that does two teams' work; an environment name checked inside a rule |

A script, a query or a configuration file gets the same five questions. Code without callers needs no answer to L
and I.

### A violation is a change scenario

Name the change and the places it has to touch: a change from the task, the plan, the history or a ticket, not one
you can imagine. **No such change → nothing to report.** "Consider extracting" and a principle's name without a
scenario are not findings. When the code already does something wrong (a broken contract), report that, at the
severity of what it breaks.

### What each stage does

| Stage | Does | Writes |
|---|---|---|
| Plan | answers the five questions for each new or reshaped unit, before the steps | the plan's Design check, or "no unit changes shape" |
| Implementation | checks the diff before handing it over | each violation kept and why, or one line that none was found |
| Debugging | asks which question the cause broke, when the fix reshapes a unit | one line with the cause |
| Review | a pass of its own over the changed units | findings with their change scenario; nothing for a principle that holds |

A violation that was there before the change, and that the change does not make worse, is named once as a separate
task and not fixed. Names of option, layer and extraction questions: `wf-review` →
`references/reader-questions.md`.

## Changing what others use, and saying what was verified

The usual escape: a change that is correct where you looked and wrong in two places you did not open.

### Consumers, before the edit

For every name you change (function, type, constant, endpoint, field, column, message, flag, file format), find who
uses it and read each use. Search by the name and by the module that declares it. Answer per consumer in one line:
unaffected and why, or what changes for it.

These are bigger than they look, and the developer hears about them before the edit:

- a consumer in another module, package or service;
- a changed **default**, **optionality** or **return shape**: callers break with no error;
- a name exported from a shared package or a public interface.

**Widening is safe, narrowing is not.** A new optional field is safe for callers and still not done: it needs a
reader, and it must be passed on at every hop (a builder, a payload, a stored record). Trace one real flow to its
end; a field dropped on the second hop fails as wrong data, not as an error.

When you derive from shared state, list its **writers** too, not only its readers.

### What a search for the name does not find

| Change | Also affects |
|---|---|
| Request or response shape | other readers of the same endpoint; stored or cached copies of the old shape |
| Cache or storage key | invalidation elsewhere; entries written by the previous version |
| Persisted format | **existing data**: it must still parse, or be migrated |
| Event, message or log schema | consumers, dashboards and alerts built on it |
| Configuration or environment variable | every environment that sets it, and the one that does not |
| Public name, route or address | links, scripts and integrations outside the repository |
| Anything logged or sent as telemetry | the pipeline and everyone who reads it: it can carry personal data |
| Dependency version | what it pulls in, and what requires the old one |

Your machine has the new shape of stored data because you developed against it. A real installation has the old one.

### Before it is handed over

Read the whole diff, from the base of the branch, as someone else's work you will answer for:

- Which sentence of the request can you not point to in the diff? Which part of the diff did no sentence ask for?
- What would a picky reviewer raise first?
- Leftovers: debug output, commented code, a temporary flag, a value made up to get past an error.

### What to check by hand

Derived from this change, never a template: the change itself; **one case per consumer** from the list above; the
empty, failed and slow states of what was touched; the round trip of a value you added to a record or a payload,
read at its end; the surfaces of the table that apply; and what no test covers. One case is one line: preconditions,
action, expected result. Cut "test the main flows".

### Reporting

- What could not be verified is said: an environment you cannot run, a flow that needs state you do not have. An
  unverified item inside "done" is worse than a gap that is named, because nobody checks it again.
- A skipped test or check is named with its reason.
- A guess is marked as a guess.

## Pages

SOLID and change safety are above: they hold in every stage that touches code. **Read your stage's Always page now, in
the same step, before the task's files**: a page not read is a check not made. The others when the work has them.

| The work | Page |
|---|---|
| Deciding the shape of a change: a plan, or a fix whose narrow and durable forms differ | `references/problem-framing.md` |
| Data, state, an API, a schema, storage, a migration, a job, an integration, a cache | `references/data-and-contracts.md` |
| Writing or reviewing tests, or believing what a run says | `references/testing.md` |
| The first change in a project; where something learned is kept | `references/project-knowledge.md` |
| A task or diff that touches outside input, authorization, logs or telemetry, secrets or config, personal or payment data, outbound requests, or a write through a connector | `references/security.md` |

| Stage | Always | Also, when the work has it |
|---|---|---|
| `wf-plan` | problem-framing | data-and-contracts, testing |
| `wf-implement` | – | data-and-contracts, testing, problem-framing, security |
| `wf-debug` | testing | data-and-contracts |
| `wf-review`, `wf-peer-review` | problem-framing | data-and-contracts, testing, security |
