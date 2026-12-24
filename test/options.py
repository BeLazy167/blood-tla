#!/usr/bin/env python3
"""Compare the command line with TLC's: the same options, TLC and the checker, side by side.

    python3 test/options.py --checker bin/blood-tla

How this can fail, written down before the code:
- An option of TLC is not known, takes no word after it or one too many, so that the module's name is read as its value.
- A wrong number is accepted, or a right one refused: 0, -1, +2, a number over 32 bits, " auto " and AUTO.
- An option that changes the answer is accepted without a word: -simulate, -lncheck off, -terse with a set that is printed.
- The line about the workers looks like something the specification prints.
- A module is taken from another folder than TLC takes it from: the folder it was started in, the spec's, the library's, the jar.
- The config beside a spec with a whole path is not found.
- Arguments for the Java virtual machine and the name of the class are read as options or as a module.

Each case is a list of arguments. ok: the answers must be equal. exit: only the status. refused: status 75, "unsupported" and the name of the option.
"""
import re
import subprocess
import sys
from pathlib import Path

from common import BENCH, arguments, compare_all, differences, read_answer, start, tlc_command

SPEC = "---- MODULE S ----\nEXTENDS M, Naturals, TLC\nVARIABLE x\nInit == x = V /\\ PrintT(<<\"V\", V, 1..2>>)\nNext == x < 5 /\\ x' = x + 1\nSmall == x < 4\n====\n"
SETS = SPEC.replace("1..2", "SUBSET {1, 2}")
HOME = "---- MODULE S ----\nEXTENDS {m}, TLC\nVARIABLE x\nInit == x = 0 /\\ PrintT({e})\nNext == UNCHANGED x\n====\n"
CFG = "INIT Init\nNEXT Next\nCHECK_DEADLOCK FALSE\n"
VALUE = "---- MODULE M ----\nV == {}\n====\n"
OTHER = VALUE.replace(" M ", " N ")
OWN = "---- MODULE {} ----\n{}\n====\n"


def home(module, shown, more=""):
    return HOME.replace("{m}", module).replace("{e}", shown).replace("VARIABLE", more + "VARIABLE")


# name: (what, arguments, files besides S.tla, S.cfg and M.tla). "@" is the folder of the case.
CASES = {f"accepts {' '.join(a)}": ("ok", a + ["S.tla"], {}) for a in (
    ["-workers", "auto"], ["-workers", "4"], ["-workers", "+2"], ["-workers", " AUTO "], ["-fp", "0"], ["-fp", "130"], ["-lncheck", "final"],
    ["-lncheck", "FINAL"], ["-lncheck", "default"], ["-metadir", "m"], ["-cleanup"], ["-gzip"], ["-nowarning"], ["-checkpoint", "0"], ["-fpmem", ".5"],
    ["-fpmem", "0.25"], ["-fpbits", "1"], ["-seed", "-9223372036854775808"], ["-aril", "3"], ["-modelcheck"], ["-noTE"], ["-noGenerateSpecTE"],
    ["-noTEBin"], ["-maxSetSize", "2000000"], ["-deadlock"], ["-config", "S.cfg"], ["-config", "S"], ["-terse"])}
CASES |= {f"refuses {' '.join(a) or 'nothing'}": ("ok", a, {}) for a in (
    ["-workers", "0", "S"], ["-workers", "-1", "S"], ["-workers", "four", "S"], ["-workers", " 4", "S"], ["-workers", "2147483648", "S"], ["S", "-workers"],
    ["-workers", "", "S"], ["-fp", "131", "S"], ["-fp", "-1", "S"], ["-fp", "x", "S"], ["S", "-fp"], ["-fpbits", "31", "S"], ["-fpmem", "-1", "S"],
    ["-fpmem", "x", "S"], ["-checkpoint", "-1", "S"], ["-checkpoint", "40000", "S"], ["-maxSetSize", "0", "S"], ["-seed", "x", "S"], ["S", "-metadir"],
    ["S", "-lncheck"], ["S", "-config"], ["-nosuch", "S"], ["S", "M"], ["-config", "none.cfg", "S"], [])}
CASES |= {f"unsupported {' '.join(a)}": ("refused", a + ["S"], {}) for a in (
    ["-simulate"], ["-simulate", "num=1"], ["-generate"], ["-depth", "3"], ["-dfid", "3"], ["-recover", "m"], ["-continue"], ["-generateSpecTE"], ["-difftrace"],
    ["-view"], ["-debug"], ["-debugger"], ["-coverage", "1"], ["-inv", "TRUE"], ["-invlevel", "3"], ["-userFile", "u"], ["-suppressMessages", "2110"],
    ["-messagesAsErrors", "2110"], ["-teSpecOutDir", "t"], ["-loadTrace", "tlc", "t"], ["-dumpTrace", "tlc", "t"], ["-postCondition", "M!V"],
    ["-lncheck", "off"], ["-maxSetSize", "100"], ["-dump", "states"], ["-dump", "dot", "g"], ["-dump", "dot,colorize,actionlabels", "g"], ["-dump", "dot,actionlabels", "${metadir}/g"])}
