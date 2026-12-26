#!/usr/bin/env bash
# Every check of this repo at the same time: the syntax, the gates, each script's own self-test and the
# scenarios in tests/. Run it before you hand a change over; CI runs it on Linux and macOS. Exits 1 when any failed.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT
names=()

check() { # check <command...>: starts it
  local file="$OUT/${#names[@]}"
  names+=("$*")
  { "$@" > "$file" 2>&1 && echo ok || echo FAIL; } > "$file.result" &
}
syntax() {
  python3 - <<'PY'
import ast, json, subprocess, sys
files = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], stdout=subprocess.PIPE, check=True)
failed = 0
for name in sorted(set(files.stdout.decode().split("\0")) - {""}):
    with open(name, "rb") as f:
        text = f.read()
    shebang = text.split(b"\n", 1)[0] if text.startswith(b"#!") else b""
    try:
        if name.endswith(".json"):
            json.loads(text)
        elif name.endswith(".py") or b"python" in shebang:
            ast.parse(text, name)
        elif name.endswith(".sh") or shebang.endswith(b"sh"):
            subprocess.run(["bash", "-n", name], check=True)
    except (SyntaxError, ValueError, subprocess.CalledProcessError) as error:
        print(f"{name}: {error}")
        failed = 1
sys.exit(failed)
PY
}

check syntax
check bin/lint-skills
check bin/check-public
for script in $(git grep --untracked -l -e '"--self-test"' -- bin skills evals); do
  check python3 "$script" --self-test
done
for scenarios in tests/*.sh; do
  [ "$scenarios" = tests/all.sh ] || check "$scenarios"
done
wait

failures=0
for i in "${!names[@]}"; do
  result="$(cat "$OUT/$i.result")"
  printf '%-5s %s\n' "$result" "${names[$i]}"
  [ "$result" = ok ] || { sed 's/^/      /' "$OUT/$i"; failures=$((failures + 1)); }
done
echo "all: $failures of ${#names[@]} failed"
[ "$failures" -eq 0 ]
