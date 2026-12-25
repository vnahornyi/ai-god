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
  (cd "$ROOT" && git ls-files -z | tar --null -T - -cf -) | tar -xf - -C "$R"
  git init -q "$R"
}
run() { env -i HOME="$H" PATH="$PATH" PROJECTS_ROOT="$H/Developer" bash "$R/install.sh" "$@"; }
expect() { # expect <what> <command...>
  local what="$1"; shift
  if "$@" >/dev/null 2>&1; then echo "ok    $what"; else echo "FAIL  $what"; failures=$((failures + 1)); fi
}
holds() { grep -rq "$1" "$H"; }

fresh clean
expect "a clean install succeeds for every runtime" run --agent all
expect "its check finds no drift" run --agent all --check
expect "a second install succeeds" run --agent all
expect "they keep nothing aside" test ! -e "$H/.ai-god-backup"

fresh twice
echo "FIRST own rules" > "$H/.claude/CLAUDE.md"; run --agent claude >/dev/null
rm "$H/.claude/CLAUDE.md"; echo "SECOND own rules" > "$H/.claude/CLAUDE.md"; run --agent claude >/dev/null
expect "the first file survives a second install" holds "FIRST own rules"
expect "so does the second" holds "SECOND own rules"

fresh skill
mkdir -p "$H/.claude/skills/seo"; echo "own skill" > "$H/.claude/skills/seo/SKILL.md"; run --agent claude >/dev/null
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

fresh line-ends
git -C "$R" config core.autocrlf true; git -C "$R" add -- . 2>/dev/null
git -C "$R" checkout-index --all --prefix="$TMP/checkout/"
expect "a checkout has the scripts" test -f "$TMP/checkout/install.sh"
expect "and LF line ends, whatever core.autocrlf says" test -z "$(grep -rlI $'\r' "$TMP/checkout")"

echo "install: $failures failure(s)"
[ "$failures" -eq 0 ]