CASES |= {
    "terse with a set": ("refused", ["-terse", "S"], {"S.tla": SETS}),
    "a violation": ("ok", ["-workers", "auto", "-config", "bad.cfg", "S.tla"], {"bad.cfg": CFG + "INVARIANT Small\n"}),
    "folder: started in goes first": ("ok", ["d/S.tla"], {"d/S.tla": SPEC, "d/S.cfg": CFG, "d/M.tla": VALUE.format(3)}),
    "folder: beside the spec": ("ok", ["d/S"], {"d/S.tla": SPEC.replace(" M,", " N,"), "d/S.cfg": CFG, "d/N.tla": OTHER.format(4)}),
    "folder: the checked module itself": ("ok", ["d/S"], {"d/S.tla": SPEC.replace("x < 5", "x < 9"), "d/S.cfg": CFG}),
    "folder: library": ("ok", ["-DTLA-Library=@/lib", "S"], {"S.tla": SPEC.replace(" M,", " N,"), "lib/N.tla": OTHER.format(2)}),
    "folder: started in before library": ("ok", ["-DTLA-Library=@/lib", "S"], {"lib/M.tla": VALUE.format(2)}),
    "folder: the checked module in the library": ("ok", ["-DTLA-Library=@/lib", "-config", "S.cfg", "R"], {"lib/R.tla": SPEC.replace("MODULE S", "MODULE R")}),
    "folder: whole path": ("ok", ["-config", "O.cfg", "@/d/S.tla"], {"d/S.tla": SPEC, "d/O.cfg": CFG + "INVARIANT Small\n", "d/M.tla": VALUE.format(3)}),
    "config beside the spec": ("ok", ["-config", "O.cfg", "d/S.tla"], {"d/S.tla": SPEC, "d/O.cfg": CFG, "d/M.tla": VALUE.format(3)}),
    # The program's own copy of a module comes after all folders, and TLC's Java code goes by the name.
    "module: own in the folder": ("ok", ["S"], {"S.tla": home("Folds", "Mine"), "Folds.tla": OWN.format("Folds", "Mine == 7")}),
    "module: own in the library": ("ok", ["-DTLA-Library=@/lib", "S"], {"S.tla": home("Folds", "Mine"), "lib/Folds.tla": OWN.format("Folds", "Mine == 8")}),
    "module: own with a name of Java": ("ok", ["S"], {"S.tla": home("Functions", "IsInjective(<<1, 1>>)"), "Functions.tla": OWN.format("Functions", "IsInjective(f) == 5")}),
    "module: own with other arguments": ("ok", ["S"], {"S.tla": home("Functions", "IsInjective(<<1, 1>>, 2)"),
                                                       "Functions.tla": OWN.format("Functions", "IsInjective(f, g) == 5")}),
    "module: in the main file": ("ok", ["S"], {"S.tla": home("Folds", "1") + OWN.format("Folds", "Mine == 9")}),
    "module: INSTANCE": ("ok", ["S"], {"S.tla": home("FiniteSets", "F!FoldSet(LAMBDA a, b: <<a, b>>, 0, {1, 2})", "F == INSTANCE FiniteSetsExt\n")}),
    "module: replaced by the config": ("ok", ["S"], {"S.tla": home("FiniteSetsExt", "<<SumSet({1, 2}), FoldSet(LAMBDA a, b: a, 0, {1, 2})>>",
                                                                   "Other(op(_, _), b, s) == 99\n"), "S.cfg": CFG + "CONSTANT FoldSet <- Other\n"}),
    "module: replaced in its module": ("ok", ["S"], {"S.tla": home("FiniteSetsExt", "<<SumSet({1, 2}), FoldSet(LAMBDA a, b: a, 0, {1, 2})>>",
                                                                    "Other(op(_, _), b, s) == 99\n"), "S.cfg": CFG + "CONSTANT FoldSet <- [FiniteSetsExt] Other\n"}),
    "module: in the main file and in TLC": ("ok", ["S"], {"S.tla": home("Folds", "Mine") + OWN.format("Folds", "Mine == 9")}),
    "module: a constant operator": ("ok", ["S"], {"S.tla": home("SequencesExt", "<<Q, SetToSeq({3, 1})>>",
                                                                "Q == FoldSeq(LAMBDA a, b: <<a, b>>, 0, SetToSeq({\"b\", \"a\"}))\n")}),
    "module: none of that name": ("ok", ["S"], {"S.tla": home("Nosuch", "1")}),
    "module: RealTime": ("refused", ["S"], {"S.tla": home("RealTime", "1")}),
}
JAR = f"{BENCH}/.tools/tlc/tla2tools.jar"
CASES |= {
    "java: class path and class": ("java", ["-Xmx1g", "-XX:+UseParallelGC", "-Dfile.encoding=UTF-8", "-cp", JAR, "tlc2.TLC", "-workers", "auto", "S"], {}),
    "java: classpath and library": ("java", ["-classpath", JAR, "-DTLA-Library=@/lib", "tlc2.TLC", "-config", "S.cfg", "S.tla"], {}),
    "class: SANY": ("exit", ["-cp", JAR, "tla2sany.SANY", "S.tla"], {}),
    "class: SANY, an unknown name": ("exit", ["-cp", JAR, "tla2sany.SANY", "S.tla"], {"M.tla": VALUE.format("nope")}),
    "class: SANY, bad grammar": ("exit", ["-cp", JAR, "tla2sany.SANY", "S.tla"], {"M.tla": VALUE.format("1 1")}),
    "class: XMLExporter": ("exit", ["-cp", JAR, "tla2sany.xml.XMLExporter", "-o", "-I", "@/lib", "S.tla"], {"S.tla": SPEC.replace(" M,", " N,"), "lib/N.tla": OTHER.format(2)}),
    "class: XMLExporter, an unknown name": ("exit", ["-cp", JAR, "tla2sany.xml.XMLExporter", "-o", "S.tla"], {"M.tla": VALUE.format("nope")}),
    "class: XMLExporter, bad grammar": ("exit", ["-cp", JAR, "tla2sany.xml.XMLExporter", "-o", "S.tla"], {"M.tla": VALUE.format("1 1")}),
    "class: pcal.trans": ("refused", ["pcal.trans", "S.tla"], {}),
    "tool": ("ok", ["-tool", "-workers", "auto", "S.tla"], {}),
    "dump with an ALIAS": ("refused", ["-dump", "dot,actionlabels", "g", "S.tla"], {"S.cfg": CFG + "ALIAS Other\n", "S.tla": SPEC.replace("Small ==", "Other == [x |-> x]\nSmall ==")}),
    "java: jar": ("java", ["-XX:+UseParallelGC", "-jar", JAR, "S"], {}),
}


