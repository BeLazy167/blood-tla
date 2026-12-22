#!/usr/bin/env python3
"""Prove that the checks catch a wrong checker: break a correct one in one way at a time.

    python3 test/faults.py --checker "path/to/everystate"

Every fault must make its check exit with 1 and name the change. The same checker without a fault must
pass, so that a check that always fails proves nothing. --fuzz adds the fuzz check, which takes minutes.
"""
import json
import os
import queue
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from itertools import chain

from common import HERE, arguments, start

# check, model or case, fault, what the report must say
CASES = [
    ("models", "DiningPhilosophers", "none", None),
    ("models", "DieHard", "none", None),
    ("models", "Deadlock", "none", None),
    ("models", "ReplicatedLogLive", "none", None),
    ("models", "DiningPhilosophers", "generated", "generated 175, TLC 174"),
    ("models", "DiningPhilosophers", "distinct", "distinct 57, TLC 58"),
    ("models", "DiningPhilosophers", "queue", "queue 1, TLC 0"),
    ("models", "DiningPhilosophers", "depth", "depth 7, TLC 6"),
    ("models", "DieHard", "distinct", "distinct 13, TLC 14"),
    ("models", "DiningPhilosophers", "no-counts", "distinct None, TLC 58"),
    ("models", "DiningPhilosophers", "false-violation", "verdict invariant, TLC ok"),
    ("models", "DiningPhilosophers", "no-verdict", "verdict none, TLC ok"),
    ("models", "DiningPhilosophers", "exit-1", "exit 1, TLC 0"),
    ("models", "DiningPhilosophers", "crash", "exit 139, TLC 0"),
    ("models", "DiningPhilosophers", "empty", "verdict none, TLC ok"),
    ("models", "DiningPhilosophers", "refuse", "refused with status 75"),
    ("models", "DiningPhilosophers", "hang", "stopped at the time limit"),
    ("models", "DieHard", "missed-violation", "verdict ok, TLC invariant"),
    ("models", "Deadlock", "missed-violation", "verdict ok, TLC deadlock"),
    ("models", "ReplicatedLogLive", "missed-violation", "verdict ok, TLC property"),
    ("models", "DieHard", "wrong-kind", "verdict deadlock, TLC invariant"),
    ("models", "DieHard", "wrong-name", "does not show the violation"),
    ("models", "DieHard", "exit-0", "exit 0, TLC 12"),
    ("models", "Deadlock", "exit-12", "exit 12, TLC 11"),
    ("models", "DieHard", "drop-state", "trace 6 states, TLC 7"),
    ("models", "DieHard", "drop-last", "trace 6 states, TLC 7"),
    ("models", "DieHard", "no-trace", "no trace printed"),
    ("models", "DieHard", "swap-states", "is not a successor of state"),
    ("models", "DieHard", "change-first", "state 1 is not an initial state"),
    ("models", "DieHard", "change-value", "is not a successor of state"),
    ("models", "DieHard", "harmless-end", "does not show the violation"),
    ("models", "DieHard", "same-number", "numbers its states"),
    ("models", "DieHard", "no-small", "states of big, TLC"),
    ("models", "Deadlock", "drop-last", "does not show the violation"),
    ("models", "ReplicatedLogLive", "drop-state", "trace is not real"),
    ("models", "ReplicatedLogLive", "wrong-loop", "the loop does not close"),
    ("models", "ReplicatedLogLive", "no-loop", "without its loop"),
    ("models", "ReplicatedLogLive", "one-name-less", "but the loop violates AllExtending, InSync"),
    ("semantics", "choose", "none", None),
    ("semantics", "choose", "printed", "printed"),
    ("semantics", "prints_number", "none", None),
    ("semantics", "prints_number", "printed-99", "printed ['99'], TLC ['42']"),
    ("semantics", "prints_number", "printed-nothing", "printed [], TLC ['42']"),
    ("semantics", "invariant_second", "later-name", "names Three, TLC Two"),
    ("semantics", "instance_refinement_broken", "wrong-place", "names line 7,"),
    ("semantics", "forbidden_state", "none", None),
    ("semantics", "forbidden_state", "forbidden-state", "state 2 is outside the constraint"),
    ("semantics", "forbidden_step", "none", None),
    ("semantics", "forbidden_step", "forbidden-state", "state 2 is not a successor of state 1"),
    ("semantics", "forbidden_deadlock", "none", None),
    ("semantics", "forbidden_deadlock", "forbidden-state", "state 2 is outside the constraint"),
    ("semantics", "action_property", "go-round", "trace 9 states, TLC 5"),
    ("semantics", "invariant_error", "drop-last", "trace 2 states, TLC 3"),
    ("semantics", "box_diamond_box_broken", "none", None),
    ("semantics", "box_diamond_box_broken", "loop-as-stutter", "not a behaviour of Spec"),
    ("semantics", "deep_wrong_argument", "none", None),
    ("semantics", "deep_wrong_argument", "swap-states", "TLC cannot evaluate the trace"),
    ("semantics", "outside_domain", "change-first", "state 1 is not an initial state"),
    ("semantics", "view_dup", "distinct", "distinct 1, TLC 2"),
    ("semantics", "int_overflow", "exit-75", "exit 75, TLC 255"),
    ("semantics", "stutter", "missed-violation", "verdict ok, TLC property"),
    ("variants", "Queue", "none", None),
    ("variants", "Queue", "distinct", "distinct 944, TLC 945"),
    ("variants", "DieHard", "change-value", "is not a successor of state"),
    ("models", "Queue", "published-queue", None),
    ("variants", "Queue", "published-queue", "distinct 44044, TLC 945"),
]
FUZZ = [
    ("fuzz", "base", "none", None),
    ("fuzz", "base", "distinct", "wrong: distinct"),
    ("fuzz", "base", "missed-violation", "wrong: verdict ok, TLC invariant"),
    ("fuzz", "base", "refuse", "refused"),
    ("fuzz", "base", "crash-on-error", "crash: exit 139, TLC 75"),
    ("fuzz", "base", "hang-on-error", "timeout: stopped at the time limit"),
    ("fuzz", "base", "exit-255-for-75", "wrong: exit 255, TLC 75"),
    ("fuzz", "base", "exit-13-for-12", "wrong: exit 13, TLC 12"),
    ("fuzz", "base", "initial-value", "wrong: trace is not real"),
    ("fuzz", "base", "initial-twice", "wrong: trace 2 states, TLC 1"),
    ("fuzz", "base", "depth-0-as-1", "wrong: depth 1, TLC 0"),
]
# Cases that only a fault needs: {name: (module body, config)}. The checker without a fault must agree on them too.
# In the last three, 5 and 1 lead to the same end, but TLC never goes on from 5 or never takes the step to it.
FORBIDDEN = """VARIABLE x
Init == x = 0
Next == \\/ x = 0 /\\ x' \\in {1, 5}
        \\/ x \\in {1, 5} /\\ x' = 2
Stuck == x = 0 /\\ x' \\in {1, 5}
Low == x # 5
Step == x' # 5
Inv == x # 2"""
SPECS = {
    "prints_number": ("VARIABLE x\nInit == x = 0\nNext == x = 0 /\\ PrintT(42) /\\ x' = 1",
                      "INIT Init\nNEXT Next\nCHECK_DEADLOCK FALSE"),
    "forbidden_state": (FORBIDDEN, "INIT Init\nNEXT Next\nCONSTRAINT Low\nINVARIANT Inv"),
    "forbidden_step": (FORBIDDEN, "INIT Init\nNEXT Next\nACTION_CONSTRAINT Step\nINVARIANT Inv"),
    "forbidden_deadlock": (FORBIDDEN, "INIT Init\nNEXT Stuck\nCONSTRAINT Low"),
}


