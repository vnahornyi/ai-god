# SOLID on units of change

The developer's standard for every paradigm. A **unit** is whatever changes on its own: a function, a module, a
class, a component, a table, a query, a service, a pipeline step. The principles are not explained here; this page
says what to check, what proves a violation, and when to leave the code alone.

Two limits stand above the table. The change stays as small as the task: this says where **new** code goes, not that
old code is refactored. A variant that nobody asked for is no reason for an abstraction.

**A change the task itself announces is asked for.** "More channels will come", a follow-up in the ticket or the plan:

- the next variant would have to edit two or more places that must agree → give them one definition now, in the same
  task (one table or one function), and nothing more: no base class, registry or factory;
- your new code would put a mechanism (a network call, a query, a clock) inside a business rule → the mechanism gets a
  function of its own, so the rule runs without it.

Naming such a gap in the report instead of closing it is a violation left in place.

## The five questions

| | Question about each new or reshaped unit | Evidence that it is broken | Not a violation |
|---|---|---|---|
| S | Whose request would change it? | two unrelated requests, from the task or the history, edit the same unit | a long unit with one reason to change |
| O | What has to be edited to add the next variant? | one more variant edits two or more places that must agree | one switch in one place that fails when a case is missing |
| L | Does every implementation keep what callers rely on: empty, error, units, order, side effects? | a caller has to know which implementation it got | a difference that the contract states |
| I | Does the caller receive only what it uses? | a change of an unused field or option forces a change, or a leak, in the caller | a small shared record used whole |
| D | Can the business rule run without the network, the database, the clock? | the rule imports or builds the mechanism | a direct call in code that holds no rule; an interface with one implementation is itself the smell |

## Where each form of code hides it

| Form | Look at |
|---|---|
| Classes and types | subtypes that throw, ignore or return less; wide base types |
| Functions and modules | flag parameters; one list of variants kept in two files; a rule that opens its own connection |
| Data | one table or record edited for two purposes; a column whose meaning depends on another |
| Services | a consumer that needs the producer's internals; a deployment that must happen in two places at once |
| Pipelines and configuration | a step that does two teams' work; an environment name checked inside a rule |

A script, a query or a configuration file gets the same five questions. Code without callers needs no answer to L
and I.

## A violation is a change scenario

Name the change and the places it has to touch: a change from the task, the plan, the history or a ticket, not one
you can imagine. **No such change → nothing to report.** "Consider extracting" and a principle's name without a
scenario are not findings. When the code already does something wrong (a broken contract), report that, at the
severity of what it breaks.

## What each stage does

| Stage | Does | Writes |
|---|---|---|
| Plan | answers the five questions for each new or reshaped unit, before the steps | the plan's Design check, or "no unit changes shape" |
| Implementation | checks the diff before handing it over | each violation kept and why, or one line that none was found |
| Debugging | asks which question the cause broke, when the fix reshapes a unit | one line with the cause |
| Review | a pass of its own over the changed units | findings with their change scenario; nothing for a principle that holds |

A violation that was there before the change, and that the change does not make worse, is named once as a separate
task and not fixed. Names of option, layer and extraction questions: `wf-review` →
`references/reader-questions.md`.
