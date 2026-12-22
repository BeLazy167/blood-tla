#!/usr/bin/env python3
"""Run small specs that each pin down one rule of TLC, and compare with a fresh TLC run.

    python3 test/semantics.py --checker build/blood-tla

Each folder of test/semantics holds T.tla and T.cfg. What Print and PrintT write shows which value a CHOOSE took.
"""
import sys
from pathlib import Path

from common import HERE, arguments, compare_all, fresh_copy, judge, run, start, tlc_command


def main():
    p = arguments(__doc__, timeout=60)
    p.add_argument("--cases", type=Path, default=HERE / "semantics", help="folder with one folder for each case")
    args = p.parse_args()
    start(args)
    cases = sorted(d.name for d in args.cases.iterdir() if d.is_dir())
    if args.only:
        cases = [c for c in cases if c in args.only.split(",")]

    def check(name):
        folder = fresh_copy(args.cases / name, args.out / name)
        want = run(tlc_command(500), folder, "T.cfg", "T.tla", 60)
        (folder / "tlc.txt").write_text(want.text)
        got = run(args.command, folder, "T.cfg", "T.tla", args.timeout, args.memory_gb)
        (folder / "output.txt").write_text(got.text)
        return judge(name, want, got, folder, "T.tla", "T.cfg")

    return compare_all(cases, check, args)


if __name__ == "__main__":
    sys.exit(main())
