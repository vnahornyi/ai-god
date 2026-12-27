#!/usr/bin/env bash
# Links this repo into the config dirs of the coding agents that read it.
#
#   install.sh                       # every runtime found on this machine
#   install.sh --agent copilot       # both GitHub Copilot CLI and VS Code
#   install.sh --agent claude,codex  # any comma-separated combination
#   install.sh --dry-run             # print what would change, change nothing
#   install.sh --check               # verify the links, exit 1 on any drift
#
# Idempotent. An existing real file/dir is moved to a new directory under ~/.ai-god-backup, never
# deleted; its manifest.tsv also records where a replaced symlink pointed.
# Env: CLAUDE_CONFIG_DIR (default ~/.claude), CODEX_HOME (default ~/.codex),
#      COPILOT_HOME (default ~/.copilot; CLI only), AI_GOD_BACKUP_DIR (default ~/.ai-god-backup),
#      PROJECTS_ROOT (default ~/Developer) — where the projects named by local/memory/<project>
#      and local/projects/<project> are checked out.
#
# Private material (memory, project layer, company standards, the full Claude settings) lives in the
# git-ignored overlay local/, its own private repo. Without it only the public core is linked.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Started through a link to the checkout (the one below, or an own one), the checkout is where the link leads.
while [ -L "$REPO" ]; do
  target="$(readlink "$REPO")"
  target="${target%/}" # a slash at the end, as tab completion adds it, would be a second spelling of the checkout
  case "$target" in /*) REPO="$target" ;; *) REPO="$(cd "$(dirname "$REPO")" && cd "$(dirname "$target")" && pwd)/$(basename "$target")" ;; esac
done
OVERLAY="$REPO/local"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
CODEX_DIR="${CODEX_HOME:-$HOME/.codex}"
COPILOT_CLI_DIR="${COPILOT_HOME:-$HOME/.copilot}"
COPILOT_VSCODE_DIR="$HOME/.copilot"
PROJECTS_ROOT="${PROJECTS_ROOT:-$HOME/Developer}"
BACKUP_ROOT="${AI_GOD_BACKUP_DIR:-$HOME/.ai-god-backup}"

AGENT=""
MODE="install"
while [ $# -gt 0 ]; do
  case "$1" in
    --agent) AGENT="${2:?--agent needs claude|codex|copilot-cli|copilot-vscode|copilot|all}"; shift 2 ;;
    --agent=*) AGENT="${1#*=}"; shift ;;
    --dry-run) MODE="dry-run"; shift ;;
    --check) MODE="check"; shift ;;
    -h|--help) sed -n '2,15p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

die() { echo "$1" >&2; exit 2; }
python3 -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>/dev/null || die "install.sh needs Python 3.9 or later as python3"
git --version >/dev/null 2>&1 || die "install.sh needs git"
[ "$(git -C "$REPO" rev-parse --show-toplevel 2>/dev/null)" -ef "$REPO" ] ||
  die "$REPO is not a git clone: an archive gets no updates and has no leak gate. Clone the repository instead"
common="$(git -C "$REPO" rev-parse --git-common-dir)"
[ "$(git -C "$REPO" rev-parse --git-dir)" = "$common" ] ||
  die "$REPO is a linked worktree, and the links would break when it is removed. Run $(dirname "$common")/install.sh"
ADDRESS="$HOME/.ai-god/repo"
! [ "$REPO" -ef "$HOME/.ai-god" ] ||
  die "$HOME/.ai-god holds what ai-god keeps about this machine. Clone to another directory, $ADDRESS for one"

if [ -z "$AGENT" ]; then
  found=()
  { [ -d "$CLAUDE_DIR" ] || command -v claude >/dev/null 2>&1; } && found+=(claude)
  { [ -d "$CODEX_DIR" ] || command -v codex >/dev/null 2>&1; } && found+=(codex)
  command -v copilot >/dev/null 2>&1 && found+=(copilot-cli)
  { command -v code >/dev/null 2>&1 || command -v code-insiders >/dev/null 2>&1; } && found+=(copilot-vscode)
  if [ ${#found[@]} -eq 0 ]; then
    echo "no runtime detected; pass --agent claude|codex|copilot-cli|copilot-vscode|copilot|all" >&2
    exit 2
  fi
  AGENT="$(IFS=,; echo "${found[*]}")"
fi
case "$AGENT" in
  all) AGENT="claude,codex,copilot-cli,copilot-vscode" ;;
  copilot) AGENT="copilot-cli,copilot-vscode" ;;
esac

SELECT_CLAUDE=0
SELECT_CODEX=0
SELECT_COPILOT_CLI=0
SELECT_COPILOT_VSCODE=0
IFS=',' read -r -a requested_agents <<< "$AGENT"
for agent in "${requested_agents[@]}"; do
  case "$agent" in
    claude) SELECT_CLAUDE=1 ;;
    codex) SELECT_CODEX=1 ;;
    copilot-cli) SELECT_COPILOT_CLI=1 ;;
    copilot-vscode) SELECT_COPILOT_VSCODE=1 ;;
    *) echo "unknown runtime: $agent (claude|codex|copilot-cli|copilot-vscode|copilot|all)" >&2; exit 2 ;;
  esac
done

drift=0
backup=""   # this run's directory under BACKUP_ROOT, created by the first thing it keeps

# Moves $1 out of the way. manifest.tsv gets one line per path: kind, original path, copy or target.
set_aside() {
  local dst="$1" target copy
  if [ -L "$dst" ]; then
    target="$(readlink "$dst")"
    case "$target" in "$REPO"/*) rm "$dst"; return 0 ;; esac
  fi
  if [ -z "$backup" ]; then
    mkdir -p "$BACKUP_ROOT"
    backup="$(mktemp -d "$BACKUP_ROOT/$(date +%Y%m%d-%H%M%S)-XXXXXX")"
  fi
  if [ -L "$dst" ]; then
    printf 'link\t%s\t%s\n' "$dst" "$target" >> "$backup/manifest.tsv"
    rm "$dst"
    echo "unlink  $dst (was -> $target; recorded in $backup/manifest.tsv)"
  else
    copy="$backup/files/${dst#/}"
    mkdir -p "$(dirname "$copy")"
    mv "$dst" "$copy"
    printf 'file\t%s\t%s\n' "$dst" "$copy" >> "$backup/manifest.tsv"
    echo "moved   $dst -> $copy"
  fi
}

link() {
  local src="$1" dst="$2"
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then
    [ "$MODE" = "check" ] && echo "ok      $dst"
    return 0
  fi
  case "$MODE" in
    check)
      echo "DRIFT   $dst -> ${src}  (now: $(readlink "$dst" 2>/dev/null || { [ -e "$dst" ] && echo 'real file' || echo missing; }))"
      drift=1
      return 0 ;;
    dry-run)
      if [ -L "$dst" ]; then echo "relink  $dst -> $src  (now: $(readlink "$dst"))"
      elif [ -e "$dst" ]; then echo "move    $dst -> $BACKUP_ROOT/, then link -> $src"
      else echo "link    $dst -> $src"; fi
      return 0 ;;
  esac
  mkdir -p "$(dirname "$dst")"
  if [ -L "$dst" ] || [ -e "$dst" ]; then set_aside "$dst"; fi
  ln -s "$src" "$dst"
  echo "linked  $dst -> $src"
}

# Sets FORMER, the checkout that the last install linked: another path than REPO when this one was moved.
# prune_stale reads it, so every install_<runtime> calls this first.
link_instructions() {
  FORMER="$(readlink "$1" 2>/dev/null || true)"
  FORMER="${FORMER%/global/AGENTS.md}"
  link "$REPO/global/AGENTS.md" "$1"
}

# Removes links in $1 that point into this repo, or where it was before, at something that no longer exists.
prune_stale() {
  local dir="$1" entry target
  [ -d "$dir" ] || return 0
  for entry in "$dir"/* "$dir"/.[!.]*; do
    [ -L "$entry" ] || continue
    target="$(readlink "$entry")"
    case "$target" in "$REPO"/* | "${FORMER:-$REPO}"/*) ;; *) continue ;; esac
    [ -e "$target" ] && continue
    case "$MODE" in
      check) echo "STALE   $entry -> $target"; drift=1 ;;
      dry-run) echo "unlink  $entry (stale -> $target)" ;;
      *) rm "$entry"; echo "unlink  $entry (stale -> $target)" ;;
    esac
  done
}

# Project skills (projects/<p>/skills/<name>) for Claude go into the project's own .claude/skills,
# so they load only in that project — and only when that path is git-ignored there.
install_project_skills_claude() {
  local pdir p proj skill name
  for pdir in "$OVERLAY"/projects/*/; do
    [ -d "${pdir}skills" ] || continue
    p="$(basename "$pdir")"
    proj="$PROJECTS_ROOT/$p"
    if [ ! -d "$proj" ]; then
      echo "skip    $p: $proj not found"
      continue
    fi
    for skill in "${pdir}"skills/*/; do
      name="$(basename "$skill")"
      if ! git -C "$proj" check-ignore -q ".claude/skills/$name" 2>/dev/null; then
        echo "skip    $proj/.claude/skills/$name: not git-ignored in $p"
        continue
      fi
      link "${skill%/}" "$proj/.claude/skills/$name"
    done
    prune_stale "$proj/.claude/skills"
  done
}

# Personal skills (local/skills/<name>) are private and global: linked next to the public skills in
# every runtime.
link_personal_skills() {
  local dir="$1" skill
  for skill in "$OVERLAY"/skills/*/; do
    [ -f "${skill}SKILL.md" ] || continue
    link "${skill%/}" "$dir/$(basename "$skill")"
  done
}