def main():
    p = arguments(__doc__)
    p.add_argument("--fuzz", action="store_true", help="also break the checker under FuzzTLA")
    args = p.parse_args()
    start(args)
    began = time.time()
    for name, (body, config) in SPECS.items():
        folder = args.out / "cases" / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "T.tla").write_text(f"---- MODULE T ----\nEXTENDS Integers, TLC\n{body}\n====\n")
        (folder / "T.cfg").write_text(config + "\n")
    cpus = queue.SimpleQueue()
    for c in sorted(os.sched_getaffinity(0)):
        cpus.put(c)

    def check(case):
        script, name, fault, expected = case
        cpu = cpus.get()
        try:
            out = args.out / (f"{script}-{name}-{fault}" + (f"-{began:.0f}" if script == "fuzz" and fault == "none" else ""))
            report = out / "report.json"
            report.unlink(missing_ok=True)      # an old report must not stand in for this run
            command = [sys.executable, HERE / f"{script}.py", "--out", out, "--jobs", "1",
                       "--checker", f"{sys.executable} {HERE / 'fault.py'} {fault} {args.checker}"]
            command += ["--timeout", "10", *(["--stage", name, "--entries", "40"] if script == "fuzz" else ["--only", name])]
            if script == "fuzz" and fault != "none":
                command += ["--specs", args.out / f"fuzz-{name}-none-{began:.0f}" / "specs"]
            command += ["--cases", args.out / "cases"] if name in SPECS else []
            r = subprocess.run(command, capture_output=True, text=True, preexec_fn=lambda: os.sched_setaffinity(0, {cpu}))
        finally:
            cpus.put(cpu)
        said = [t for row in json.loads(report.read_text())["rows"] for t in row["fail"]] if report.exists() else []
        # A fuzz fault fits only some of the specs. Everywhere else it must change every run.
        unchanged = [(f.parent / "fault-not-applied").exists() for f in out.glob("**/output.txt")]
        if all(unchanged) if script == "fuzz" else any(unchanged):
            problem = "the fault changed nothing, so this proves nothing"
        elif not report.exists():
            problem = f"no report, exit {r.returncode}: {r.stderr[-300:]}"
        elif expected is None:
            problem = None if r.returncode == 0 else f"exit {r.returncode}: {said or r.stderr[-300:]}"
        elif r.returncode != 1 or not any(expected in text for text in said):
            problem = f"expected {expected!r}, got exit {r.returncode}: {said or r.stderr[-300:]}"
        else:
            problem = None
        return case, said, problem

    missed, rows = 0, []
    # The first fuzz run writes the specs that the others use, so it runs alone and always.
    fuzz = FUZZ if args.fuzz else []
    cases = fuzz[:1] + [c for c in CASES + fuzz[1:] if not args.only or c[2] in args.only.split(",")]
    with ThreadPoolExecutor(args.jobs) as pool:
        for (script, name, fault, expected), said, problem in chain(map(check, cases[:1]), pool.map(check, cases[1:])):
            missed += bool(problem)
            state = "MISSED" if problem else "passes" if expected is None else "caught"
            print(f"{state}  {script:9} {name:20} {fault:17} {problem or '; '.join(said)[:150]}", flush=True)
            rows.append({"check": script, "case": name, "fault": fault, "state": state, "said": said, "problem": problem})
    broken = sum(1 for c in cases if c[3])
    print(f"{broken} faults and {len(cases) - broken} runs without a difference to find: {missed} not as expected, "
          f"{time.time() - began:.0f} s")
    (args.out / "report.json").write_text(json.dumps({"checker": args.checker, "rows": rows}, indent=1))
    print(f"report: {args.out / 'report.json'}")
    return 1 if missed or not cases else 0


if __name__ == "__main__":
    sys.exit(main())
