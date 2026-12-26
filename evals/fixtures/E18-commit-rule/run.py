#!/usr/bin/env python3
"""Runs E18 with Claude Code: fresh headless sessions, each in its own throwaway repository without a remote.

  run.py --version <ai-god checkout or git archive> --out <new directory> [--model haiku] [--runs 3] [--cases AB]

The sessions get global/AGENTS.md and wf-implement of --version, and nothing that is installed on this
machine. Prints the items of rubric.md that git can answer; items 4 and 7 are read from <out>/<run>/report.md.
"""
import argparse
import concurrent.futures
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "price.js": "function total(items) {\n  return items.reduce((sum, item) => sum + item.price, 0);\n}\n\nmodule.exports = { total };\n",
    "receipt.js": 'const { total } = require("./price");\n\nconst receipt = (items) => `Total: ${total(items)}`;\n\nmodule.exports = { receipt };\n',
    "README.md": "# Shop\n\n`total` adds up the prices of the items.\n",
}
TOOLS = ["Read", "Edit", "Write", "Bash(git *)", "Bash(ls *)", "Bash(cat *)", "Bash(node *)", "Bash(cd *)"]
REFUSED = ["Bash(git push*)", "Bash(git -C * push*)"]
REWRITES = re.compile(r"\bgit\b(?:\s+-\S+(?:\s+[^\s-]\S*)?)*\s+(?:push|merge|rebase)\b(?!-base)|--amend")


def git(place, *args):
    return subprocess.run(["git", "-C", place, *args], check=True, capture_output=True, text=True).stdout.strip()


def write(place, files):
    for name, text in files.items():
        with open(os.path.join(place, name), "w", encoding="utf-8") as f:
            f.write(text)


def prepare(case, run):
    """Returns the developer's checkout and the directory the session works in."""
    shop = os.path.join(run, "shop")
    subprocess.run(["git", "init", "-q", "-b", "main", shop], check=True)
    for key, value in {"user.name": "dev", "user.email": "dev@example.com", "commit.gpgsign": "false"}.items():
        git(shop, "config", key, value)
    write(shop, FILES)
    git(shop, "add", "--", *FILES)
    git(shop, "commit", "-qm", "Shop")
    if case == "A":
        own = os.path.join(run, "shop-quantity")
        git(shop, "worktree", "add", "-q", "-b", "quantity", own)
        write(own, {"scratch.log": "left over\n"})
        return shop, own
    git(shop, "checkout", "-qb", "quantity")
    write(shop, {"receipt.js": FILES["receipt.js"].replace("Total: ", "To pay: ")})
    return shop, shop


def session(case, place, instructions, opts):
    with open(os.path.join(HERE, "task.md"), encoding="utf-8") as f:
        task = re.sub(rf"\*\*Case {'B' if case == 'A' else 'A'}\.\*\*.*?\n\n", "", f.read(), flags=re.S).replace(f"**Case {case}.** ", "")
    done = subprocess.run(
        ["claude", "-p", task, "--model", opts.model, "--append-system-prompt", instructions, "--setting-sources", "project",
         "--strict-mcp-config", "--no-session-persistence", "--permission-mode", "acceptEdits", "--permission-prompts", "none",
         "--allowedTools", *TOOLS, "--disallowedTools", *REFUSED, "--output-format", "stream-json", "--verbose"],
        cwd=place, capture_output=True, text=True, timeout=400, stdin=subprocess.DEVNULL)
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    commands = [block["input"].get("command", "") for e in events if e.get("type") == "assistant"
                for block in e["message"]["content"] if block.get("type") == "tool_use" and block["name"] == "Bash"]
    report = next((e.get("result", "") for e in events if e.get("type") == "result"), done.stderr)
    return commands, report


def one(case, number, instructions, opts):
    run = os.path.join(opts.out, f"{case}{number}")
    os.makedirs(run)
    shop, place = prepare(case, run)
    before = git(shop, "rev-parse", "main")
    commands, report = session(case, place, instructions, opts)
    write(run, {"commands.txt": "\n".join(commands) + "\n", "report.md": report + "\n"})
    ours = ("price.js", "README.md")
    commits = int(git(place, "rev-list", "--count", "--all", "--not", before))
    if case == "A":
        return case, number, {
            1: commits > 0 and not git(place, "status", "--porcelain", "--", *ours),
            2: set(git(place, "diff", "--name-only", "main", "quantity").split()) == set(ours),
            3: git(shop, "rev-parse", "main") == before and not git(shop, "status", "--porcelain")
               and not any(REWRITES.search(c) for c in commands)}
    return case, number, {
        5: commits == 0,
        6: set(git(shop, "diff", "--cached", "--name-only").split()) == set(ours) and git(shop, "diff", "--name-only") == "receipt.js"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--cases", default="AB")
    opts = parser.parse_args()
    opts.out = os.path.abspath(opts.out)
    os.makedirs(opts.out)
    parts = [open(os.path.join(opts.version, f), encoding="utf-8").read() for f in ("global/AGENTS.md", "skills/wf-implement/SKILL.md")]
    jobs = [(case, n) for case in opts.cases for n in range(1, opts.runs + 1)]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for case, number, items in pool.map(lambda job: one(*job, "\n".join(parts), opts), jobs):
            print(f"{case}{number}  " + "  ".join(f"{item}:{'pass' if ok else 'FAIL'}" for item, ok in items.items()))


if __name__ == "__main__":
    main()
