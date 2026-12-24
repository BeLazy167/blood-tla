#!/usr/bin/env python3
"""Check that the program does the same work each time that it gets the same spec.

    python3 test/repeat.py bin/blood-tla [--jobs 4] [--runs 2] [--models]

Each spec of test/semantics runs a few times with -stats, or with --models each of the benchmark's 25 models. Everything that the
program says has to be the same, times apart: the numbers of operations, bytes, spills and places that ask as well. When the code
for one spec changes from run to run, a mistake in it may show in one run and not in the next.
"""
import argparse, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import driver

TIME = re.compile(rb"[0-9.]+ us\b")


def said(program, folder, config, module, more):
    try:
        p = subprocess.run([program, "-stats", *more, "-config", config, module], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        return p.returncode, TIME.sub(b"T us", p.stdout)
    except subprocess.TimeoutExpired:
        return None, b""


def compare(program, cases, jobs, runs=2):
    """The cases that differ between two runs, as lines, and how many had numbers of the engine. A case is (name, folder, config, module)."""
    program = str(Path(program).resolve())
    library = os.environ.get("TLABENCH")
    more = [f"-DTLA-Library={library}/.tools/tlc/tla-library"] if library else []

    def one(case):
        name, folder, config, module = case
        texts = [said(program, folder, config, module, more) for _ in range(runs)]
        first = next((t for t in texts if t != texts[0]), None)
        if first is None:
            return None, b"operations," in texts[0][1]
        a, b = (t[1].decode(errors="replace").splitlines() for t in (texts[0], first))
        line = next(((x, y) for x, y in zip(a, b) if x != y), (len(a), len(b)))
        return f"{name}: {str(line[0])[:150]} | {str(line[1])[:150]}", True

    with ThreadPoolExecutor(jobs) as pool:
        rows = list(pool.map(one, cases))
    return [line for line, _ in rows if line], sum(counted for _, counted in rows)


def specs():
    return [(d.name, d, "T.cfg", "T.tla") for d in driver.folders(driver.REPO / "test/semantics") if (d / "T.cfg").exists()]


def models():
    import models as benchmark
    return [(name, m["folder"], m["config"], m["module"]) for name, m in benchmark.models().items()]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--runs", type=int, default=2)
    p.add_argument("--models", action="store_true")
    args = p.parse_args()
    cases = models() if args.models else specs()
    wrong, counted = compare(args.program, cases, args.jobs, args.runs)
    print("\n".join(wrong[:40]))
    print(f"{len(wrong)} of {len(cases)} differ from run to run; {counted} went through the engine")
    return 1 if wrong or not counted else 0


if __name__ == "__main__":
    sys.exit(main())
