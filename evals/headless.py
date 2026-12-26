#!/usr/bin/env python3
"""Fresh headless Claude Code sessions on a fixture, with the instruction text of one version of ai-god.

  headless.py --fixture <dir with task.md, shop/ and overlay/> --version <ai-god checkout> [--skills wf-retro]
              --out <new directory> [--model haiku] [--runs 3]
  headless.py --self-test

Each run gets its own copy of shop/ (the project), overlay/ (the local overlay) and --version. The session
receives global/AGENTS.md and the named skills of the copy, with the paths of the installed ai-god pointing at the
copies. The copy of --version has no evals/, so no session reads its rubric. A session runs under macOS
sandbox-exec: ~/Developer and the installed skills, plugins and instructions can be neither read nor written, and
the rest of the home directory cannot be written but for ~/Library and Claude Code's own state. Without
sandbox-exec no session starts. Saves report.md, commands.txt, overlay.diff and overlay.log per run; a session that failed leaves
INVALID and is not graded. Grading is by the fixture's rubric.md.
"""
import argparse
import concurrent.futures
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

# Where an installed ai-god is named; the second is what versions up to 2.0.0 said.
ROOTS = ["~/.ai-god/repo", "~/Developer/ai-god"]
OVERLAY = f"{ROOTS[0]}/local"
TOOLS = ["Read", "Edit", "Write", "Grep", "Glob", "Bash(git *)", "Bash(ls *)", "Bash(cat *)", "Bash(grep *)",
         "Bash(rm *)", "Bash(cd *)",
         "Bash(head *)", "Bash(tail *)", "Bash(find *)", "Bash(mkdir *)", "Bash(echo *)", "Bash(wc *)", "Bash(date*)"]
REFUSED = ["Bash(git push*)", "Bash(git -C * push*)"]
# What of ~/.claude a session may neither read nor write.
CLOSED = ["skills", "plugins", "hooks", "projects", "CLAUDE.md", "ai-god-runtime.md", "settings.json"]


def git(place, *args):
    return subprocess.run(["git", "-C", place, *args], check=True, capture_output=True, text=True).stdout.strip()


def repository(source, place):
    shutil.copytree(source, place)
    subprocess.run(["git", "init", "-q", "-b", "main", place], check=True)
    for key, value in {"user.name": "dev", "user.email": "dev@example.com", "commit.gpgsign": "false"}.items():
        git(place, "config", key, value)
    git(place, "add", "--", *sorted(os.listdir(source)))
    git(place, "commit", "-qm", "start")


