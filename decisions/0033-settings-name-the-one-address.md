# 0033 — Settings and rules name the one address too

**Context.** Decision 0030 let files written for one machine keep the real path of the clone: the hooks, a second
push allow rule and the Codex push rule. The live settings ended up with three spellings of one script, and a moved
clone left hooks that pointed nowhere until they were changed by hand.

**Decision.** Settings, hooks and rules name `~/.ai-god/repo` (`$HOME/.ai-god/repo` where a shell runs them). The base
holds no placeholder and a first install copies it as it is. The Codex push rule is still written, because it needs an
absolute path, but it names the address. Links in the runtime directories still point at the checkout.

**Consequences.** One spelling per script. After a move `install.sh` is run again and no settings are edited. A link
at `~/.ai-god/repo` that is pointed elsewhere moves the guard with it.

**Source.** The developer, 2026-12-29. Supersedes the exception in 0030.
