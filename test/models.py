#!/usr/bin/env python3
"""Run the benchmark's models and compare each answer with TLC's recorded run.

    python3 test/models.py --checker build/blood-tla --set stage1
"""
import json
import sys
import tomllib

from common import BENCH, arguments, compare_all, fresh_copy, judge, read_answer, read_config, run, start

SOURCES = {"examples": BENCH / ".cache/sources/examples", "tla-ts": BENCH / ".cache/sources/tla-ts", "local": BENCH / "models"}
STAGE1 = ["Deadlock", "DieHard", "Queue", "GameOfLife", "Commit"]


def models():
    found = {m["id"]: m for m in tomllib.loads((BENCH / "models.toml").read_text())["model"]}
    for m in found.values():
        m["folder"] = SOURCES[m["source"]] / m["dir"]
        m["temporal"] = bool(read_config((m["folder"] / m["config"]).read_text()).get("PROPERTY"))
    return found


def recorded():
    """TLC's answers with one worker: the exit status from runs.jsonl and the output from the log of round 1."""
    answers = {}
    with open(BENCH / "results/boat/runs.jsonl") as lines:
        for r in map(json.loads, lines):
            if (r["checker"], r["workers"], r["round"]) == ("tlc", 1, 1):
                log = (BENCH / f"results/boat/logs/tlc/{r['model']}.w1.r1.log").read_text()
                answers[r["model"]] = read_answer(log, r["exit_code"])
    return answers


def main():
    p = arguments(__doc__)
    p.add_argument("--set", choices=["stage1", "safety", "all"], default="stage1",
                   help="stage1: five small models; safety: every model with no temporal property; all: all 25")
    args = p.parse_args()
    start(args)
    known, tlc = models(), recorded()
    chosen = (args.only.split(",") if args.only else STAGE1 if args.set == "stage1"
              else [i for i, m in known.items() if args.set == "all" or not m["temporal"]])
    if unknown := set(chosen) - set(known):
        sys.exit(f"unknown models: {', '.join(sorted(unknown))}")

    def check(name):
        m = known[name]
        folder = fresh_copy(m["folder"], args.out / name)
        got = run(args.command, folder, m["config"], m["module"], args.timeout, args.memory_gb)
        (folder / "output.txt").write_text(got.text)
        return judge(name, tlc[name], got, folder, m["module"], m["config"])

    # Start the longest models first, so that one of them does not run alone at the end.
    chosen.sort(key=lambda name: -(tlc[name].generated or 0))
    return compare_all(chosen, check, args)


if __name__ == "__main__":
    sys.exit(main())
