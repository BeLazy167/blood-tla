#!/usr/bin/env python3
"""Check that finding shapes changes no answer, and that every value of a state survives its bits.

    python3 test/shapes.py --checker "bin/blood-tla -DTLA-Library=..." [--specs FOLDER --entries 500] [--jobs 4]

For each folder of test/semantics, each of the 25 models, and each spec that fuzz.py left in FOLDER:

same    the output and the exit status with -shapes find are those without it, byte for byte. A run that takes too
        long is cut off in both cases, and is counted apart.
search  the engine searches on these shapes, -engine=i, and its output is that of the search by the evaluator, byte
        for byte. A shape that was too small makes it start again, which the report counts.
values  with -shapes check every value of the first 20,000 states goes into bits and comes out unchanged, and no two
        states have the same bits. The report names the variables of the models whose shape was too small.

In the last two SYMMETRY and PROPERTY are left out of the config, because the checker does not read them yet.
"""
import argparse
import os
import re
import resource
import shlex
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import HERE
from models import models

SECTIONS = ("SPECIFICATION|INIT|NEXT|VIEW|ALIAS|SYMMETRY|POSTCONDITION|CHECK_DEADLOCK|INVARIANTS?|PROPERTY|PROPERTIES|"
            "CONSTRAINTS?|ACTION_CONSTRAINTS?|CONSTANTS?")
STATS = re.compile(rb"^Engine: .*?(\d+) restarts.*\n", re.M)
SUMMARY = re.compile(r"^SHAPES: (\d+) states in and out, (\d+) words, (\d+) times too small$", re.M)


def run(command, folder, config, module, limit, memory):
    def cap():
        resource.setrlimit(resource.RLIMIT_AS, (memory << 30, memory << 30))
    p = subprocess.Popen([*command, "-config", config, module], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, preexec_fn=cap)
    try:
        return p.communicate(timeout=limit)[0], p.returncode
    except subprocess.TimeoutExpired:
        p.kill()
        return p.communicate()[0], None


def without_later_parts(folder, config, base):
    """The spec in a folder of its own, with a config that the checker reads today."""
    copy = Path(tempfile.mkdtemp(dir=base))
    for f in folder.iterdir():
        if f.suffix in (".tla", ".cfg"):
            shutil.copy(f, copy)
    text = re.sub(r"\\\*.*", "", (copy / config).read_text(errors="surrogateescape"))
    text = re.sub(rf"\b(SYMMETRY|PROPERTY|PROPERTIES)\b.*?(?=\b(?:{SECTIONS})\b|\Z)", "", text, flags=re.S)
    (copy / config).write_text(text, errors="surrogateescape")
    return copy


def compare(want, got, what, problems, notes):
    (plain, code), (other, code2) = want, got
    if code is None or code2 is None:
        # What was written before the cut must still agree. The buffer is not flushed, so only the common part counts.
        notes[f"{what}, cut off"] += 1
        n = min(len(plain), len(other))
        if plain[:n] != other[:n]:
            problems.append(f"{what}: other output before it was cut off")
    elif want != got:
        problems.append(f"{what}: other output or status: {code} and {code2}")
    else:
        notes[what] += 1


def check(case, args, base):
    name, folder, config, module = case
    problems, notes = [], Counter()
    copy = without_later_parts(folder, config, base)
    plain = run([*args.command, "-engine=off"], folder, config, module, args.timeout, args.memory_gb)
    compare(plain, run([*args.command, "-shapes", "find"], folder, config, module, args.timeout, args.memory_gb), "same", problems, notes)
    if (copy / config).read_bytes() != re.sub(rb"\\\*.*", b"", (folder / config).read_bytes()):
        plain = run([*args.command, "-engine=off"], copy, config, module, args.timeout, args.memory_gb)
    text, code = run([*args.command, "-engine=i", "-stats"], copy, config, module, args.timeout, args.memory_gb)
    compare(plain, (re.sub(rb"(?m)^Engine: .*\n", b"", text), code), "search", problems, notes)
    if m := STATS.search(text):
        notes["searched by the engine"] += 1
        notes["restarts"] += int(m[1])
        notes["specs with a restart"] += int(m[1]) > 0
    text, code = run([*args.command, "-shapes", "check"], copy, config, module, args.timeout, args.memory_gb)
    text = text.decode(errors="replace")
    small = re.findall(r"^SHAPES: too small: (\w+): (.*?) for ", text, re.M)
    if bad := [l for l in re.findall(r"^SHAPES: .*", text, re.M) if "too small" not in l]:
        problems.append(bad[0][:150])
    if m := SUMMARY.search(text):
        notes["values"] += 1
        notes["states"] += int(m[1])
        notes["wider"] += int(m[3])
    elif code is None:
        notes["no summary, cut off"] += 1
    elif re.search(r"^\d+ states generated", text, re.M) and "Computing initial states" in text:
        problems.append("states were found, but no summary")
    if code is not None and code < 0 or code in (134, 139):
        problems.append(f"crash {code}")
    return name, problems, notes, small


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--checker", required=True)
    p.add_argument("--specs", type=Path, help="a folder with one folder for each spec, such as specs or runs of a run of fuzz.py")
    p.add_argument("--entries", type=int, default=500)
    p.add_argument("--only", help="names, with commas")
    p.add_argument("--sets", default="semantics,models,fuzz")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--timeout", type=int, default=10)
    p.add_argument("--memory-gb", type=int, default=6)
    args = p.parse_args()
    args.command = shlex.split(args.checker)
    args.command[0] = str(Path(args.command[0]).resolve())
    sets = args.sets.split(",")
    cases = []
    if "semantics" in sets:
        cases += [("semantics", (d.name, d, "T.cfg", "T.tla")) for d in sorted((HERE / "semantics").iterdir()) if (d / "T.tla").exists()]
    if "models" in sets:
        cases += [("models", (i, m["folder"], m["config"], m["module"])) for i, m in models().items()]
    if "fuzz" in sets and args.specs:
        found = sorted(d for d in args.specs.iterdir() if (d / "FuzzInput.cfg").exists())
        if not found:
            sys.exit(f"{args.specs} has no folder with a FuzzInput.cfg")
        cases += [("fuzz", (d.name, d, "FuzzInput.cfg", "FuzzInput.tla")) for d in found[:args.entries]]
    if args.only:
        cases = [c for c in cases if c[1][0] in args.only.split(",")]
    totals, failed = {}, 0
    with tempfile.TemporaryDirectory() as base, ThreadPoolExecutor(args.jobs) as pool:
        for (group, _), (name, problems, notes, small) in zip(cases, pool.map(lambda c: check(c[1], args, base), cases)):
            totals.setdefault(group, Counter()).update(notes, specs=1, **{"specs with a wider shape": bool(small)})
            for text in problems:
                print(f"FAIL {group} {name}: {text}")
            if group == "models":
                print(f"{name}: " + ", ".join(f"{k}: {v}" for k, v in notes.items()), flush=True)
            if group == "models" and small:
                print(f"note {name}: too small: " + ", ".join(sorted({f"{v} ({s})" for v, s in small})))
            failed += bool(problems)
    for group, t in totals.items():
        print(f"{group}: " + ", ".join(f"{k}: {v}" for k, v in t.items()))
    print(f"{failed} failed")
    return 1 if failed or not cases else 0


if __name__ == "__main__":
    sys.exit(main())
