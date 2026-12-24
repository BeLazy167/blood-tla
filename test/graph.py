#!/usr/bin/env python3
"""Compare the graph of -dump dot,actionlabels and the XML of tla2sany.xml.XMLExporter with TLC's.

    python3 test/graph.py --checker bin/blood-tla [--cases test/semantics --only a,b]

TLC names a state by its fingerprint and the checker by its number. So the states get numbers by the line in which they come first, and then
both files must be equal, line by line. Only the states of one rank have no order. Where TLC leaves its file unfinished after an error, its lines must be there. Notes: a config with an ALIAS is refused,
and when a finite behaviour breaks a property TLC stops as soon as it has it. Of the XML the names, kinds, numbers of arguments and levels
of what the checked module and those it extends declare and define are compared, and the order of the variables.

How this can fail, written down before the code:
- A step has the name of another part of the next-state action, or parameters are missing or in another form.
- A step to a known state is left out, or the state gets a second line. A state outside a constraint gets one.
- A quote or a backslash in a value is not escaped, or a value is not written as TLC writes it.
- After a violation, a deadlock or an error the last step or the end of the file is missing.
- With a VIEW or SYMMETRY a step goes to a state of its own instead of the one with the same key.
- A definition has another level, or one of an extended module is missing.
"""
import collections
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from common import HERE, arguments, compare_all, fresh_copy, start, tlc_command


def lines(file):
    """The lines of a graph with the states renumbered, and the ranks as sets."""
    if not file.exists():
        return ["no file"], []
    known = {}
    number = lambda m: str(known.setdefault(m[0], len(known) + 1))
    out, ranks = [], []
    for line in file.read_text().split("\n"):
        if line.startswith("{rank"):
            ranks.append(frozenset(number(m) for m in re.finditer(r"-?\d+", line)))
        elif m := re.match(r"-?\d+(?: -> -?\d+)?(?= \[)", line):
            out.append(re.sub(r"-?\d+", number, m[0]) + line[m.end():])
        else:
            out.append(line)
    return out, collections.Counter(ranks)


def symbols(text):
    """{name: (kind, arguments, level)} for the checked module, and its variables in order."""
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return f"no XML: {e}", []
    nodes = {e.find("UID").text: e[1] for e in root.find("context")}
    name = lambda n: n.find("uniquename").text
    # An inner module can have the name too, but not its own file.
    module = next(n for n in nodes.values() if n.tag == "ModuleNode" and name(n) == root.find("RootModule").text)
    found, variables = {}, []
    for ref in module:
        if ref.tag in ("OpDeclNodeRef", "UserDefinedOpKindRef"):
            uid = ref.find("UID").text
            n = nodes[uid]
            where = n.find("location/filename")
            # The checker leaves out TLC's own modules and the copies that an INSTANCE makes.
            if n.tag == "UserDefinedOpKind" and ("!" in name(n) or where is not None and where.text in STANDARD):
                continue
            found[name(n)] = (n.tag, n.find("arity").text, n.find("level").text)
            if n.tag == "OpDeclNode" and n.find("kind").text == "3":
                variables.append((int(uid), name(n)))
    return found, [v for _, v in sorted(variables)]


STANDARD = {"Naturals", "Integers", "Reals", "Sequences", "FiniteSets", "TLC", "TLCExt", "Bags", "Randomization", "Json", "--TLA+ BUILTINS--"}


def main():
    p = arguments(__doc__, timeout=60)
    p.add_argument("--cases", type=Path, default=HERE / "tool")
    args = p.parse_args()
    start(args)
    cases = args.only.split(",") if args.only else sorted(d.name for d in args.cases.iterdir() if (d / "T.tla").exists())
    java = tlc_command(500)
    at = java.index("tlc2.TLC")

    def check(name):
        folder = fresh_copy(args.cases / name, args.out / name)
        options = ["-tool", "-workers", "1", "-config", "T.cfg", "-dump", "dot,actionlabels"]
        ask = lambda c: subprocess.run([a.replace("{dir}", str(folder)) for a in c], cwd=folder, capture_output=True, text=True, errors="replace", timeout=args.timeout)
        want = ask([*java, *options, "tlc", "T.tla"])
        got = ask([*args.command, *options, "ours", "T.tla"])
        fail = []
        notes = []
        (a, ranks), (b, mine) = lines(folder / "tlc.dot"), lines(folder / "ours.dot")
        if want.returncode in (150, 151):       # there is nothing to draw
            a = b = []
        if got.returncode == 75 and "unsupported" in got.stdout:
            a, b, notes = [], [], ["refused: " + got.stdout[got.stdout.index("unsupported"):].split("\n")[0]]
        a, b = [l for l in a if l], [l for l in b if l]
        if want.returncode not in (0, 11, 12, 13):      # after an error TLC makes the steps again and writes them twice
            a, b = sorted(set(a)), sorted(set(b))
            unfinished = set(a) <= set(b) and "}" not in a
        else:
            unfinished = a[-1:] != ["}"] and a == b[:len(a)]
            if want.returncode == 12 and "STARTMSG 2116" in want.stdout and [l for l in a if l != "}"] == b[:len(a) - 2]:
                notes, unfinished = ["TLC stops at the finite behaviour that breaks a property"], True
        if unfinished:      # TLC does not come to the end of the file after an error in an initial state or an assumption
            a, ranks = b, mine
        if a != b:
            i = next(i for i in range(max(len(a), len(b))) if a[i:i + 1] != b[i:i + 1])
            fail.append(f"line {i + 1} of the graph is {str(b[i:i + 1])[:250]}, TLC {str(a[i:i + 1])[:250]}")
        elif a and ranks != mine:
            fail.append("the ranks differ")
        xml = ["tla2sany.xml.XMLExporter", "-o", "-I", str(folder), str(folder / "T.tla")]
        theirs, ours = ask([*java[:at], *xml]), ask([*args.command, *xml])
        if theirs.returncode != ours.returncode:
            fail.append(f"XML: exit {ours.returncode}, TLC {theirs.returncode}")
        elif theirs.returncode == 0:
            (a, order), (b, own) = symbols(theirs.stdout), symbols(ours.stdout)
            if isinstance(a, str) or isinstance(b, str):
                fail.append(f"XML: {b if isinstance(b, str) else a}")
            else:
                fail += [f"XML: {n} is {b.get(n)}, TLC {a.get(n)}" for n in sorted(set(a) | set(b)) if a.get(n) != b.get(n)][:3]
                if order != own:
                    fail.append(f"XML: variables {own}, TLC {order}")
        elif ours.stdout or not ours.stderr:
            fail.append("XML: the error is not on the error output alone")
        return {"name": name, "got": f"exit={got.returncode} {len(b)} definitions", "want": "", "fail": fail, "notes": notes}

    return compare_all(cases, check, args)


if __name__ == "__main__":
    sys.exit(main())
