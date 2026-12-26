#!/usr/bin/env python3
"""Measure real skill loads: one fresh `claude -p` session per prompt in evals/routing/cases.md.

  run_real.py --model ALIAS --out RUN.md [--effort LEVEL] [--cases 1,5,31] [--jobs 4] [--fixture]

--fixture runs each session in a copy of evals/routing/fixture-rn, a small React Native app, and adds
the read-only Glob and Grep so the session can see what is in scope.

Unlike the self-report runner brief in cases.md, nothing tells the session it is being measured.
--version <checkout> measures that version and not the installed one: each session gets its skills as project skills and
its global instructions, with the developer's overlay skills beside them, and runs in the sandbox of headless.py, which
closes the installed ones.

Each session gets only the Skill and Read tools and no MCP servers, in an empty directory, so a
prompt such as "create a Jira ticket" can load skills but cannot act. RUN.md is a table for grade.py;
RUN.md.jsonl keeps every session's load order as the raw record. Claude Code only: other runtimes
keep the runner brief.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from grade import key_skills, personal_skills

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import headless  # noqa: E402

SKILLS = os.path.realpath(os.path.join(HERE, "..", "..", "skills"))
FIXTURE = os.path.join(HERE, "fixture-rn")
READ_SKILL = re.compile(r"/skills/([a-z0-9-]+)/SKILL\.md$")
TIMEOUT = 300


def prompts():
    out = {}
    for line in open(os.path.join(HERE, "cases.md"), encoding="utf-8"):
        if re.match(r"^\| \d+ \|", line):
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            out[int(cols[0])] = cols[1]
    return out


def loads(stream):
    """Skill names in load order, from Skill calls and from reads of a SKILL.md."""
    found, via, error = [], {}, None
    for raw in stream.splitlines():
        try:
            event = json.loads(raw)
        except ValueError:
            continue
        if event.get("type") == "result" and event.get("is_error"):
            error = str(event.get("result"))[:200]
        if event.get("type") != "assistant":
            continue
        for block in event["message"].get("content", []):
            if block.get("type") != "tool_use":
                continue
            args = block.get("input", {})
            name = args.get("skill") if block["name"] == "Skill" else None
            if block["name"] == "Read":
                m = READ_SKILL.search(args.get("file_path", ""))
                name = m.group(1) if m else None
            if name and name not in found:
                found.append(name)
            if name and block["name"] == "Skill":
                via[name] = "skill"
            elif name:
                via.setdefault(name, "read")
    return found, via, error


def overlay_dir():
    out = subprocess.run(["git", "-C", HERE, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                         capture_output=True, text=True, check=True)
    return os.path.join(os.path.dirname(out.stdout.strip()), "local")


def install_version(work, version, overlay):
    """What install.sh would give a session, as project files of `work`."""
    copy, local = os.path.join(work, "ai-god"), os.path.join(work, "local")
    shutil.copytree(version, copy, symlinks=True, ignore=shutil.ignore_patterns(".git", "local", ".claude", "evals"))
    skills = os.path.join(work, ".claude", "skills")
    shutil.copytree(os.path.join(copy, "skills"), skills, dirs_exist_ok=True)
    os.makedirs(os.path.join(local, "skills"))
    source = os.path.join(overlay, "skills")
    for name in sorted(os.listdir(source)) if os.path.isdir(source) else []:
        # A public skill of the version wins over a copy of it in the overlay, and then has no index row.
        if os.path.exists(os.path.join(source, name, "SKILL.md")) and not os.path.exists(os.path.join(skills, name)):
            shutil.copytree(os.path.join(source, name), os.path.join(skills, name))
            shutil.copytree(os.path.join(source, name), os.path.join(local, "skills", name))
    for name in ["profile.md", os.path.join("skills", "INDEX.md")]:
        if os.path.exists(os.path.join(overlay, name)):
            shutil.copy(os.path.join(overlay, name), os.path.join(local, name))
    with open(os.path.join(copy, "global", "AGENTS.md"), encoding="utf-8") as f:
        text = headless.installed_to_copy(f.read(), copy, local)
    with open(os.path.join(work, "CLAUDE.md"), "a", encoding="utf-8") as f:
        f.write(f"{text}\nThe local overlay is {local}.\n")


def session(prompt, opts):
    """The command of one session; a measured version runs in the sandbox, without the installed settings."""
    tools = "Skill,Read,Glob,Grep" if opts.fixture else "Skill,Read"
    command = ["claude", "-p", prompt, "--model", opts.model, "--output-format", "stream-json",
               "--verbose", "--tools", tools, "--allowedTools", tools,
               "--strict-mcp-config", "--no-session-persistence"]
    if opts.effort:
        command += ["--effort", opts.effort]
    if opts.version:
        command = ["sandbox-exec", "-p", headless.sandbox(os.path.expanduser("~")), *command,
                   "--setting-sources", "project"]
    return command


def header(opts):
    """What a saved table was measured on."""
    at = subprocess.run(["git", "-C", opts.version or HERE, "rev-parse", "--short", "HEAD"],
                        capture_output=True, text=True).stdout.strip() or "unknown"
    return (f"<!-- commit {at} · model {opts.model} · effort {opts.effort or 'default'} · "
            f"{datetime.date.today()} · {'measured version' if opts.version else 'installed'} · "
            f"{'fixture app' if opts.fixture else 'no project files'} -->\n")


def self_test():
    with tempfile.TemporaryDirectory() as root:
        def put(text, *path):
            full = os.path.join(root, *path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8") as f:
                f.write(text)

        put(f"see {headless.OVERLAY}/skills and ~/.claude/skills/pub", "version", "global", "AGENTS.md")
        put("public", "version", "skills", "pub", "SKILL.md")
        put("copy in the overlay", "overlay", "skills", "pub", "SKILL.md")
        put("own", "overlay", "skills", "own", "SKILL.md")
        put("index", "overlay", "skills", "INDEX.md")
        work = os.path.join(root, "work")
        os.makedirs(work)
        install_version(work, os.path.join(root, "version"), os.path.join(root, "overlay"))

        def got(*path):
            with open(os.path.join(work, *path), encoding="utf-8") as f:
                return f.read()

        assert got(".claude", "skills", "pub", "SKILL.md") == "public", "the version's skill is not the one installed"
        assert got(".claude", "skills", "own", "SKILL.md") == "own", "an overlay skill is missing"
        assert got("local", "skills", "INDEX.md") == "index", "the index is missing"
        text = got("CLAUDE.md")
        assert not any(old in text for old in ["~/.claude", *headless.ROOTS]), "a path of the installed ai-god is left"
    opts = argparse.Namespace(model="m", effort=None, fixture=False, version="/v")
    line = session("p", opts)
    assert line[:2] == ["sandbox-exec", "-p"] and line[-2:] == ["--setting-sources", "project"], "no sandbox"
    opts.version = None
    assert session("p", opts)[0] == "claude", "the installed run is sandboxed"
    assert "model m" in header(opts), "the table does not say what was measured"
    print("run_real: ok")
    return 0


def run_one(number, prompt, opts):
    command = session(prompt, opts)
    with tempfile.TemporaryDirectory() as work:
        if opts.fixture:
            work = os.path.join(work, "app")
            shutil.copytree(FIXTURE, work)
            # Stored without the dot so the repo's ignore rule for plans does not hide it.
            os.rename(os.path.join(work, "dot-claude"), os.path.join(work, ".claude"))
        env = dict(os.environ)
        if opts.version:
            install_version(work, opts.version, overlay_dir())
            env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        try:
            done = subprocess.run(command, cwd=work, capture_output=True, text=True, env=env,
                                  timeout=TIMEOUT, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return number, [], {}, "timeout", []
    found, via, error = loads(done.stdout)
    if done.returncode and not error:
        error = f"exit {done.returncode}: {done.stderr[:200]}"
    return number, found, via, error, pages(done.stdout, opts.version)


def pages(stream, version):
    """Reference pages whose text reached the session: a skill loaded is not yet a skill followed."""
    events = [json.loads(line) for line in stream.splitlines() if line.startswith("{")]
    roots = [os.path.join(version, "skills") if version else SKILLS, os.path.join(overlay_dir(), "skills")]
    return headless.pages_read(events, roots)


def hidden(overlay):
    """Overlay names that stay private: those the key does not name."""
    return overlay - key_skills()


def row(number, found, project, mine):
    # Overlay skill names are private: the public record says only that a personal skill loaded.
    names = ["personal" if s in mine else s.split(":")[-1] if s.split(":")[-1] in project else s for s in found]
    stage = [s for s in names if s.startswith("wf-")] + [s for s in names if s == "ai-workflow"]
    domain = [s for s in names if s in project and not s.startswith("wf-") and s != "ai-workflow"]
    other = [s for s in names if s not in project and not s.startswith("wf-")]
    return f"| {number} | {', '.join(stage) or 'none'} | {', '.join(domain) or 'none'} | {', '.join(other) or 'none'} |"


def main():
    if "--self-test" in sys.argv[1:]:
        return self_test()
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort")
    parser.add_argument("--out", required=True)
    parser.add_argument("--cases")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--fixture", action="store_true")
    parser.add_argument("--version", type=os.path.abspath)
    opts = parser.parse_args()
    cases = prompts()
    if opts.cases:
        cases = {n: cases[n] for n in map(int, opts.cases.split(","))}
    mine = hidden(personal_skills())
    project = set(os.listdir(SKILLS)) | {"wf-worklog"} | key_skills() | personal_skills()
    with concurrent.futures.ThreadPoolExecutor(opts.jobs) as pool:
        results = sorted(pool.map(lambda c: run_one(c[0], c[1], opts), cases.items()))
    with open(opts.out, "w", encoding="utf-8") as table, open(opts.out + ".jsonl", "w", encoding="utf-8") as raw:
        table.write(header(opts) + "| # | stage skill | domain skills | other skills |\n|---|---|---|---|\n")
        for number, found, via, error, read in results:
            hide = lambda s: "personal" if s in mine else s
            raw.write(json.dumps({"case": number, "loads": [hide(s) for s in found],
                                  "via": {hide(s): v for s, v in via.items()}, "error": error,
                                  "pages": [p for p in read if p.split("/")[0] not in mine]},
                                 ensure_ascii=False) + "\n")
            if error:
                print(f"case {number}: {error}")
            else:
                table.write(row(number, found, project, mine) + "\n")


if __name__ == "__main__":
    sys.exit(main())
