#!/usr/bin/env bash
# Install scenarios. Each one runs a copy of this checkout's tracked files in a temporary home, so
# neither the real config dirs nor local/ is touched. Exits 1 when any promise is broken.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
failures=0

fresh() { # sets R (a copy of the repo) and H (an empty home)
  R="$TMP/$1/repo"; H="$TMP/$1/home"; mkdir -p "$R" "$H/.claude"
  # Through a file: in a pipe the reading tar can leave first, and the writing one then fails the run.
  (cd "$ROOT" && git ls-files -z | tar --null -T - -cf "$TMP/$1/copy.tar")
  tar -xf "$TMP/$1/copy.tar" -C "$R"
  git init -q "$R"
}
run() { env -i HOME="$H" PATH="${TOOLS:-$PATH}" PROJECTS_ROOT="$H/Developer" bash "$R/install.sh" "$@"; }
expect() { # expect <what> <command...>
  local what="$1"; shift
  if "$@" >/dev/null 2>&1; then echo "ok    $what"; else echo "FAIL  $what"; failures=$((failures + 1)); fi
}
holds() { grep -rq "$1" "$H"; }
state() { find "$H" ! -path "$H/Library*"; git -C "$R" config --get core.hooksPath || true; }
refuses() { # refuses <text> <install arguments...>: exit 2 with that text, and nothing is changed but Library, a cache of macOS
  local text="$1" before out code=0; shift
  before="$(state)"; out="$(run "$@" 2>&1)" || code=$?
  [ "$code" -eq 2 ] && [[ "$out" == *"$text"* ]] && [ "$before" = "$(state)" ]
}

fresh clean
expect "a clean install succeeds for every runtime" run --agent all
expect "its check finds no drift" run --agent all --check
expect "and names no file set aside" test "$(run --agent all --check 2>&1 | grep -c NOTE || true)" -eq 0
expect "a second install succeeds" run --agent all
expect "they keep nothing aside" test ! -e "$H/.ai-god-backup"

fresh twice
echo "FIRST own rules" > "$H/.claude/CLAUDE.md"; run --agent claude >/dev/null
rm "$H/.claude/CLAUDE.md"; echo "SECOND own rules" > "$H/.claude/CLAUDE.md"; run --agent claude >/dev/null
expect "the first file survives a second install" holds "FIRST own rules"
expect "so does the second" holds "SECOND own rules"

fresh skill
mkdir -p "$H/.claude/skills/worktree"; echo "own skill" > "$H/.claude/skills/worktree/SKILL.md"; run --agent claude >/dev/null
expect "a replaced skill is kept" holds "own skill"
expect "and not where the runtime scans for skills" test -z "$(find "$H/.claude/skills" -maxdepth 1 ! -type l ! -path "$H/.claude/skills")"

fresh links
mkdir -p "$H/dotfiles/skills/mine"; echo mine > "$H/dotfiles/CLAUDE.md"
ln -s "$H/dotfiles/CLAUDE.md" "$H/.claude/CLAUDE.md"; ln -s "$H/dotfiles/skills" "$H/.claude/skills"
run --agent claude --dry-run > "$TMP/preview"
expect "the preview names where a symlinked skills directory leads" grep -q "^relink .*/.claude/skills -> .*(now: $H/dotfiles/skills)" "$TMP/preview"
run --agent claude >/dev/null
expect "the target of a replaced symlink is recorded" grep -rq "dotfiles/CLAUDE.md" "$H/.ai-god-backup"
expect "also for a symlinked skills directory" grep -rq "dotfiles/skills" "$H/.ai-god-backup"

fresh codex-rule
RULE="$H/.codex/rules/ai-god-push.rules"; mkdir -p "$H/.codex/rules" "$H/dotfiles"; echo "own rule" > "$RULE"
run --agent codex --dry-run > "$TMP/preview"
expect "the preview says that an own Codex rule file is moved" grep -q "^move .*$RULE" "$TMP/preview"
run --agent codex >/dev/null
expect "a replaced Codex rule file is kept" holds "own rule"
echo "rule in dotfiles" > "$H/dotfiles/own.rules"; ln -sf "$H/dotfiles/own.rules" "$RULE"
run --agent codex --dry-run > "$TMP/preview"
expect "the preview names where a linked one leads" grep -q "^relink .*$RULE .*(now: $H/dotfiles/own.rules)" "$TMP/preview"
run --agent codex >/dev/null
expect "the file behind the link is left alone" grep -qx "rule in dotfiles" "$H/dotfiles/own.rules"
expect "and the link is recorded" grep -rq "dotfiles/own.rules" "$H/.ai-god-backup"

fresh hooks
git -C "$R" config core.hooksPath /own/hooks
run --agent claude --dry-run > "$TMP/preview"
expect "the preview names the core.hooksPath that will be replaced" grep -q "^config .*(was: /own/hooks)" "$TMP/preview"
run --agent claude > "$TMP/preview"
expect "and so does the install" grep -q "^config .*(was: /own/hooks)" "$TMP/preview"