def answer(command, folder, timeout):
    """run() of common.py, with the arguments as they are."""
    p = subprocess.run(command, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, text=True, errors="replace")
    (folder / "answer.txt").write_text(p.stdout)
    return read_answer(p.stdout, p.returncode)


def main():
    p = arguments(__doc__, timeout=60)
    args = p.parse_args()
    start(args)
    java = tlc_command(500)
    java = java[:java.index("tlc2.TLC") + 1]
    names = [n for n in CASES if not args.only or n in args.only.split(",")]

    def check(name):
        what, options, files = CASES[name]
        places = {}
        for who in ("tlc", "ours"):
            places[who] = place = args.out / re.sub(r"\W+", "_", name) / who
            for f, text in {"S.tla": SPEC, "S.cfg": CFG, "M.tla": VALUE.format(1), **files}.items():
                (place / f).parent.mkdir(parents=True, exist_ok=True)
                (place / f).write_text(text)
        mine = lambda who: [a.replace("@", str(places[who])) for a in options]
        got = answer(args.command + mine("ours"), places["ours"], args.timeout)
        if what == "refused":
            word = "RealTime" if "RealTime" in name else options[0]
            fail = [] if got.exit == 75 and "unsupported" in got.text and word in got.text else [f"exit {got.exit}: {got.text[:200]!r}"]
            return {"name": name, "got": got.line(), "want": "", "fail": fail, "notes": []}
        # For Java the library is an argument of the virtual machine, which stands before the class.
        library = [a for a in mine("tlc") if a.startswith("-D") and what not in ("java", "exit")]
        want = answer(java[:1] + library + ([] if what in ("java", "exit") else java[1:]) + [a for a in mine("tlc") if a not in library], places["tlc"], 60)
        fail, _ = differences(want, got)
        if what == "exit":
            fail = [f for f in fail if f.startswith("exit ")]
        if want.exit == 1:      # each says in its own words what is wrong with the command line
            fail = [f for f in fail if not f.startswith("printed")]
        if "-workers" in options and want.exit in (0, 12) and ("with 1 worker" if "-tool" in options else "blood-tla: one worker") not in got.text:
            fail.append("does not say that one worker searches")
        return {"name": name, "got": got.line(), "want": want.line(), "fail": fail, "notes": []}

    return compare_all(names, check, args)


if __name__ == "__main__":
    sys.exit(main())
