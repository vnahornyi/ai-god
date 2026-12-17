#!/usr/bin/env python3
"""Slicing evals for pr-stack: frozen fixtures, subagent run dirs, and grading by script.

  slicing_eval.py build   --repo R --base REF --head REF --out FIXTURE
  slicing_eval.py chain   --fixture F --repo R --chain BASE,SLICE1,...,SLICEn --out MAP
  slicing_eval.py prepare --fixtures F1,F2 --runs CLASS=N[,CLASS=N] --out DIR [--skills DIR]
  slicing_eval.py grade   --fixture F MAP... [--out TABLE.md]

`build` freezes one change: `input/diff.patch`, `input/seams.txt` (`slice seams`), the head version of every changed text file under
`input/files/` and its base version under `input/base/`, `input/hunks.txt` (every file's hunks numbered exactly as `slice hunks` numbers them)
and `units.json` — the unit of grading is one such hunk, a deleted file or a binary file.

`chain` turns a stack someone built (branches bottom first, after the base they start from) into a map
over the fixture's units, by matching each unit's added (or removed) lines with the lines each branch
adds (or removes) to the same path. The chain may sit on another base or carry later edits: a unit
that matches no branch is written as a `# unscored` comment and left out of the scores; one whose
lines several branches add goes to the branch that adds most of them. Use it for
`reference.map` (a split a human made or accepted) and to grade an existing stack without a model.

`prepare` makes one run dir per fixture, class and run, with a copy of the fixture's `input/`, and
prints one JSON line per run — the prompt is the fixture's `task.md`, or `brief.md` next to this script:
{"id", "class", "run_dir", "prompt"}. The orchestrating session spawns one subagent per line with the
model its runtime adapter maps to that class, then grades the `map.txt` each run wrote.

`grade` checks each map is a valid `slice rebuild` map that places every unit exactly once, and scores
it against `reference.map`: pairwise precision (low = changes the reference keeps apart were joined —
an under-sliced stack) and recall (low = changes the reference keeps together were split — an
over-sliced stack), counted over changed
lines (a binary or generated file counts one per unit). The size column counts code lines only. Each pair of scores is also reported per unit (one per hunk,
deleted file or binary file, whatever its size): the `Precision, units` and `Recall, units` columns.
A bridge entry (`<path>=<file>`) owns the share of each unit of that path whose lines its version
already has; the later entry that finishes the path owns the rest. Lines a bridge adds or removes that
no unit has are temporary code, reported as bridge lines. Two anchors are printed with it: everything in one
slice and one slice per file. Exit 1 when a map is invalid.
"""
import argparse
import collections
import importlib.machinery
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.realpath(os.path.join(HERE, "..", ".."))
SLICE_PATH = os.path.join(ROOT, "skills", "pr-stack", "scripts", "slice")


