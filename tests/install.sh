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
expect "it keeps nothing aside" test ! -e "$H/.ai-god-backup"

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
ln -s "$H/dotfiles/CLAUDE.md" "$H/.claude/CLAUDE.md"; ln -s "$H/dotfiles/skills" "$H/.claude/skills"; run --agent claude >/dev/null
expect "the target of a replaced symlink is recorded" grep -rq "dotfiles/CLAUDE.md" "$H/.ai-god-backup"
expect "also for a symlinked skills directory" grep -rq "dotfiles/skills" "$H/.ai-god-backup"

echo "install: $failures failure(s)"
[ "$failures" -eq 0 ]
