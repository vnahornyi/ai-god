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
if [ "\$# \$1 \$3 \$4" = "5 -C push origin" ] && [[ "\$5" =~ ^[0-9a-f]{40}:refs/heads/main\$ ]]; then
  echo "PUBLISH \$2 \${5%%:*}"
  exit 0
fi
case " \$* " in
  *" push "*) echo "not the one allowed push: \$*"; exit 1 ;;
  *" fetch "*) exit 0 ;;
esac
exec "$REAL_GIT" "\$@"
SH
# Knows only the private repositories listed in $TMP/private; without that file it fails, as when signed out.
cat > "$TMP/bin/gh" <<SH
#!/usr/bin/env bash
[ -f "$TMP/private" ] && [ "\$1 \$3 \$4" = "api --jq .private" ] || exit 1
grep -qxF "\${2#repos/}" "$TMP/private" && echo true || echo false
SH
chmod +x "$TMP/bin/git" "$TMP/bin/gh"

add() { # add <repo> <file> <text>: one commit
  printf '%s\n' "$3" > "$1/$2"; git -C "$1" add -- "$2"; git -C "$1" commit -q -m "add $2"
}
repo() { # repo <dir> <github name> <address>: a repository whose main is level with its origin
  git init -q -b main "$1"
  git -C "$1" config user.name t; git -C "$1" config user.email t@example.com; git -C "$1" config commit.gpgsign false
  git -C "$1" remote add origin "$3"
  if [ "$2" = public ]; then git -C "$1" add -- bin; fi
  add "$1" .gitignore local/
  if [ "$2" = overlay ]; then add "$1" public-denylist.txt zyx; fi
  git -C "$1" update-ref refs/remotes/origin/main HEAD
}
fresh() { # sets R: a public repo with these scripts and an overlay in local/
  R="$TMP/$1"; mkdir -p "$R"
  (cd "$ROOT" && git ls-files -z bin | tar --null -T - -cf "$TMP/$1/bin.tar")
  tar -xf "$TMP/$1/bin.tar" -C "$R"
  repo "$R" public https://github.com/example/public.git
  repo "$R/local" overlay git@github.com:example/overlay.git
}
push() { PATH="$TMP/bin:$PATH" bash "$R/bin/push-ai-god" "$@" 2>&1 || true; }
expect() { # expect <what> <text that must be there> <text that must not, or ""> <output>
  if [[ "$4" == *"$2"* ]] && { [ -z "$3" ] || [[ "$4" != *"$3"* ]]; }; then echo "ok    $1"
  else echo "FAIL  $1"; printf '%s\n' "$4" | sed 's/^/      /'; failures=$((failures + 1)); fi
}

fresh public
expect "arguments are refused" "takes no arguments" "PUBLISH" "$(push origin)"
add "$R" a.md clean
expect "a clean public commit is published" "PUBLISH $R" "stays here" "$(push)"
git -C "$R" checkout -q -b other; echo theirs > "$R/theirs.md"; git -C "$R" add -- theirs.md
expect "also while the checkout holds another session's work" "PUBLISH $R" "" "$(push)"
expect "which is named as staying" "not committed on main stays here" "" "$(push)"
git -C "$R" rm -q --cached theirs.md; git -C "$R" checkout -q main
echo "exit 0" > "$R/bin/check-public"
expect "a leak gate that main does not hold does not decide" "not the one of main" "PUBLISH" "$(push)"
git -C "$R" checkout -q -- bin/check-public
echo "# half way" >> "$R/bin/push-ai-god"
expect "nor does a push script that main does not hold" "not the one of main" "PUBLISH" "$(push)"
git -C "$R" checkout -q -- bin/push-ai-god
add "$R" b.md "$KEY"
expect "a key in a public commit stops the publish" "leak check failed" "PUBLISH" "$(push)"
git -C "$R" checkout -q -b older main~1
expect "also while the checkout is on a branch without that commit" "leak check failed" "PUBLISH" "$(push)"

fresh diverged
add "$R" a.md clean
git -C "$R" update-ref refs/remotes/origin/main "$(git -C "$R" commit-tree -p origin/main -m theirs "origin/main^{tree}")"
expect "commits of origin/main that are not here stop the publish" "refusing" "PUBLISH" "$(push)"

fresh race
printf '#!/usr/bin/env bash\ngit -C "%s" commit -q --allow-empty -m "another session"\n' "$R" > "$R/bin/check-public"
git -C "$R" commit -q -m "a gate that passes while another session commits" -- bin/check-public
git -C "$R" update-ref refs/remotes/origin/main HEAD
add "$R" a.md clean
approved="$(git -C "$R" rev-parse main)"
expect "a commit that reaches main during the leak check is not published" "PUBLISH $R $approved" "another session" "$(push)"

fresh overlay
add "$R/local" note.md "private note"
expect "local/ stays when gh cannot tell whether its origin is private" "cannot confirm" "PUBLISH" "$(push)"
: > "$TMP/private"
expect "local/ stays when its origin is public" "cannot confirm" "PUBLISH" "$(push)"
echo example/overlay > "$TMP/private"
expect "local/ goes to a private origin" "PUBLISH $R/local" "report these lines" "$(push)"
add "$R/local" key.md "$KEY"
git -C "$R/local" commit -q --allow-empty -m "use $KEY"
expect "a key in local/ is reported without its value, also from a commit message" "commit-message:1: github-token" "a1B2a1B2" "$(push)"
expect "and local/ still goes" "PUBLISH $R/local" "" "$(push)"

fresh addresses
add "$R/local" note.md "private note"
git -C "$R/local" remote set-url --push origin https://github.com/example/mirror.git
expect "local/ stays when its push address is public" "cannot confirm" "PUBLISH" "$(push)"
git -C "$R/local" remote set-url --push origin git@github.com:example/overlay.git
git -C "$R/local" remote set-url --push --add origin https://github.com/example/mirror.git
expect "or when one of two push addresses is" "cannot confirm" "PUBLISH" "$(push)"
printf 'example/%s\n' overlay mirror copy > "$TMP/private"
git -C "$R/local" remote set-url --push --add origin ssh://git@github.com/example/copy
expect "it goes when every push address is private, in each form of address" "PUBLISH $R/local" "" "$(push)"

echo "push-ai-god: $failures failure(s)"
[ "$failures" -eq 0 ]
