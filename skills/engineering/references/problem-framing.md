# Framing the problem before choosing a solution

The failure this page prevents: a change that is clean, tested and well described, and that solves a **different
problem** than the one reported, or solves it for a **smaller population** than the one that has it. No compiler,
test or review of the diff catches it: the diff agrees with what its author meant to do. Only asking what "solved"
means **before** choosing where to put the code catches it.

The usual instincts point the wrong way together: fix where the symptom showed, add a guard, keep the diff narrow.
Each is good, and none establishes what has to become true. "Smallest change that solves it" chooses among
solutions that do solve it.

## Contents
- [The three answers](#the-three-answers)
- [Lenses](#lenses)
- [Choosing between the paths](#choosing-between-the-paths)
- [Reporting the trade-off](#reporting-the-trade-off)

## The three answers

Write them before the code, and in a plan before the steps. Five lines each is enough. They go to the developer and
later into the PR description. Write all three when the answer is obvious too: a change shown with only its chosen
path reads as a recommendation nobody can check.

### 1. What does "solved" mean?

- **Whose problem**: the end user, the developer, the on-call, the reader of a dashboard, the next maintainer. The
  requester is often not the owner.
- **Which cases**: all of them, those on the current release, one caller, one entry point. Count them when you can.
- **Over what window**: from the merge, from the day the last copy is updated, or never for data already written.
- **What observation proves it**: an error that stops, a number that appears, a query that returns rows, a test that
  fails on the old code and passes on the new. No observation means you do not yet know what you are fixing.
- **What it costs while it lasts**: lost data and a wrong chart are not the same, and the cost decides whether a
  blunt instrument (a forced update, a backfill, a rollback) is in proportion.

The test that catches most: someone who knows only the symptom asks **"after this ships, who still has the
problem?"** "Some, for a while" is not a footnote: it shapes the task.

### 2. The path of least resistance

Name it even when you will not take it: usually the change nearest to where the symptom showed. Then name **the
limit that makes it partial**: callers added later, copies that never update, the entry point you did not test, the
data already stored. Every such path has one; finding none means you have not looked.

### 3. The durable path

Name it and its cost: files, contracts, platforms to check again, another team, a release, a migration. **The cost
is a fact to check, not a feeling.** Before writing "needs another team", open what you can open: the service, the
schema, the handler. What looks expensive from one side is often ten lines on the other, and the reverse: one new
column on a very large table is not cheap. Cite what you found. "The local fix is the right one" is a common and
good answer; write it.

## Lenses

Diagnostic questions, not a checklist: most will not apply to one task.

### Who still has this after we ship?

A fix reaches only the code that runs it. **The tell:** the change lives in something you cannot replace at once (an
installed application, a library others pin, firmware, a cached bundle, a copied script), or in code that reads
data written by something else. Then old behaviour stays in production for as long as those copies live.

- The durable fix goes on the side you can deploy. Fix the other side too, and do not call that closing the problem.
- Find the bound of the tail: a minimum-supported-version gate, a remote flag, a configuration the old copy still
  reads. Say which lever exists and what using it costs, or that there is none. "Some old versions, for a while" is
  the one wrong answer.
- A validation fix repairs no row already written. That is the second half of the fix.

### Whose rule is this?

**The tell:** you are about to check in one system a rule that another owns: a format copied from a server's schema,
a length copied from a column, a permission checked by the caller. The rule is enforced by its owner, where it
cannot be bypassed. A copy elsewhere is a convenience: name its source, prefer a shared or generated definition,
and never let it drop data silently, which turns a loud failure into missing data.

### Symptom, cause, or what let the cause exist?

Walk back until you reach something whose change prevents the class. **The tell that you stopped early:** the fix
names one value, endpoint, field or caller. Real failures can have several causes, and "the root is upstream" is no
reason to ship nothing: often the answer is the instance now and the class as a named follow-up.

### Can the shape make this impossible?

**The tell:** you are adding a runtime check for a mistake that a type, a schema, a constraint or an enum would have
prevented. Parse the untrusted input once, where it arrives, into something that cannot hold a bad value. A check
protects the callers that run it; a shape protects the callers that do not exist yet.

### What does the containing system do with one bad item?

**The tell:** a batch, a queue, a bulk call, a stream. Find out whether one bad item fails itself or the whole
batch. All-or-nothing plus retry is a total outage from one record. Then the durable fix is per item at the
consumer. Telemetry and logging degrade, never fail closed.

### Does this grow without bound?

**The tell:** something keyed by user, request or entity: a cache, a map on a long-lived object, a metric label, a
log line on a hot path. Name the bound. An identifier or a concrete address is never a metric label: each value is a
new series.

### Why does the current thing exist?

**The tell:** you are about to remove or simplify what has no obvious purpose. Search the history for the exact
string and read the change that added it. Odd code in a shipped product is often a fix whose reason is invisible.
No reason found → say so, and keep the behaviour.

### How reversible is this?

Most decisions are two-way: an internal shape, a choice behind one call site. Decide and note the assumption. **Ask
before** the ones that are hard to take back: a stored format or key, a contract others depend on, what ships in a
copy you cannot update, a public address, a metric name, a new dependency, an abstraction other teams will build on.

## Choosing between the paths

1. The short path does not cover the population of answer 1 → it is not a candidate on its own. It is often the
   right thing to ship first, with the rest named.
2. Both cover it → the narrower one.
3. The durable path is out of scope → ship the covered part, describe the follow-up concretely, name both. Never do
   half and describe it as whole.
4. The paths disagree about **where** the fix goes (which side, check or shape, instance or class) → that is the
   substance of the task and goes to the developer before the code.

## Reporting the trade-off

State what "solved" means here, **who still has the problem after the merge**, the path not taken with its one
reason, and what this does not cover and where that lives. A description that only argues for the change is not an
assessment. In a review, ask the same of the author's change before reading its lines.
