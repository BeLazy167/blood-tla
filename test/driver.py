#!/usr/bin/env python3
"""Compare the search by the engine with the search by the evaluator, byte for byte, in each way of running it.

    python3 test/driver.py bin/blood-tla [--specs FOLDER] [--ways f,ftp] [--jobs 4]

FOLDER holds one folder for each spec, with T.tla and T.cfg or FuzzInput.tla and FuzzInput.cfg. The ways are
explained in src/compare.blood. Each way runs as -engine=WAY and as -compare=WAY, which also does every step again
as the old search does it. No TLC is needed: the other checks compare the old search with TLC.
"""
import argparse, collections, functools, re, resource, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# all at once, one after the other, and each part of the contract by itself and with others
WAYS = ["", "1", "r", "f", "f1", "ft", "fp", "fh", "fn", "ftp", "f1tp", "fhtp", "frtp", "fs", "fhtps", "f1htpnrs", "i", "f1itp", "fhin"]
OURS = re.compile(rb"^(?:Engine|Compared): .*\n", re.M)
STATS = re.compile(rb"^Engine: (\d+) states expanded by the evaluator, (\d+) entries checked by it, (\d+) restarts, (\d+) drains, (\d+) helper", re.M)
COMPARED = re.compile(rb"^Compared: (\d+) successors of (\d+) states; (\d+) asks and (\d+) drains inside a source, "
                      rb"(\d+) tests given up, (\d+) known states checked, (\d+) restarts after output", re.M)
# A comparison in all ways has to meet each of these.
CASES = ("compared successors", "expanded states", "asks inside a source", "drains inside a source", "tests given up",
         "known states checked", "restarts after output")


def run(program, folder, arguments, timeout):
    name = "T" if (folder / "T.tla").exists() else "FuzzInput"
    flags = ["-deadlock"] if name == "FuzzInput" else []
    if not any(a.startswith(("-engine", "-compare", "-shapes")) for a in arguments):
        flags.append("-engine=off")         # the search by the evaluator
    limit = lambda: resource.setrlimit(resource.RLIMIT_AS, (8 * 10**9,) * 2)
    try:
        p = subprocess.run([str(program), *arguments, *flags, "-config", f"{name}.cfg", f"{name}.tla"], cwd=folder,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, preexec_fn=limit)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return None, b""


reference = functools.lru_cache(maxsize=None)(run)     # the old search, once for all ways


def compare(program, specs, ways, jobs, timeout=30, old=None, first=False):
    """Returns the differences as (spec, way, text), and the sums of what the runs report. old is the program that
    searches with the evaluator, the same one by default. first stops after the first spec that differs.
    A run that takes too long is no reason to stop, because it would hide the specs behind it."""
    program, old = Path(program).resolve(), Path(old or program).resolve()
    sums = collections.Counter()
    found = []

    def one(folder):
        want = reference(old, folder, (), timeout)
        rows = []
        for way in ways:
            for form in ("-engine", "-compare"):
                arguments = [form + ("=" + way if way else ""), "-stats"]
                # -compare does the work of both searches, and compares.
                code, text = run(program, folder, arguments, timeout * (4 if form == "-compare" else 1))
                rows.append((arguments[0], code, text, want))
        return folder.name, rows

    with ThreadPoolExecutor(jobs) as pool:
        for name, rows in pool.map(one, specs):
            used = False
            for way, code, text, want in rows:
                sums["runs"] += 1
                if m := STATS.search(text):
                    used = True
                    for key, x in zip(("asks", "checks", "restarts", "drains", "helper calls"), m.groups()):
                        sums[key] += int(x)
                if m := COMPARED.search(text):
                    for key, x in zip(CASES, m.groups()):
                        sums[key] += int(x)
                # Without an answer from the old search there is only what -compare found by itself, which ends with 99.
                if want[0] is None and code != 99:
                    sums["no answer in time to compare with"] += 1
                elif (code, OURS.sub(b"", text)) != want:
                    line = next((l for l in text.decode(errors="replace").splitlines() if l.startswith("DIFFERENT")), "")
                    found.append((name, way, line or f"exit {code} and {want[0]}, output {len(text)} and {len(want[1])} bytes"))
            if first and any("exit None" not in f[2] for f in found):
                pool.shutdown(wait=False, cancel_futures=True)
                break
            sums["specs searched by the engine" if used else "specs without a search by the engine"] += 1
    return found, sums


def folders(where):
    return sorted(d for d in Path(where).iterdir() if d.is_dir())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--specs", default=REPO / "test/semantics")
    p.add_argument("--ways", help="comma-separated; all of them without it")
    p.add_argument("--jobs", type=int, default=4)
    args = p.parse_args()
    found, sums = compare(args.program, folders(args.specs), WAYS if args.ways is None else args.ways.split(","), args.jobs)
    for name, way, text in found[:60]:
        print(f"{name:40} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    if args.ways is None and args.specs == p.get_default("specs") and (never := [k for k in CASES if not sums[k]]):
        found.append(never)
        print("never met: " + ", ".join(never))
    idle = not sums["specs searched by the engine"]
    print("nothing was compared" if idle else f"{len(found)} differences")
    return 1 if found or idle else 0


if __name__ == "__main__":
    sys.exit(main())