# Runtimes without a git-ignored project skills dir get project skills next to the global ones;
# each project skill's description limits it to its project.
link_project_skills_flat() {
  local dir="$1" skill
  for skill in "$OVERLAY"/projects/*/skills/*/; do
    [ -f "${skill}SKILL.md" ] || continue
    link "${skill%/}" "$dir/$(basename "$skill")"
  done
}

# A real settings.json is set aside by the link below, and then its rules stop working. Its difference from the file
# that replaces it is printed first, in the preview and in the install, so the developer sees what is moved.
settings_diff() {
  local dst="$1" own="$2" base="$3" out
  [ "$MODE" = check ] && return 0
  [ -f "$dst" ] && [ ! -L "$dst" ] || return 0
  if [ -f "$own" ]; then out="$(diff -u "$dst" "$own" || true)"
  else out="$(diff -u "$dst" <(sed "s#@AI_GOD_REPO@#$REPO#g" "$base") || true)"; fi
  [ -n "$out" ] || return 0
  echo "diff    $dst -> $own (the first is set aside):"
  printf '%s\n' "$out"
}

# An earlier install set a settings.json aside, and its rules are not in effect. Nothing else says so, so --check names it.
settings_set_aside() {
  local dst="$1" manifest kind path copy
  for manifest in "$BACKUP_ROOT"/*/manifest.tsv; do
    [ -f "$manifest" ] || continue
    while IFS=$'\t' read -r kind path copy; do
      if [ "$kind" = file ] && [ "$path" = "$dst" ]; then
        echo "NOTE    $dst was set aside in ${manifest%/manifest.tsv}; its rules are not in effect (the copy: $copy)"
      fi
    done < "$manifest"
  done
}

# ~/.claude/settings.json is the overlay's full file (base policy + personal keys such as autoMode,
# which Claude Code reads only from user settings). First install copies the public base, with
# @AI_GOD_REPO@ replaced by this checkout's absolute path.
install_claude_settings() {
  local base="$REPO/adapters/claude/settings.base.json" own="$OVERLAY/claude/settings.json"
  if [ ! -f "$own" ]; then
    case "$MODE" in
      check) echo "DRIFT   $own missing (install copies $base)"; drift=1; return 0 ;;
      dry-run) echo "create  $own from $base" ;;
      *) mkdir -p "$(dirname "$own")"; sed "s#@AI_GOD_REPO@#$REPO#g" "$base" > "$own"; echo "created $own from $base" ;;
    esac
  fi
  settings_diff "$CLAUDE_DIR/settings.json" "$own" "$base"
  link "$own" "$CLAUDE_DIR/settings.json"
  if [ "$MODE" = check ]; then settings_set_aside "$CLAUDE_DIR/settings.json"; fi
  [ -f "$own" ] || return 0
  # Every rule and hook of the base must survive in the personal file.
  local lost line
  if ! lost="$(python3 -I "$REPO/bin/guard" --missing "$own")"; then
    while IFS= read -r line; do echo "DRIFT   $own lacks $line"; done <<< "$lost"
    echo "        add these by hand: install.sh never edits that file"
    drift=1
  fi
}

# ~/.claude/skills is a real directory of per-skill links, so what Claude Code writes there itself
# (claude.ai skill sync into synced/, its .trash) stays out of this repo.
install_claude_skills() {
  local dir="$CLAUDE_DIR/skills" skill
  if [ -L "$dir" ]; then
    case "$MODE" in
      check) echo "DRIFT   $dir is a symlink (now: $(readlink "$dir")), expected a directory of per-skill links"; drift=1; return 0 ;;
      dry-run) echo "relink  $dir -> a directory of per-skill links  (now: $(readlink "$dir"))" ;;
      *) set_aside "$dir"; mkdir -p "$dir"; echo "replaced $dir symlink with a directory" ;;
    esac
  fi
  for skill in "$REPO"/skills/*/; do
    [ -f "${skill}SKILL.md" ] || continue
    link "${skill%/}" "$dir/$(basename "$skill")"
  done
  link_personal_skills "$dir"
  prune_stale "$dir"
}

