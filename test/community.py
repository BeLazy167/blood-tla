#!/usr/bin/env python3
"""Compare the CommunityModules that the program holds with TLC's, operator by operator.

    python3 test/community.py --checker "bin/blood-tla" [--only SequencesExt]

community/MODULE.txt holds one expression on each line, for the module MODULE. TLC works out all of them, each in a run of its own
where one fails, and so does the checker, without any folder for modules. What must be equal is what PrintT writes, or the exit status.

How this can fail, written down before the code:
- The program evaluates the definition where TLC runs Java code that gives another answer: FoldSet and FoldFunction apply the operator
  from the other end, AntiFunction and SetToSeq choose another member, IsPrefix and ReplaceAllSubSeqs also take strings.
- Java works out an argument that the definition never looks at, or the other way round, so one of them fails.
- Java refuses an argument with another status than the definition: a wrong class (75) or a wrong argument (255).
- The order of the members: a set that TLC keeps as a rule is gone through in the order of the rule.
- Strings: the text of the modules decides which string TLC meets first, and so the order of strings.
- A test operator that gives no boolean, or an operator that is only a number.
- A module of the user with the same name has to win, and TLC puts its Java code there too.
- The two searches differ, because one of them follows the definition.

An operator without a line in these files is an error, so none is forgotten. "refused" at the start of a line says that the program
has to end with "unsupported" there.
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import HERE, arguments, compare_all, fresh_copy, run, start, tlc_command

CASES = HERE / "community"
MODULES = HERE.parent / "modules"
# These need a file, a process, a picture or real numbers. The program refuses what TLC does in Java there.
WITHOUT = {"CBOR", "CSV", "IOUtils", "Json", "SVG", "HTML", "ShiViz", "GraphViz", "DifferentialEquations"}


def operators(module):
    """The operators that a module defines for others, by its text without comments."""
    text = (MODULES / f"{module}.tla").read_text(errors="replace").replace("\r", "")
    while (short := re.sub(r"\(\*(?:(?!\(\*|\*\)).)*\*\)", "", text, flags=re.S)) != text:
        text = short
    text = re.sub(r"\\\*.*", "", text)
    names = re.findall(r"^ ?([A-Za-z_]\w*)(?:\([^=\n]*(?:\n[^=\n]*)?\)|\[[^=\n]*\])? *==(?!=)", text, re.M)
    return names + [m for m in re.findall(r"^x (\S+) y ==", text, re.M)]


def spec(module, lines, engine):
    tests = "\n".join(f"T{i} == PrintT(<<{i}, {e}>>)" for i, e in enumerate(lines))
    all_ = " /\\ ".join(f"T{i}" for i in range(len(lines)))
    # In the action the operators work on a value of the state, so that the search by machine code meets them too.
    return (f"---- MODULE T ----\nEXTENDS {module}, Integers, Sequences, FiniteSets, TLC\nVARIABLE x\nS123 == {{x, x + 1, x + 2}}\n"
            f"{tests}\nInit == x = 1\nNext == x = 1 /\\ x' = 2 /\\ {all_}\n====\n")


def main():
    p = arguments(__doc__, timeout=60)
    args = p.parse_args()
    start(args)
    modules = sorted(f.stem for f in CASES.glob("*.txt"))
    if args.only:
        modules = [m for m in modules if m in args.only.split(",")]
    cases, missing = [], []
    for m in modules:
        lines = [l for l in (CASES / f"{m}.txt").read_text().splitlines() if l and not l.startswith("\\*")]
        for name in operators(m):
            if not any(re.search(rf"(?<!\w){re.escape(name)}(?!\w)", l) for l in lines):
                missing.append(f"{m}!{name}")
        good = [l for l in lines if not l.startswith(("refused ", "fails "))]
        for i in range(0, len(good), 12):
            cases.append((f"{m}-{i:03}", m, good[i:i + 12], ""))
        for i, l in enumerate(l for l in lines if l.startswith(("refused ", "fails "))):
            word, e = l.split(" ", 1)
            cases.append((f"{m}-{word}-{i:02}", m, [e], word))
    if not args.only:
        missing += [f"module {f.stem}" for f in MODULES.glob("*.tla") if f.stem not in modules and f.stem not in WITHOUT and "Theorems" not in f.stem]

    def shown(a):
        """What was printed, with the lines of one value joined."""
        return re.sub(r"\s+", " ", " ".join(l for l in a.text.splitlines() if l.startswith(("<<", "  ", ">>"))))

    def check(case):
        name, module, lines, word = case
        folder = fresh_copy(CASES, args.out / name)
        (folder / "T.tla").write_text(spec(module, lines, False))
        (folder / "T.cfg").write_text("INIT Init\nNEXT Next\nCHECK_DEADLOCK FALSE\n")
        want = run([c for c in tlc_command(500)], folder, "T.cfg", "T.tla", 60)
        (folder / "tlc.txt").write_text(want.text)
        fail = []
        for engine in ("off", "ic"):
            got = run([*args.command, f"-engine={engine}"], folder, "T.cfg", "T.tla", args.timeout, args.memory_gb)
            (folder / f"output-{engine}.txt").write_text(got.text)
            if word == "refused":
                if not got.refused:
                    fail.append(f"-engine={engine}: exit {got.exit}, should be refused")
                continue
            if word == "fails" and want.exit == 0:
                fail.append("TLC does not fail here")
            if got.refused:
                fail.append(f"-engine={engine}: refused")
            if want.exit != got.exit:
                fail.append(f"-engine={engine}: exit {got.exit}, TLC {want.exit}")
            before = lambda a: re.split(r"^Error: ", a.text, maxsplit=1, flags=re.M)[0]
            lines_of = lambda a: re.sub(r"\s+", " ", " ".join(re.findall(r"^<<.*(?:\n .*)*", before(a), re.M)))
            if lines_of(want) != lines_of(got):
                w, g = lines_of(want).split(" <<"), lines_of(got).split(" <<")
                at = next((i for i in range(max(len(w), len(g))) if w[i:i + 1] != g[i:i + 1]), 0)
                fail.append(f"-engine={engine}: printed {g[at:at + 1]}, TLC {w[at:at + 1]}")
            if word != "refused" and not word and want.exit != 0:
                fail.append(f"TLC fails here: {re.sub(chr(10), ' ', want.text[want.text.find('Error'):][:300])}")
        return {"name": name, "got": f"exit {got.exit}, {len(lines)} expressions", "want": want.line(), "fail": fail, "notes": []}

    if missing:
        print("without a case:", ", ".join(missing))
    return compare_all(cases, check, args) or (1 if missing else 0)


if __name__ == "__main__":
    sys.exit(main())
