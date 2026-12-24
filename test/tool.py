#!/usr/bin/env python3
"""Compare what -tool prints with TLC, message for message: the code, the level and the text, in order, with the lines that are printed between.

    python3 test/tool.py --checker bin/blood-tla [--models]

The small specs in tool/ have one outcome each. --models takes the 25 models of the benchmark instead. Left out are the version, the start and
the end (2262, 2187, 2186), the progress (2200), a warning about the Java virtual machine (2401), times, and what the parser says about its files.

How this can fail, written down before the code:
- A message is missing, has another code or level, or stands in another place. A message inside another one, or one that is never closed.
- A line that the specification prints stands inside a message, or does not begin a line.
- The search starts again with wider shapes, and a message comes twice or only half.
- A state has the word "State" or no number, or the empty line after it is missing.
- An error after the message of an earlier one leaves that one open.

TLC also says how close its fingerprints came to each other. The checker has no fingerprints and leaves that line out.

Known to differ, and shown as notes: the words of an error (1000, 21xx) and TLC's list of nested expressions (2103, 2147). Which behaviour
is shown for a temporal property, because TLC chooses by its fingerprints; then only the kinds of messages are compared.
"""
import re
import sys
from pathlib import Path

from common import HERE, arguments, compare_all, fresh_copy, run, start, tlc_command

OWN = {2262, 2187, 2186, 2200, 2401}
NESTED = {2103, 2147}
WORDS = {1000, 2111, 2113, 2105, 5006, 5007, 5004, 2222, 2224, 2225, 2226, 2213, 2239}
TIME = re.compile(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d|(?<=properties in )(?:\d+min )?\d+s")


def messages(text):
    """[code, level, text] for each message and ["line", 0, text] for what stands outside. The parser's own lines are left out."""
    out, open_, parsing = [], None, False
    for line in text.replace("\r\n", "\n").split("\n"):
        if m := re.fullmatch(r"(.*)@!@!@STARTMSG (\d+):(\d+) @!@!@", line):
            if m[1]:
                out.append(["line", 0, "not at the beginning of a line: " + m[1]])
            if open_:
                open_[2].append("(a message begins inside)")
            else:
                open_ = [int(m[2]), int(m[3]), []]
            parsing = parsing or m[2] == "2220"
        elif m := re.fullmatch(r"@!@!@ENDMSG (\d+) @!@!@", line):
            if not open_:
                out.append(["line", 0, "an end without a beginning: " + line])
            elif int(m[1]) != open_[0]:
                open_[2].append(f"(end of a message {m[1]} inside)")
            else:
                parsing = parsing and open_[0] != 2219
                out.append([open_[0], open_[1], TIME.sub("TIME", "\n".join(l for l in open_[2] if "based on the actual fingerprints" not in l))])
                open_ = None
        elif open_:
            open_[2].append(line)
        elif line and not parsing:
            out.append(["line", 0, line])
    if open_:
        out.append(["line", 0, f"message {open_[0]} is never closed"])
    return [m for m in out if m[0] not in OWN]


def compared(want, got):
    fail, notes = [], []
    # The errors inside a message of Java, and the places TLC lists after an error
    w = [m for m in want if m[0] not in NESTED and m[0] != 2154]
    g = got
    temporal = any(m[0] == 2116 for m in w) and any(m[0] == 2116 for m in g)
    kinds = lambda ms: [m[:2] for m in ms if not (temporal and m[0] in (2217, 2218, 2122, 2257, 2259)) and m[0] != "line"]
    if kinds(w) != kinds(g):
        a, b = kinds(w), kinds(g)
        at = next(i for i in range(max(len(a), len(b))) if a[i:i + 1] != b[i:i + 1])
        fail.append(f"message {at + 1} is {b[at:at + 1]}, TLC's is {a[at:at + 1]}")
        return fail, notes
    if temporal and w != g:
        notes.append("another behaviour than TLC's")
        w, g = ([m for m in ms if m[0] not in (2116, 2217, 2218, 2122, 2257, 2259, "line")] for ms in (w, g))
    for a, b in zip(w, g):
        if a == b:
            continue
        if a[0] == b[0] in WORDS:
            notes.append(f"{a[0]} in other words: {b[2].splitlines()[:2]}")
            continue
        fail.append(f"{b[:2]} {b[2][:160]!r}, TLC {a[:2]} {a[2][:160]!r}")
        break
    if len(w) != len(g):
        fail.append(f"{len(g)} messages and lines, TLC {len(w)}")
    return fail, notes


def main():
    p = arguments(__doc__, timeout=600)
    p.add_argument("--models", action="store_true", help="the 25 models of the benchmark")
    args = p.parse_args()
    start(args)
    if args.models:
        from models import models
        found = {n: (m["folder"], m["config"], m["module"]) for n, m in models().items()}
    else:
        found = {d.name: (d, "T.cfg", "T.tla") for d in sorted((HERE / "tool").iterdir()) if d.is_dir()}
    names = args.only.split(",") if args.only else list(found)

    def check(name):
        source, config, module = found[name]
        folder = fresh_copy(source, args.out / name)
        want = run([*tlc_command(3000), "-tool"], folder, config, module, 900)
        (folder / "tlc.txt").write_text(want.text)
        got = run([*args.command, "-tool"], folder, config, module, args.timeout, args.memory_gb)
        (folder / "output.txt").write_text(got.text)
        fail, notes = compared(messages(want.text), messages(got.text))
        if want.exit != got.exit:
            fail.insert(0, f"exit {got.exit}, TLC {want.exit}")
        return {"name": name, "got": f"exit={got.exit} {len(messages(got.text))} messages", "want": f"exit={want.exit}", "fail": fail, "notes": notes}

    return compare_all(names, check, args)


if __name__ == "__main__":
    sys.exit(main())