install_claude() {
  echo "== Claude Code ($CLAUDE_DIR)"
  link_instructions "$CLAUDE_DIR/CLAUDE.md"
  install_claude_settings
  install_claude_skills
  link "$REPO/adapters/claude/runtime.md" "$CLAUDE_DIR/ai-god-runtime.md"
  local dir name slug
  [ -d "$OVERLAY/memory" ] || echo "skip    memory: no $OVERLAY/memory"
  for dir in "$OVERLAY"/memory/*/; do
    [ -d "$dir" ] || continue
    name="$(basename "$dir")"
    slug="$(printf '%s' "$PROJECTS_ROOT/$name" | tr '/.' '--')"
    link "${dir%/}" "$CLAUDE_DIR/projects/$slug/memory"
  done
  install_project_skills_claude
}

install_codex() {
  echo "== Codex ($CODEX_DIR)"
  link_instructions "$CODEX_DIR/AGENTS.md"
  link "$REPO/adapters/codex/runtime.md" "$CODEX_DIR/ai-god-runtime.md"
  # Per-skill links: ~/.codex/skills also holds Codex's own .system skills.
  local skill rules
  for skill in "$REPO"/skills/*/; do
    [ -f "${skill}SKILL.md" ] || continue
    link "${skill%/}" "$CODEX_DIR/skills/$(basename "$skill")"
  done
  link_personal_skills "$CODEX_DIR/skills"
  link_project_skills_flat "$CODEX_DIR/skills"
  prune_stale "$CODEX_DIR/skills"
  for rules in "$REPO"/adapters/codex/rules/*.rules; do
    link "$rules" "$CODEX_DIR/rules/$(basename "$rules")"
  done
  prune_stale "$CODEX_DIR/rules"
  install_codex_push_rule
}

# The push allow rule needs this checkout's absolute path, so it is written, not linked.
install_codex_push_rule() {
  local file="$CODEX_DIR/rules/ai-god-push.rules" want
  want="$(cat <<EOF
# Written by $REPO/install.sh — the absolute-path form of the push-ai-god allow rule in ai-god.rules.
prefix_rule(
    pattern = ["$REPO/bin/push-ai-god"],
    decision = "allow",
    justification = "AGENTS.md Git rule 7: ai-god commits approved in chat are pushed by the agent.",
)
EOF
)"
  if [ -f "$file" ] && [ "$(cat "$file")" = "$want" ]; then
    [ "$MODE" = check ] && echo "ok      $file"
    return 0
  fi
  case "$MODE" in
    check) echo "DRIFT   $file missing or stale"; drift=1 ;;
    dry-run)
      if [ -L "$file" ]; then echo "relink  $file -> a file written here  (now: $(readlink "$file"))"
      elif [ -e "$file" ]; then echo "move    $file -> $BACKUP_ROOT/, then write it"
      else echo "write   $file"; fi ;;
    *)
      mkdir -p "$(dirname "$file")"
      if [ -L "$file" ] || [ -e "$file" ]; then set_aside "$file"; fi
      printf '%s\n' "$want" > "$file"; echo "wrote   $file" ;;
  esac
}

install_copilot() {
  local name="$1" dir="$2" skill
  echo "== $name ($dir)"
  link_instructions "$dir/copilot-instructions.md"
  link "$REPO/adapters/copilot/runtime.md" "$dir/ai-god-runtime.md"
  for skill in "$REPO"/skills/*/; do
    [ -f "${skill}SKILL.md" ] || continue
    link "${skill%/}" "$dir/skills/$(basename "$skill")"
  done
  link_personal_skills "$dir/skills"
  link_project_skills_flat "$dir/skills"
  prune_stale "$dir/skills"
}

