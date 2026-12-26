# Changing what others use, and saying what was verified

The usual escape: a change that is correct where you looked and wrong in two places you did not open.

## Consumers, before the edit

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

## What a search for the name does not find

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

## Before it is handed over

Read the whole diff, from the base of the branch, as someone else's work you will answer for:

- Which sentence of the request can you not point to in the diff? Which part of the diff did no sentence ask for?
- What would a picky reviewer raise first?
- Leftovers: debug output, commented code, a temporary flag, a value made up to get past an error.

## What to check by hand

Derived from this change, never a template: the change itself; **one case per consumer** from the list above; the
empty, failed and slow states of what was touched; the round trip of a value you added to a record or a payload,
read at its end; the surfaces of the table that apply; and what no test covers. One case is one line: preconditions,
action, expected result. Cut "test the main flows".

## Reporting

- What could not be verified is said: an environment you cannot run, a flow that needs state you do not have. An
  unverified item inside "done" is worse than a gap that is named, because nobody checks it again.
- A skipped test or check is named with its reason.
- A guess is marked as a guess.
