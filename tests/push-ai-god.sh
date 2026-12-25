#!/usr/bin/env bash
# What bin/push-ai-god refuses and what it publishes. Stand-ins for git and gh on PATH record a publish
# instead of running it and never touch the network.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
REAL_GIT="$(command -v git)"
KEY="ghp""_$(printf 'a1B2%.0s' 1 2 3 4 5 6 7 8 9)" # built from pieces, so this file passes the leak gate
failures=0

mkdir -p "$TMP/bin"
cat > "$TMP/bin/git" <<SH
#!/usr/bin/env bash
for a in "\$@"; do
  case "\$a" in
    push) echo "PUBLISH \$2"; exit 0 ;;
    fetch) exit 0 ;;
  esac
done
exec "$REAL_GIT" "\$@"
SH
printf '#!/usr/bin/env bash\ncat "%s/private" 2>/dev/null || exit 1\n' "$TMP" > "$TMP/bin/gh"
chmod +x "$TMP/bin/git" "$TMP/bin/gh"

add() { # add <repo> <file> <text>: one commit
  printf '%s\n' "$3" > "$1/$2"; git -C "$1" add -- "$2"; git -C "$1" commit -q -m "add $2"
}
repo() { # repo <dir> <github name>: a repository whose main is level with its origin
  git init -q -b main "$1"
  git -C "$1" config user.name t; git -C "$1" config user.email t@example.com; git -C "$1" config commit.gpgsign false
  git -C "$1" remote add origin "https://github.com/example/$2.git"
  if [ "$2" = public ]; then git -C "$1" add -- bin; fi
  add "$1" .gitignore local/
  if [ "$2" = overlay ]; then add "$1" public-denylist.txt zyx; fi
  git -C "$1" update-ref refs/remotes/origin/main HEAD
}
fresh() { # sets R: a public repo with these scripts and an overlay in local/
  R="$TMP/$1"; mkdir -p "$R"
  (cd "$ROOT" && git ls-files -z bin | tar --null -T - -cf -) | tar -xf - -C "$R"
  repo "$R" public; repo "$R/local" overlay
}
push() { PATH="$TMP/bin:$PATH" bash "$R/bin/push-ai-god" "$@" 2>&1 || true; }
expect() { # expect <what> <text that must be there> <text that must not, or ""> <output>
  if [[ "$4" == *"$2"* ]] && { [ -z "$3" ] || [[ "$4" != *"$3"* ]]; }; then echo "ok    $1"
  else echo "FAIL  $1"; printf '%s\n' "$4" | sed 's/^/      /'; failures=$((failures + 1)); fi
}

fresh public
expect "arguments are refused" "takes no arguments" "PUBLISH" "$(push origin)"
add "$R" a.md clean
expect "a clean public commit is published" "PUBLISH $R" "" "$(push)"
add "$R" b.md "$KEY"
expect "a key in a public commit stops the publish" "leak check failed" "PUBLISH" "$(push)"

fresh overlay
add "$R/local" note.md "private note"
expect "local/ stays when gh cannot tell whether its origin is private" "cannot confirm" "PUBLISH" "$(push)"
echo false > "$TMP/private"
expect "local/ stays when its origin is public" "cannot confirm" "PUBLISH" "$(push)"
echo true > "$TMP/private"
expect "local/ goes to a private origin" "PUBLISH $R/local" "report these lines" "$(push)"
add "$R/local" key.md "$KEY"
expect "a key in local/ is reported without its value" "report these lines" "a1B2a1B2" "$(push)"
expect "and local/ still goes" "PUBLISH $R/local" "" "$(push)"

echo "push-ai-god: $failures failure(s)"
[ "$failures" -eq 0 ]