fresh "with spaces"
expect "a path with spaces is fine" run --agent all
expect "for the check too" run --agent all --check

fresh update
run --agent claude >/dev/null
mkdir "$R/skills/added"; echo new > "$R/skills/added/SKILL.md"; rm -r "$R/skills/worktree"; run --agent claude >/dev/null
expect "an update links a new skill" test -f "$H/.claude/skills/added/SKILL.md"
expect "and drops a removed one" test ! -L "$H/.claude/skills/worktree"

fresh overlaid
run --agent claude >/dev/null
mkdir -p "$R/local/skills"; mv "$R/skills/worktree" "$R/local/skills/worktree"; run --agent claude >/dev/null
expect "a skill that moved to the overlay is linked from there" test "$(readlink "$H/.claude/skills/worktree")" = "$R/local/skills/worktree"
expect "and the check finds no drift" run --agent claude --check

fresh moved
run --agent all >/dev/null
mv "$R" "$R-new"; R="$R-new"; rm -r "$R/skills/worktree"; run --agent all > "$TMP/output"
expect "after a move every link leads to the new place" test -z "$(find "$H" -type l -exec readlink {} + | grep -v -e "^$R/" -e "^$R\$")"
expect "the settings need no hand edit: the hooks name the one address" test "$(grep -c "^DRIFT .*lacks" "$TMP/output")" -eq 0
expect "and their guard is found at the new place" test -f "$H/.ai-god/repo/bin/guard"
expect "no written file names the place of a checkout" test -z "$(grep -l -e "$R/" -e "${R%-new}/" "$R/local/claude/settings.json" "$H/.codex/rules/ai-god-push.rules")"

fresh address
ADDRESS="$H/.ai-god/repo"
run --agent claude >/dev/null
expect "the one address leads to the checkout" test "$ADDRESS" -ef "$R"
expect "and the instructions are read through it" test -f "$ADDRESS/global/AGENTS.md"
env -i HOME="$H" PATH="${TOOLS:-$PATH}" PROJECTS_ROOT="$H/Developer" bash "$ADDRESS/install.sh" --agent claude >/dev/null
expect "an install started through it does not point it at itself" test -f "$ADDRESS/install.sh"
expect "and finds no drift" run --agent claude --check
rm "$ADDRESS"
expect "a missing address is drift" test "$(run --agent claude --check 2>&1 | grep -c "^DRIFT .*\.ai-god/repo")" -eq 1
WT_REPO="$H/Developer/app"; git init -q "$WT_REPO"; git -C "$WT_REPO" -c user.name=t -c user.email=t@e commit -q --allow-empty -m a
git -C "$WT_REPO" worktree add -q "$H/Developer/app-w" -b w
run --agent claude >/dev/null
expect "wt finds this ai-god through a linked skill" test -n "$(cd "$H/Developer/app-w" && env -i HOME="$H" PATH="$PATH" bash "$H/.claude/skills/worktree/scripts/wt" setup . 2>&1 | grep "$(cd "$R" && pwd -P)/local/projects/app/worktree-include")"

# A clone made at the address itself.
H="$TMP/at-address/home"; R="$H/.ai-god/repo"; mkdir -p "$R" "$H/.claude"
(cd "$ROOT" && git ls-files -z | tar --null -T - -cf "$TMP/at-address/copy.tar"); tar -xf "$TMP/at-address/copy.tar" -C "$R"; git init -q "$R"
expect "a clone at the address installs" run --agent claude
expect "and again" run --agent claude
expect "and checks clean" run --agent claude --check
expect "it stays a directory, and nothing is set aside" test -d "$R/.git" -a ! -L "$R" -a ! -e "$H/.ai-god-backup"

H="$TMP/at-state/home"; R="$H/.ai-god"; mkdir -p "$R" "$H/.claude"
tar -xf "$TMP/at-address/copy.tar" -C "$R"; git init -q "$R"
expect "a clone over the state directory is refused" refuses "Clone to another directory" --agent claude

fresh own-links
mkdir -p "$H/a" "$H/b"; ln -s "../../repo" "$H/a/relative"; ln -s "$H/a/relative" "$H/b/twice"
env -i HOME="$H" PATH="${TOOLS:-$PATH}" PROJECTS_ROOT="$H/Developer" bash "$H/b/twice/install.sh" --agent claude >/dev/null
expect "a relative link and a link to a link lead to the checkout" test "$(readlink "$H/.ai-god/repo")" -ef "$R" -a ! -L "$(readlink "$H/.ai-god/repo")"
WT_REPO="$H/Developer/app"; git init -q "$WT_REPO"; git -C "$WT_REPO" -c user.name=t -c user.email=t@e commit -q --allow-empty -m a
git -C "$WT_REPO" worktree add -q "$H/Developer/app-w" -b w
mkdir -p "$H/bin"; ln -s "$R/skills/worktree/scripts/wt" "$H/bin/wt-target"; ln -s "wt-target" "$H/bin/wt"
expect "wt linked into a bin directory finds this ai-god" test -n "$(cd "$H/Developer/app-w" && env -i HOME="$H" PATH="$PATH" bash "$H/bin/wt" setup . 2>&1 | grep "$(cd "$R" && pwd -P)/local/projects/app/worktree-include")"