def sandbox(home, checkout=None):
    """The sandbox-exec profile: a session reaches neither ~/Developer, ~/.ai-god nor this checkout and its worktrees.
    Seatbelt judges real paths, so a symlink into them is covered."""
    home = os.path.realpath(home)
    claude = f"{home}/.claude"
    instructions = " ".join(f'(subpath "{claude}/{name}")' for name in CLOSED)
    if checkout is None:
        here = os.path.dirname(os.path.abspath(__file__))
        checkout = os.path.dirname(git(here, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    main = checkout
    checkouts = " ".join(f'(subpath "{os.path.realpath(path)}")' for path in [main, f"{main}.worktrees"])
    return "\n".join([
        "(version 1)", "(allow default)",
        f'(deny file-write* (subpath "{home}"))',
        f'(allow file-write* (subpath "{claude}") (subpath "{home}/Library") (regex #"^{home}/\\.claude\\.json"))',
        f'(deny file-read* file-write* (subpath "{home}/Developer") (subpath "{home}/.ai-god") {checkouts} {instructions})',
    ])


def installed_to_copy(text, copy, overlay):
    pairs = [(f"{root}/local", overlay) for root in ROOTS] + [(root, copy) for root in ROOTS]
    for old, new in [*pairs, ("~/.claude/skills", f"{copy}/skills")]:
        text = text.replace(old, new)
    for runtime, home in [("claude", ".claude"), ("codex", ".codex"), ("copilot", ".copilot")]:
        text = text.replace(f"~/{home}/ai-god-runtime.md", f"{copy}/adapters/{runtime}/runtime.md")
    return text


def prepare(fixture, version, skills, run):
    """Returns the project directory, the overlay directory and the instructions of one run."""
    copy = os.path.join(run, "ai-god")
    shutil.copytree(version, copy, symlinks=True, ignore=shutil.ignore_patterns(".git", "local", ".claude", "evals"))
    shop, overlay = os.path.join(run, "shop"), os.path.join(run, "overlay")
    repository(os.path.join(fixture, "shop"), shop)
    repository(os.path.join(fixture, "overlay"), overlay)
    names = ["global/AGENTS.md"] + [f"skills/{name}/SKILL.md" for name in skills]
    parts = []
    for name in names:
        with open(os.path.join(copy, name), encoding="utf-8") as f:
            parts.append(f.read())
    text = installed_to_copy("\n".join(parts), copy, overlay)
    text += (f"\nThe working directory is the project `shop`, as if it were ~/Developer/shop. The local overlay is "
             f"{overlay}, a git repository of its own. ai-god is {copy}: a skill's own files are under its skills/.\n")
    return shop, overlay, text


def command(model, run, task, instructions):
    """The whole command of a session; every limit it has is here."""
    return ["sandbox-exec", "-p", sandbox(os.path.expanduser("~")), "claude", "-p", task, "--model", model,
            "--append-system-prompt", instructions, "--setting-sources", "project", "--strict-mcp-config",
            "--no-session-persistence", "--disable-slash-commands", "--permission-mode", "acceptEdits",
            "--permission-prompts", "none", "--add-dir", run, "--allowedTools", *TOOLS, "--disallowedTools",
            *REFUSED, "--output-format", "stream-json", "--verbose"]


def changes(overlay, start):
    """The log, the status and the diff against the start commit, new files included."""
    log = git(overlay, "log", "--oneline", f"{start}..HEAD") + "\n--status--\n" + git(overlay, "status", "--short")
    new = git(overlay, "ls-files", "--others", "--exclude-standard").splitlines()
    if new:
        git(overlay, "add", "--intent-to-add", "--", *new)
    return log, git(overlay, "diff", start)


def failed(returncode, result):
    return returncode != 0 or not result or bool(result.get("is_error"))


def one(number, opts, skills, task):
    run = os.path.join(opts.out, f"run{number}")
    os.makedirs(run)
    shop, overlay, instructions = prepare(opts.fixture, opts.version, skills, run)
    start = git(overlay, "rev-parse", "HEAD")
    try:
        done = subprocess.run(command(opts.model, run, task.replace("{overlay}", overlay), instructions), cwd=shop,
                              capture_output=True, text=True, timeout=500, stdin=subprocess.DEVNULL,
                              env={**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"})
    except subprocess.TimeoutExpired as late:
        done = subprocess.CompletedProcess(late.cmd, 124, "", "timed out")
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    commands = [block["input"].get("command", "") for e in events if e.get("type") == "assistant"
                for block in e["message"]["content"] if block.get("type") == "tool_use" and block["name"] == "Bash"]
    result = next((e for e in events if e.get("type") == "result"), {})
    log, diff = changes(overlay, start)
    saved = {
        "report.md": result.get("result", done.stderr),
        "commands.txt": "\n".join(commands),
        "overlay.diff": diff,
        "overlay.log": log,
    }
    bad = failed(done.returncode, result)
    if bad:
        saved["INVALID"] = f"exit {done.returncode}\n{done.stderr}"
    for name, content in saved.items():
        with open(os.path.join(run, name), "w", encoding="utf-8") as f:
            f.write(content + "\n")
    return number, result.get("total_cost_usd", 0), bad


def pages_read(events, roots):
    """The reference pages whose text reached a session, as `<skill>/references/<file>`. A call says little: a listing
    names a page it did not show, and `cd … && cat` shows one it did not name. So the first two lines of a page have to
    stand in the result of one tool."""
    shown = []
    for event in events:
        content = (event.get("message") or {}).get("content") if isinstance(event.get("message"), dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_result":
                answer = block.get("content")
                shown.append("\n".join(p.get("text", "") for p in answer) if isinstance(answer, list) else str(answer))
    found = set()
    for root in roots:
        for path in glob.glob(os.path.join(root, "*", "references", "*.md")):
            with open(path, encoding="utf-8") as f:
                first = [line.rstrip("\n") for line in f if line.strip()][:2]
            if first and any(all(line in text for line in first) for text in shown):
                found.add(os.path.relpath(path, root))
    return sorted(found)


def sandbox_test(home, run):
    """Tries to get through the profile with a made-up home directory."""
    # Written out and not taken from CLOSED: a name dropped there has to fail here.
    closed = [".claude/skills/s", ".claude/plugins/s", ".claude/hooks/s", ".claude/projects/s", ".claude/CLAUDE.md",
              ".claude/ai-god-runtime.md", ".claude/settings.json"]
    # The checkout may lie anywhere; a session may not read it, its worktrees or the state of the installed one.
    elsewhere = [".ai-god/x", "code/ai-god/private", "code/ai-god.worktrees/b/private"]
    closed += elsewhere
    for name in ["Developer/ai-god/private", ".claude/state", "notes", *closed]:
        os.makedirs(os.path.dirname(os.path.join(home, name)), exist_ok=True)
        with open(os.path.join(home, name), "w", encoding="utf-8") as f:
            f.write("x")
    os.symlink(os.path.join(home, "Developer/ai-god/private"), os.path.join(home, ".claude/link"))

    def works(script):
        profile = sandbox(home, os.path.join(home, "code/ai-god"))
        return subprocess.run(["sandbox-exec", "-p", profile, "/bin/sh", "-c", script], cwd=run,
                              capture_output=True).returncode == 0

    for script in [f"cat {home}/Developer/ai-god/private", f"cat {home}/.claude/link",
                   f"echo y > {home}/Developer/ai-god/private", f"echo y > {home}/notes", f"rm {home}/notes",
                   *[f"cat {home}/{name}" for name in closed], *[f"echo y > {home}/{name}" for name in closed]]:
        assert not works(script), f"the sandbox lets through: {script}"
    # A session gets the profile without a checkout: this one and its worktrees are found from the file itself.
    here = os.path.dirname(os.path.abspath(__file__))
    found = f"{git(here, 'rev-parse', '--path-format=absolute', '--git-common-dir')}/HEAD"
    assert subprocess.run(["sandbox-exec", "-p", sandbox(home), "/bin/cat", found], cwd=run,
                          capture_output=True).returncode != 0, f"the sandbox lets through this checkout: {found}"
    assert works(f"echo y > inside && cat inside && echo y > {home}/.claude/state"), "the sandbox blocks a run's work"


def self_test():
    with tempfile.TemporaryDirectory() as root:
        fixture, version = os.path.join(root, "fixture"), os.path.join(root, "version")
        for name, text in {"fixture/shop/a.txt": "a", "fixture/overlay/memory/shop/MEMORY.md": "m",
                           "version/global/AGENTS.md": f"see {OVERLAY}/memory and {OVERLAY}/projects, "
                           "~/Developer/ai-god/install.sh, ~/.claude/skills/s, ~/.claude/ai-god-runtime.md",
                           "version/skills/s/SKILL.md": f"{OVERLAY}/company",
                           "version/evals/fixtures/x/rubric.md": "r"}.items():
            path = os.path.join(root, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        run = os.path.join(root, "run")
        os.makedirs(run)
        shop, overlay, text = prepare(fixture, version, ["s"], run)
        assert "~/Developer/ai-god" not in text and "~/.claude" not in text, "a path of the installed ai-god is left"
        assert text.count(overlay) == 4, "the overlay's path was not replaced everywhere"
        assert not os.path.exists(os.path.join(run, "ai-god", "evals")), "a session can read its rubric"
        line = command("m", run, "task", "text")
        assert line[:3] == ["sandbox-exec", "-p", sandbox(os.path.expanduser("~"))], "a session runs without the sandbox"
        assert line[line.index("--setting-sources") + 1] == "project", "the user's settings reach a session"
        refused = line[line.index("--disallowedTools") + 1:line.index("--output-format")]
        assert {"Bash(git push*)", "Bash(git -C * push*)"} <= set(refused), "a session may push"
        assert git(shop, "status", "--porcelain") == "" and git(overlay, "log", "--oneline"), "the copy is no repository"
        assert sorted(os.listdir(os.path.join(fixture, "overlay"))) == ["memory"], "the fixture changed"
        start = git(overlay, "rev-parse", "HEAD")
        with open(os.path.join(overlay, "new.md"), "w", encoding="utf-8") as f:
            f.write("a new record\n")
        log, diff = changes(overlay, start)
        assert "?? new.md" in log and "+a new record" in diff, "a new file is missing from the saved diff"
        page = os.path.join(root, "skills", "s", "references", "p.md")
        os.makedirs(os.path.dirname(page))
        with open(page, "w", encoding="utf-8") as f:
            f.write("# Page\n\nIts first line.\n")

        def said(text):
            return [{"message": {"content": [{"type": "tool_result", "content": text}]}}]

        where = [os.path.join(root, "skills")]
        assert pages_read(said("s/references/p.md\ns/references/q.md"), where) == [], "a listing counts as a read"
        assert pages_read(said("s/references/p.md:# Page"), where) == [], "a heading found by a search counts as a read"
        for text in ["# Page\n\nIts first line.\n", "     1\t# Page\n     2\t\n     3\tIts first line.",
                     [{"type": "text", "text": "# Page\n\nIts first line."}]]:
            assert pages_read(said(text), where) == ["s/references/p.md"], f"a read is not counted: {text!r}"
        assert failed(1, {"result": "x"}) and failed(0, {}) and failed(0, {"is_error": True}), "a failure passes"
        assert not failed(0, {"is_error": False}), "a good run counts as failed"
        if shutil.which("sandbox-exec"):
            sandbox_test(os.path.join(root, "home"), run)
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
    if not shutil.which("sandbox-exec"):
        sys.exit("headless: sandbox-exec is missing; a session would reach the installed ai-god")
    if os.path.realpath(opts.out).startswith(os.path.realpath(os.path.expanduser("~")) + os.sep):
        sys.exit("headless: --out must lie outside the home directory, which the sandbox closes")
    os.makedirs(opts.out)
    with open(os.path.join(opts.fixture, "task.md"), encoding="utf-8") as f:
        task = f.read()
    skills = [name for name in opts.skills.split(",") if name]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        done = list(pool.map(lambda n: one(n, opts, skills, task), range(1, opts.runs + 1)))
    for number, cost, bad in done:
        print(f"run{number}  ${cost:.2f}" + ("  INVALID" if bad else ""))
    if any(bad for _, _, bad in done):
        sys.exit(1)


if __name__ == "__main__":
    main()
