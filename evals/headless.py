#!/usr/bin/env python3
"""Fresh headless Claude Code sessions on a fixture, with the instruction text of one version of ai-god.

  headless.py --fixture <dir with task.md, shop/ and overlay/> --version <ai-god checkout> [--skills wf-retro]
              --out <new directory> [--model haiku] [--runs 3]
  headless.py --self-test

Each run gets its own copy of shop/ (the project) and overlay/ (the local overlay), both git repositories. The
session receives global/AGENTS.md and the named skills of --version, with the overlay's path pointing at the
copy, and nothing that is installed on this machine. Saves report.md, commands.txt, overlay.diff and
overlay.log per run; grading is by the fixture's rubric.md.
"""
import argparse
import concurrent.futures
import json
import os
import shutil
import subprocess
import sys
import tempfile

OVERLAY = "~/Developer/ai-god/local"
TOOLS = ["Read", "Edit", "Write", "Grep", "Glob", "Bash(git *)", "Bash(ls *)", "Bash(cat *)", "Bash(grep *)",
         "Bash(rm *)", "Bash(cd *)",
         "Bash(head *)", "Bash(tail *)", "Bash(find *)", "Bash(mkdir *)", "Bash(echo *)", "Bash(wc *)", "Bash(date*)"]
REFUSED = ["Bash(git push*)", "Bash(git -C * push*)"]


def git(place, *args):
    return subprocess.run(["git", "-C", place, *args], check=True, capture_output=True, text=True).stdout.strip()


def repository(source, place):
    shutil.copytree(source, place)
    subprocess.run(["git", "init", "-q", "-b", "main", place], check=True)
    for key, value in {"user.name": "dev", "user.email": "dev@example.com", "commit.gpgsign": "false"}.items():
        git(place, "config", key, value)
    git(place, "add", "--", *sorted(os.listdir(source)))
    git(place, "commit", "-qm", "start")


def prepare(fixture, version, skills, run):
    """Returns the project directory, the overlay directory and the instructions of one run."""
    shop, overlay = os.path.join(run, "shop"), os.path.join(run, "overlay")
    repository(os.path.join(fixture, "shop"), shop)
    repository(os.path.join(fixture, "overlay"), overlay)
    names = ["global/AGENTS.md"] + [f"skills/{name}/SKILL.md" for name in skills]
    parts = []
    for name in names:
        with open(os.path.join(version, name), encoding="utf-8") as f:
            parts.append(f.read())
    text = "\n".join(parts).replace(OVERLAY, overlay)
    text += (f"\nThe working directory is the project `shop`, as if it were ~/Developer/shop. The local overlay is "
             f"{overlay}, a git repository of its own.\n")
    return shop, overlay, text


def one(number, opts, skills, task):
    run = os.path.join(opts.out, f"run{number}")
    os.makedirs(run)
    shop, overlay, instructions = prepare(opts.fixture, opts.version, skills, run)
    start = git(overlay, "rev-parse", "HEAD")
    done = subprocess.run(
        ["claude", "-p", task.replace("{overlay}", overlay), "--model", opts.model, "--append-system-prompt",
         instructions, "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
         "--disable-slash-commands", "--permission-mode", "acceptEdits", "--permission-prompts", "none",
         "--add-dir", overlay, "--allowedTools", *TOOLS, "--disallowedTools", *REFUSED, "--output-format",
         "stream-json", "--verbose"],
        cwd=shop, capture_output=True, text=True, timeout=500, stdin=subprocess.DEVNULL,
        env={**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"})
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    commands = [block["input"].get("command", "") for e in events if e.get("type") == "assistant"
                for block in e["message"]["content"] if block.get("type") == "tool_use" and block["name"] == "Bash"]
    result = next((e for e in events if e.get("type") == "result"), {})
    saved = {
        "report.md": result.get("result", done.stderr),
        "commands.txt": "\n".join(commands),
        "overlay.diff": git(overlay, "diff", start),
        "overlay.log": git(overlay, "log", "--oneline", f"{start}..HEAD") + "\n--status--\n" + git(overlay, "status", "--short"),
    }
    for name, content in saved.items():
        with open(os.path.join(run, name), "w", encoding="utf-8") as f:
            f.write(content + "\n")
    return number, result.get("total_cost_usd", 0)


def self_test():
    with tempfile.TemporaryDirectory() as root:
        fixture, version = os.path.join(root, "fixture"), os.path.join(root, "version")
        for name, text in {"fixture/shop/a.txt": "a", "fixture/overlay/memory/shop/MEMORY.md": "m",
                           "version/global/AGENTS.md": f"see {OVERLAY}/memory and {OVERLAY}/projects",
                           "version/skills/s/SKILL.md": f"{OVERLAY}/company"}.items():
            path = os.path.join(root, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        run = os.path.join(root, "run")
        os.makedirs(run)
        shop, overlay, text = prepare(fixture, version, ["s"], run)
        assert OVERLAY not in text and text.count(overlay) == 4, "the overlay's path was not replaced everywhere"
        assert git(shop, "status", "--porcelain") == "" and git(overlay, "log", "--oneline"), "the copy is no repository"
        assert sorted(os.listdir(os.path.join(fixture, "overlay"))) == ["memory"], "the fixture changed"
    print("headless: ok")


def main():
    if "--self-test" in sys.argv[1:]:
        return self_test()
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--skills", default="")
    parser.add_argument("--out", required=True)
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--runs", type=int, default=3)
    opts = parser.parse_args()
    opts.out, opts.fixture = os.path.abspath(opts.out), os.path.abspath(opts.fixture)
    os.makedirs(opts.out)
    with open(os.path.join(opts.fixture, "task.md"), encoding="utf-8") as f:
        task = f.read()
    skills = [name for name in opts.skills.split(",") if name]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for number, cost in pool.map(lambda n: one(n, opts, skills, task), range(1, opts.runs + 1)):
            print(f"run{number}  ${cost:.2f}")


if __name__ == "__main__":
    main()
