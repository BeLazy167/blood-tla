#!/usr/bin/env python3
"""Run a correct checker and change one thing in its answer: python3 test/fault.py FAULT COMMAND...

test/faults.py uses this to prove that the checks report every such change.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

COUNTS = re.compile(r"^(\d+) states generated, (\d+) distinct states found, (\d+) states left on queue", re.M)
STATE = re.compile(r"^State (\d+): .*\n(?:.+\n)*\n?", re.M)


def count(position, step):
    def change(text, code):
        m = COUNTS.search(text)
        if not m:
            return text, code
        n = [int(g) for g in m.groups()]
        n[position] += step
        line = f"{n[0]} states generated, {n[1]} distinct states found, {n[2]} states left on queue"
        return text[:m.start()] + line + text[m.end():], code
    return change


def replace(pattern, new, exit=None):
    def change(text, code):
        text, n = re.subn(pattern, new, text, count=1, flags=re.M)
        return text, exit if n and exit is not None else code
    return change


def states(edit):
    """Edit the list of printed states, then number them again."""
    def change(text, code):
        found = list(STATE.finditer(text))
        if not found:
            return text, code
        blocks = edit([m[0] for m in found])
        blocks = [re.sub(r"^State \d+", f"State {i}", b) for i, b in enumerate(blocks, 1)]
        return text[:found[0].start()] + "".join(blocks) + text[found[-1].end():], code
    return change


def bump_number(block):
    """Add 1 to the last number in a state."""
    m = list(re.finditer(r"\d+", block))[-1]
    return block[:m.start()] + str(int(m[0]) + 1) + block[m.end():]


def hang(text, code):
    time.sleep(3600)


def without(variable):
    """Leave one variable out of every state."""
    return lambda text, code: (re.sub(rf"^/\\ {variable} = .*\n", "", text, flags=re.M), code)


def only(codes, change):
    """Change the answer only when the checker ends with one of these statuses."""
    return lambda text, code: change(text, code) if code in codes else (text, code)


def initial_twice(text, code):
    """Show a violation in the initial state as a behaviour of two states, the second one a stuttering step."""
    m = re.search(r"^Error: (Invariant \S+ is violated) by the initial state:\n((?:.+\n)+)", text, re.M)
    if not m:
        return text, code
    trace = f"State 1: <Initial predicate>\n{m[2]}\nState 2: <Next>\n{m[2]}"
    return f"{text[:m.start()]}Error: {m[1]}.\nError: The behavior up to this point is:\n{trace}{text[m.end():]}", code


NO_ERROR = "Model checking completed. No error has been found."
VIOLATION = r"^Error: (Invariant|Deadlock|Temporal)(.|\n)*?(?=^\d+ states generated|\Z)"
FAULTS = {
    "none": lambda text, code: (text + " ", code),
    # counts
    "generated": count(0, 1),
    "distinct": count(1, -1),
    "queue": count(2, 1),
    "depth-0-as-1": replace(r"(state graph search is )0\.", r"\g<1>1."),
    "depth": lambda text, code: (re.sub(r"(state graph search is )(\d+)", lambda m: m[1] + str(int(m[2]) + 1), text), code),
    "no-counts": replace(COUNTS.pattern, "done"),
    # verdicts
    "false-violation": replace(re.escape(NO_ERROR), "Error: Invariant TypeOK is violated.", 12),
    "missed-violation": replace(VIOLATION, NO_ERROR + "\n", 0),
    "wrong-kind": replace(r"^Error: Invariant \S+ is violated\.", "Error: Deadlock reached."),
    "wrong-name": replace(r"^Error: Invariant \S+ is violated\.", "Error: Invariant TypeOK is violated."),
    "later-name": replace(r"^Error: Invariant Two is violated\.", "Error: Invariant Three is violated."),
    "one-name-less": replace(r"^Error: Temporal properties AllExtending and InSync were violated\.",
                             "Error: Temporal property AllExtending was violated."),
    "wrong-place": replace(r"^Error: Action property line 8,", "Error: Action property line 7,"),
    "no-verdict": replace(re.escape(NO_ERROR), ""),
    # exit statuses
    "exit-0": lambda text, code: (text + " ", 0),
    "exit-1": lambda text, code: (text + " ", 1),
    "exit-12": lambda text, code: (text + " ", 12),
    "exit-75": lambda text, code: (text + " ", 75),
    "exit-13-for-12": only([12], lambda text, code: (text, 13)),
    "exit-255-for-75": only([75], lambda text, code: (text, 255)),
    # traces
    "drop-state": states(lambda s: s[:2] + s[3:]),
    "drop-last": states(lambda s: s[:-1]),
    "swap-states": states(lambda s: [s[0], s[2], s[1], *s[3:]]),
    "change-first": states(lambda s: [bump_number(s[0]), *s[1:]]),
    "change-value": states(lambda s: [*s[:3], bump_number(s[3]), *s[4:]]),
    "harmless-end": states(lambda s: [*s[:-1], "State 0: <EmptySmallJug>\n/\\ big = 5\n/\\ small = 0\n\n"]),
    "no-trace": states(lambda s: []),
    "wrong-loop": replace(r"^Back to state 2", "Back to state 1"),
    "no-loop": replace(r"^Back to state 2.*\n", ""),
    "loop-as-stutter": replace(r"^Back to state 2.*\n", "State 5: Stuttering\n"),
    "forbidden-state": replace(r"^x = 1$", "x = 5"),
    "go-round": states(lambda s: s[:4] + s),
    "same-number": replace(r"^State 2: ", "State 1: "),
    "no-small": without("small"),
    "initial-value": replace(r"^/\\ step = 0$", "/\\ step = 1"),
    "initial-twice": initial_twice,
    # what a specification prints
    "printed": replace(r"^<<\"chosen\", (\d+)", "<<\"chosen\", 9"),
    "printed-99": replace(r"^42$", "99"),
    "printed-nothing": replace(r"^42\n", ""),
    # processes
    "crash": lambda text, code: (text[:len(text) // 2], 139),
    "crash-on-error": only([75, 151, 255], lambda text, code: (text[:len(text) // 2], 139)),
    "hang-on-error": only([151], hang),
    "empty": lambda text, code: ("", 0),
    "refuse": lambda text, code: ("Error: unsupported construct\n", 75),
    "hang": hang,
    # a checker that knows the published Queue model by heart
    "published-queue": lambda text, code: (
        NO_ERROR + "\n87361 states generated, 44044 distinct states found, 0 states left on queue.\n"
        "The depth of the complete state graph search is 15.\n", 0),
}

if __name__ == "__main__":
    p = subprocess.run(sys.argv[2:], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    text, code = FAULTS[sys.argv[1]](p.stdout, p.returncode)
    if (text, code) == (p.stdout, p.returncode):
        Path("fault-not-applied").touch()       # a file, because the checks compare every line of the output
    sys.stdout.write(text)
    sys.stdout.flush()
    sys.exit(code)