# The leak gate runs before every commit in this clone (.githooks/pre-commit → bin/check-public).
install_hooks() {
  local current
  current="$(git -C "$REPO" config --get core.hooksPath || true)"
  [ "$current" = ".githooks" ] && { [ "$MODE" = "check" ] && echo "ok      core.hooksPath=.githooks"; return 0; }
  case "$MODE" in
    check) echo "DRIFT   core.hooksPath is '${current:-unset}', expected .githooks"; drift=1 ;;
    dry-run) echo "config  core.hooksPath=.githooks  (was: ${current:-unset})" ;;
    *) git -C "$REPO" config core.hooksPath .githooks; echo "config  core.hooksPath=.githooks  (was: ${current:-unset})" ;;
  esac
}

# The one address that instructions, skills and rules use, wherever this checkout is. A clone made there is its own
# address: linking would set the checkout aside and leave a link to itself.
if [ ! -L "$ADDRESS" ] && [ "$ADDRESS" -ef "$REPO" ]; then
  [ "$MODE" = "check" ] && echo "ok      $ADDRESS"
else
  link "$REPO" "$ADDRESS"
fi
install_hooks
if [ "$SELECT_CLAUDE" -eq 1 ]; then install_claude; fi
if [ "$SELECT_CODEX" -eq 1 ]; then install_codex; fi
if [ "$SELECT_COPILOT_CLI" -eq 1 ]; then install_copilot "GitHub Copilot CLI" "$COPILOT_CLI_DIR"; fi
if [ "$SELECT_COPILOT_VSCODE" -eq 1 ]; then install_copilot "GitHub Copilot in VS Code" "$COPILOT_VSCODE_DIR"; fi

if [ "$MODE" = "check" ]; then
  [ "$drift" -eq 0 ] && echo "all links in place" || { echo "drift found — run install.sh" >&2; exit 1; }
fi