def load_slice():
    loader = importlib.machinery.SourceFileLoader("slice_tool", SLICE_PATH)
    spec = importlib.util.spec_from_loader("slice_tool", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


slice_tool = load_slice()


def git(repo, *args, check=True):
    p = subprocess.run(["git", *args], cwd=repo, capture_output=True)
    if check and p.returncode:
        sys.exit(f"git {' '.join(args)}: {p.stderr.decode(errors='replace').strip()}")
    return p


def text(repo, *args):
    return git(repo, *args).stdout.decode("utf-8", errors="replace")


def changed(repo, base, head):
    """[(status, path)] for base..head, renames as delete + add."""
    rows = []
    for line in text(repo, "diff", "--name-status", "--no-renames", base, head).splitlines():
        status, _, path = line.partition("\t")
        rows.append((status[0], path))
    return rows


def is_binary(repo, base, head, path):
    numstat = text(repo, "diff", "--numstat", base, head, "--", path).split("\t")
    return numstat[0] == "-"


def show_lines(repo, ref, path):
    p = git(repo, "show", f"{ref}:{path}", check=False)
    return p.stdout.decode("utf-8", errors="replace").splitlines(keepends=True) if p.returncode == 0 else []


def norm(lines):
    return [l.strip() for l in lines if l.strip()]


def run_build(a):
    repo, out = a.repo, a.out
    if os.path.exists(out):
        sys.exit(f"{out} exists; pick a new fixture directory")
    os.makedirs(os.path.join(out, "input", "files"))
    base = text(repo, "rev-parse", a.base).strip()
    head = text(repo, "rev-parse", a.head).strip()
    units, listing = [], []
    for status, path in changed(repo, base, head):
        generated = slice_tool.is_generated(path, slice_tool.GENERATED)
        if status == "D" and not is_binary(repo, base, head, path):
            dest = os.path.join(out, "input", "base", path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as f:
                f.write("".join(show_lines(repo, base, path)))
        if status == "D":
            units.append({"id": f"-{path}", "path": path, "kind": "delete", "generated": generated,
                          "lines": len(show_lines(repo, base, path)) or 1})
            listing.append(f"{path}: deleted")
            continue
        if is_binary(repo, base, head, path):
            units.append({"id": path, "path": path, "kind": "binary", "lines": 1})
            listing.append(f"{path}: binary")
            continue
        old, new = show_lines(repo, base, path), show_lines(repo, head, path)
        for where, lines in (("files", new), ("base", old)):
            if lines:
                dest = os.path.join(out, "input", where, path)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                with open(dest, "w", encoding="utf-8") as f:
                    f.write("".join(lines))
        ops = slice_tool.diff_hunks(old, new)
        listing.append(f"{path}: {len(ops)} hunk(s)" + (" (new file)" if status == "A" else ""))
        for k, (_, i1, i2, j1, j2) in enumerate(ops, 1):
            units.append({"id": f"{path}#{k}", "path": path, "hunk": k, "kind": "hunk", "generated": generated,
                          "lines": max(i2 - i1, j2 - j1),
                          "added": norm(new[j1:j2]), "removed": norm(old[i1:i2])})
            listing.append(f"  #{k}  old {i1 + 1}-{i2} → new {j1 + 1}-{j2}")
            listing += ["     -" + l.rstrip("\n")[:110] for l in old[i1:i2][:4]]
            listing += ["     +" + l.rstrip("\n")[:110] for l in new[j1:j2][:4]]
    with open(os.path.join(out, "input", "diff.patch"), "w", encoding="utf-8") as f:
        f.write(text(repo, "diff", "--no-renames", "--irreversible-delete", base, head))
    with open(os.path.join(out, "input", "seams.txt"), "w", encoding="utf-8") as f:
        f.write(subprocess.run([sys.executable, SLICE_PATH, "seams", "--base", base, "--source", head], cwd=repo,
                               capture_output=True, text=True, check=True).stdout)
    with open(os.path.join(out, "input", "stat.txt"), "w", encoding="utf-8") as f:
        f.write(text(repo, "diff", "--no-renames", "--stat=200", base, head))
    with open(os.path.join(out, "input", "hunks.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(listing) + "\n")
    with open(os.path.join(out, "units.json"), "w", encoding="utf-8") as f:
        json.dump({"base": base, "head": head, "units": units}, f, indent=1)
    print(f"{out}: {len(units)} units in {len({u['path'] for u in units})} files")


def chain_sets(repo, below, ref):
    """Per path: lines the commit range adds and removes, binary/deleted paths it touches."""
    added, removed = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    path = None
    for line in text(repo, "diff", "-U0", "--no-renames", below, ref).splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else path
        elif line.startswith("--- "):
            path = line[6:] if line.startswith("--- a/") else None
        elif line.startswith("+") and path:
            if line[1:].strip():
                added[path][line[1:].strip()] += 1
        elif line.startswith("-") and path:
            if line[1:].strip():
                removed[path][line[1:].strip()] += 1
    touched = {p for _, p in changed(repo, below, ref)}
    deleted = {p for s, p in changed(repo, below, ref) if s == "D"}
    return added, removed, touched, deleted


def run_chain(a):
    units = json.load(open(os.path.join(a.fixture, "units.json")))["units"]
    refs = a.chain.split(",")
    layers = [chain_sets(a.repo, refs[i - 1], refs[i]) for i in range(1, len(refs))]
    owner, unscored = {}, []
    for u in units:
        best, score = None, 0
        for n, (added, removed, touched, deleted) in enumerate(layers, 1):
            if u["kind"] == "delete":
                s = 1 if u["path"] in deleted else 0
            elif u["kind"] == "binary":
                s = 1 if u["path"] in touched else 0
            else:
                lines = u["added"] or u["removed"]
                pool = added[u["path"]] if u["added"] else removed[u["path"]]
                s = sum(1 for l in lines if pool[l]) / max(len(lines), 1)
            if s > score:
                best, score = n, s
        if best is None:
            unscored.append(u["id"])
        else:
            owner[u["id"]] = best
    names = [re.sub(r"[^a-z0-9-]+", "-", r.split("/")[-1].lower()).strip("-") or "slice" for r in refs[1:]]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(f"# chain: {a.chain}\n")
        for n, name in enumerate(names, 1):
            f.write(f"{n}|{name}|{name}\n")
            f.write("".join(entry_lines([u for u in units if owner.get(u["id"]) == n])))
        for uid in unscored:
            f.write(f"# unscored: {uid}\n")
    print(f"{a.out}: {len(owner)} units matched to {len(names)} slices, {len(unscored)} unscored")


def entry_lines(units):
    by_path = collections.OrderedDict()
    for u in units:
        by_path.setdefault(u["path"], []).append(u)
    for path, us in by_path.items():
        if us[0]["kind"] == "delete":
            yield f"-{path}\n"
        elif us[0]["kind"] == "binary":
            yield f"{path}\n"
        else:
            yield f"{path}#{','.join(str(u['hunk']) for u in us)}\n"


def unscored_in(map_path):
    return {l.split(":", 1)[1].strip() for l in open(map_path, encoding="utf-8") if l.startswith("# unscored:")}


def counts(old, new):
    """Lines new adds to old and lines it removes, stripped, by multiplicity."""
    added, removed = collections.Counter(), collections.Counter()
    for _, i1, i2, j1, j2 in slice_tool.diff_hunks(old, new):
        added.update(norm(new[j1:j2]))
        removed.update(norm(old[i1:i2]))
    return added, removed


def read_lines(path):
    return open(path, encoding="utf-8", errors="replace").read().splitlines(keepends=True) if os.path.exists(path) else []


def assign(map_path, units, base_dir=None):
    """Unit id -> {slice: share}, bridge lines per slice, and the map's errors. Units a `chain` map lists as
    unscored are skipped."""
    if not os.path.exists(map_path):
        return {}, {}, ["no map written"]
    skip = unscored_in(map_path)
    units = [u for u in units if u["id"] not in skip]
    try:
        slices, errors = slice_tool.read_map(map_path)
    except slice_tool.Fail as e:
        return {}, {}, [str(e)]
    by_path = collections.defaultdict(list)
    for u in units:
        by_path[u["path"]].append(u)
    owner = collections.defaultdict(collections.Counter)
    got = collections.Counter()
    bridges, bridged = collections.Counter(), set()

    def take(u, n, share):
        share = min(share, 1 - got[u["id"]])
        if share > 1e-9:
            owner[u["id"]][n] += share
            got[u["id"]] += share

    for s in slices:
        n = s["n"]
        for deleted, path, hunks, bridge in s["paths"]:
            if path not in by_path and not bridge and path not in bridged:
                errors.append(f"slice {n}: {path} is not part of the change")
                continue
            if bridge:
                bridged.add(path)
                base = read_lines(os.path.join(base_dir, path)) if base_dir else []
                added, removed = counts(base, read_lines(bridge))
                known_added, known_removed = collections.Counter(), collections.Counter()
                for u in by_path.get(path, []):
                    if u["kind"] != "hunk":
                        continue
                    known_added.update(u["added"]); known_removed.update(u["removed"])
                    lines, pool = (u["added"], added) if u["added"] else (u["removed"], removed)
                    take(u, n, sum(1 for l in lines if pool[l]) / max(len(lines), 1))
                bridges[n] += sum((added - known_added).values()) + sum((removed - known_removed).values())
                continue
            for u in by_path.get(path, []):
                if (u["kind"] == "delete") != deleted:
                    continue
                if hunks is not None and u.get("hunk") not in hunks:
                    continue
                if hunks is not None and got[u["id"]] > 1e-9:
                    errors.append(f"{u['id']}: in slice {max(owner[u['id']], key=owner[u['id']].get)} and {n}")
                    continue
                take(u, n, 1.0)  # a later plain path takes what no earlier entry took, as in `slice rebuild`
    missing = [u["id"] for u in units if got[u["id"]] < 1 - 1e-6]
    if missing:
        errors.append(f"{len(missing)} unit(s) in no slice, e.g. {', '.join(missing[:5])}")
    return dict(owner), dict(bridges), errors


def weight(u):
    """Changed lines; a binary or generated file (snapshot, catalogue, lockfile) weighs one per unit."""
    return 1 if u["kind"] == "binary" or u.get("generated") else u["lines"]


def unit_weight(u):
    """One per unit: a decision of the change, whatever its size. Read beside the line score, not instead of it."""
    return 1


def pairs(counter):
    return sum(n * (n - 1) / 2 for n in counter.values())


def score(owner, ref, units, weigh=weight):
    cells, run_sizes, ref_sizes = collections.Counter(), collections.Counter(), collections.Counter()
    for u in units:
        if u["id"] not in ref or u["id"] not in owner:
            continue
        w = weigh(u)
        for a, sa in owner[u["id"]].items():
            run_sizes[a] += w * sa
            for b, sb in ref[u["id"]].items():
                cells[(a, b)] += w * sa * sb
        for b, sb in ref[u["id"]].items():
            ref_sizes[b] += w * sb
    both = pairs(cells)
    precision = both / pairs(run_sizes) if pairs(run_sizes) else 1.0
    recall = both / pairs(ref_sizes) if pairs(ref_sizes) else 1.0
    return precision, recall


def sizes(owner, units):
    code = collections.Counter()
    for u in units:
        if u["id"] in owner and u["kind"] != "binary" and not u.get("generated"):
            for n, share in owner[u["id"]].items():
                code[n] += u["lines"] * share
    return code


def run_grade(a):
    units = json.load(open(os.path.join(a.fixture, "units.json")))["units"]
    base_dir = os.path.join(a.fixture, "input", "base")
    ref, _, ref_errors = assign(os.path.join(a.fixture, "reference.map"), units, base_dir)
    if ref_errors:
        sys.exit("reference.map: " + "; ".join(ref_errors))
    ref_sizes = sizes(ref, units)
    rows = ["| Map | Valid | Slices | Largest slice, lines | Bridge lines | Precision | Recall | Precision, units | Recall, units |",
            "|---|---|---|---|---|---|---|---|---|"]
    one = {u["id"]: {1: 1.0} for u in units}
    files = {u["id"]: {i: 1.0} for i, p in enumerate(sorted({u["path"] for u in units}), 1) for u in units
             if u["path"] == p}

    def count(owner):
        return len({n for shares in owner.values() for n in shares})
    for label, owner in (("anchor: one slice", one), ("anchor: one slice per file", files), ("reference", ref)):
        p, r = score(owner, ref, units)
        pu, ru = score(owner, ref, units, unit_weight)
        s = sizes(owner, units)
        rows.append(f"| {label} | ✓ | {count(owner)} | {max(s.values()):.0f} | 0 | {p:.2f} | {r:.2f} | {pu:.2f} | {ru:.2f} |")
    failed = False
    for m in a.maps:
        owner, bridges, errors = assign(m, units, base_dir)
        p, r = score(owner, ref, units)
        pu, ru = score(owner, ref, units, unit_weight)
        s = sizes(owner, units)
        valid = "✓" if not errors else "✗ " + "; ".join(errors)[:300]
        failed |= bool(errors)
        pr = f"{p:.2f} | {r:.2f} | {pu:.2f} | {ru:.2f}" if owner else "— | — | — | —"
        rows.append(f"| {m} | {valid} | {count(owner)} | {max(s.values()) if s else 0:.0f} | "
                    f"{sum(bridges.values())} | {pr} |")
    table = "\n".join(rows) + "\n"
    print(f"Fixture {a.fixture}: {len(units)} units, {len(ref)} scored against the reference "
          f"(largest reference slice {max(ref_sizes.values()):.0f} lines)\n")
    print(table)
    if a.out:
        with open(a.out, "a", encoding="utf-8") as f:
            f.write(f"\n### {os.path.basename(os.path.normpath(a.fixture))}\n\n{table}")
    return 1 if failed else 0


def run_prepare(a):
    skills = os.path.realpath(a.skills)
    runs = []
    for spec in a.runs.split(","):
        cls, _, n = spec.partition("=")
        runs.append((cls.strip(), int(n or 1)))
    for fixture in a.fixtures.split(","):
        fixture = os.path.realpath(fixture)
        name = os.path.basename(fixture)
        own = os.path.join(fixture, "task.md")
        brief = open(own if os.path.exists(own) else os.path.join(HERE, "brief.md"), encoding="utf-8").read()
        for cls, n in runs:
            for i in range(1, n + 1):
                run_dir = os.path.join(os.path.realpath(a.out), name, f"{cls}-{i}")
                if os.path.exists(run_dir):
                    sys.exit(f"{run_dir} exists; pick a new --out")
                os.makedirs(run_dir)
                shutil.copytree(os.path.join(fixture, "input"), os.path.join(run_dir, "input"))
                prompt = brief.replace("{run_dir}", run_dir).replace("{skills}", skills)
                print(json.dumps({"id": f"{name}/{cls}-{i}", "class": cls, "run_dir": run_dir,
                                  "map": os.path.join(run_dir, "map.txt"), "prompt": prompt}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--repo", required=True)
    b.add_argument("--base", required=True)
    b.add_argument("--head", required=True)
    b.add_argument("--out", required=True)
    c = sub.add_parser("chain")
    c.add_argument("--fixture", required=True)
    c.add_argument("--repo", required=True)
    c.add_argument("--chain", required=True)
    c.add_argument("--out", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--fixtures", required=True)
    p.add_argument("--runs", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--skills", default=os.path.join(ROOT, "skills"))
    g = sub.add_parser("grade")
    g.add_argument("--fixture", required=True)
    g.add_argument("--out")
    g.add_argument("maps", nargs="+")
    a = ap.parse_args()
    return {"build": run_build, "chain": run_chain, "prepare": run_prepare, "grade": run_grade}[a.cmd](a) or 0


if __name__ == "__main__":
    sys.exit(main())
