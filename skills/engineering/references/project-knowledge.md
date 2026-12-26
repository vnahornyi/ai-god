# What one system needs you to know

General practice does not say how this project is built. **Read the repository first; write down only what no file
says.** A context file that repeats the code goes stale and costs attention on every task.

Before the first change in a project, answer the questions the task touches:

| Kind | Question before a change | Look first | Keep it in |
|---|---|---|---|
| Architecture | Which layer owns this, and what depends on it? | imports, entry points, two existing features | the project's rules, only what the code does not show |
| Coding conventions | What does the nearest code of this kind look like? | linter and formatter settings, two neighbours | a lint rule first, then the rules |
| Engineering decisions | Why is it so, and what was rejected? | decision records, the history of the line | project memory, decisions |
| Business rules | Which sentence requires this branch? | the ticket, the documents, the tests | the plan's rule table; lasting ones in project memory with the source |
| Testing patterns | Which existing test would fail if this broke? | tests beside the file, setup files | the rules: the seams, and what the harness switches off |
| Tooling and commands | Which command proves this change? | the manifest and the CI files | the rules: only a command that differs from the obvious one |
| CI/CD | What is checked before the merge, and what is not? | workflow files | the rules: what nothing checks |
| Known pitfalls | Who was hurt here before? | reverted commits, project memory | review lessons; seen twice, a check |
| Developer preferences | What does this developer want done differently? | the overlay's profile | the overlay's profile |

The rules and the memory of a project are in the local overlay (global instructions → Project layer and Project
memory). Something read there is checked against the code before you rely on it.

A repeated mistake becomes a check that fails, in this order of preference: a type or a lint rule, a test, a hook,
and a sentence in the rules only when nothing can run it.