fresh slash
ln -s "$R/" "$H/mine"
env -i HOME="$H" PATH="${TOOLS:-$PATH}" PROJECTS_ROOT="$H/Developer" bash "$H/mine/install.sh" --agent claude >/dev/null
expect "a link that ends in a slash gives no second spelling" run --agent claude --check

fresh settings
run --agent claude >/dev/null
python3 -I - "$R/local/claude/settings.json" <<'PY'
import json, sys
with open(sys.argv[1]) as f:
    own = json.load(f)
own["permissions"]["deny"].remove("Bash(git clean*)")
del own["hooks"]["ConfigChange"]
with open(sys.argv[1], "w") as f:
    json.dump(own, f)
PY
run --agent claude --check > "$TMP/check" 2>&1 || true
expect "a lost base rule is drift" grep -qF "settings.json lacks permissions.deny: Bash(git clean*)" "$TMP/check"
expect "so is a lost hook" grep -q "^DRIFT .*settings.json lacks hooks.ConfigChange" "$TMP/check"
expect "with the way to repair it" grep -q "by hand: install.sh never edits that file" "$TMP/check"

fresh own-settings
echo '{"model": "own", "hooks": {"Mine": []}}' > "$H/.claude/settings.json"
run --agent claude --dry-run > "$TMP/preview"
expect "the preview shows the own settings.json that would be set aside" grep -q '^-{"model": "own"' "$TMP/preview"
run --agent claude > "$TMP/output"
expect "the install shows the difference before the file is moved" test "$(grep -n '^-{"model": "own"' "$TMP/output" | cut -d: -f1)" -lt "$(grep -n '^moved ' "$TMP/output" | cut -d: -f1)"
expect "the own file is kept in the backup" grep -rq '"model": "own"' "$H/.ai-god-backup"
run --agent claude --check > "$TMP/check" 2>&1 || true
expect "a check names the set-aside file, with its place in the backup" grep -qF "NOTE    $H/.claude/settings.json was set aside in $H/.ai-god-backup/" "$TMP/check"
expect "and a set-aside file is no drift" run --agent claude --check

fresh refusals
mkdir "$TMP/few"; for tool in bash dirname git python3; do ln -s "$(command -v "$tool")" "$TMP/few/$tool"; done
rmdir "$H/.claude"
TOOLS="$TMP/few" expect "a machine without a runtime is told so" refuses "no runtime detected"
rm "$TMP/few/python3"
TOOLS="$TMP/few" expect "a missing python3 is named" refuses "needs Python 3.9" --agent claude
printf '#!/bin/sh\nexec "%s" -c "import sys; sys.version_info = (3, 8, 18); exec(sys.argv[1])" "$2"\n' "$(command -v python3)" > "$TMP/few/python3"
chmod +x "$TMP/few/python3"
TOOLS="$TMP/few" expect "so is one that is too old" refuses "needs Python 3.9" --agent claude
rm "$TMP/few/python3" "$TMP/few/git"; ln -s "$(command -v python3)" "$TMP/few/python3"
printf '#!/bin/sh\nexit 1\n' > "$TMP/few/git"; chmod +x "$TMP/few/git"
TOOLS="$TMP/few" expect "and a git that does not run, as on a Mac without developer tools" refuses "needs git" --agent claude
git -C "$R" add -- install.sh
git -C "$R" -c user.name=t -c user.email=t@example.com -c commit.gpgsign=false commit -q -m one
git -C "$R" worktree add -q --detach "$TMP/linked"
R="$TMP/linked" expect "a linked worktree is refused, with the way out" refuses "Run $(cd "$R" && pwd -P)/install.sh" --agent claude
rm -rf "$R/.git"
expect "so is an archive" refuses "not a git clone" --agent claude
git init -q "$(dirname "$R")"
expect "also inside another repository, whose hooks stay" refuses "not a git clone" --agent claude

fresh line-ends
git -C "$R" config core.autocrlf true; git -C "$R" add -- . 2>/dev/null
git -C "$R" checkout-index --all --prefix="$TMP/checkout/"
expect "a checkout has the scripts" test -f "$TMP/checkout/install.sh"
expect "and LF line ends, whatever core.autocrlf says" test -z "$(grep -rlI $'\r' "$TMP/checkout")"

echo "install: $failures failure(s)"
[ "$failures" -eq 0 ]
