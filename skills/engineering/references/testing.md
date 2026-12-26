# Testing

A test fails when behaviour breaks and stays quiet when the implementation changes. A suite that fails on every
refactoring gets muted, and a muted suite protects nothing. The project's own setup and conventions come first.

## What to test where

- **Pure logic** (mapping, formatting, validation, state transitions): everything, the edges included. The cheapest
  and most valuable tests.
- **A unit with collaborators**: what a caller can observe: results, stored state, messages sent. Not internal calls.
- **The flow through several parts** with the outside world replaced: the most confidence per test.
- **End to end**: a few critical paths; they are slow and flaky in numbers.

Test the empty, failed and repeated cases, not only success: a failure that offers a retry really sends the request
again; an action repeated while the first is running does not happen twice.

## Replacing things

- Best is no replacement: give the logic its data directly.
- Otherwise replace at the outer boundary (network, clock, filesystem), not your own modules: a test that mocks your
  wiring passes while the wiring is broken.
- Control time, do not wait for it.
- Every replacement is restored after each test, in the framework's teardown, never at the end of a test body: a
  failing assertion skips it and the next tests inherit it.
- A long expected file that is updated without being read is a regression waved through. Keep snapshots and golden
  files small, and read their diff.

## Read the harness before you believe it

A result is evidence about the code **and** the environment.

- **Red for a reason outside the code**: generated files are often ignored by git, so they are whatever the last
  command left. Regenerate, then look. Never accept new expected output to make such a failure go away.
- **Green without running the code**: a setup file can replace the very mechanism under test (an effect, a timer, a
  hook, a request layer). Before testing one, search the setup files for it. When in doubt, prove the run: one log
  line inside the code under test.
- **A regression test that never failed proves nothing.** Run it against the code before the fix (undo your fix
  lines, or use a separate checkout; never stash, which hides the developer's work) and see it fail for the reason
  you claim.
- When the harness cannot exercise what the fix depends on, choose the right production signal first; then test the
  decision as a pure function, and say plainly what no test covers.

## Smells

- The name says "works correctly": it states no requirement.
- Each test needs its own setup, and they share one.
- Counting calls of internal functions.
- The test passes with the feature deleted.
- The expected value is computed by the code under test or copied from it: write it from the requirement.
- More replacement than test: the unit has too many dependencies.

When the project lets you add tests without asking, every fixed bug gets one; otherwise the report proposes it.
