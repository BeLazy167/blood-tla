#!/usr/bin/env python3
"""Check the names inside opened instances, by the rule in section 19 of docs/engine.md.

    python3 test/opened.py [--specs FOLDER ...] [--faults] [--jobs 4]

It builds the program with CHECKED on, in src/eval.blood, and runs every spec that has an INSTANCE or an EXCEPT in both searches. That program looks
at each body for the parameters of its instance, and works out each kept WITH value again without what is kept. It ends with status 99
when something is wrong. No TLC is needed.

--faults plants mistakes in that program, all at once. Each of FAULTS has to be noticed on some spec. Those of HARMLESS forget what is
kept, and may cost time but change no answer. $BLOOD_SLOT is a command that waits for its turn to build.
"""
import argparse, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import compiled

REPO = Path(__file__).resolve().parent.parent
PAST = "resolve.root_outer(r) <= ld(d + F_OUTER) && resolve.root_outer(r) <= count"
FAULTS = [      # what, old text, new text
    ("a LET operator's arguments are taken for the parameters of its instance", PAST, "true"),
    ("a LET operator loses the names around it", "args, count, e, around)); }", "args, count, e, 0)); }"),
    ("the WITH of an instance in a LET has the @ from outside", "{ enter_inst(r, d, args, e, around, kept, reuse) }", "{ enter_inst(r, d, args, e, if around != 0 && ld(around) == 0 { ld(around + 32) } else { around }, kept, reuse) }"),
    ("a definition of an instance in a LET is worked out outside of it", "if r == 0 { 0 } else { names_for(d, n,", "if true { 0 } else { names_for(d, n,"),
    ("an instance in a LET does not count as open for one inside it", "{ r = resolve.root_parent(r); if r != 0 && !resolve.root_has_subs(r) { r = 0; } }", "{ r = 0; }"),
    ("the definitions of an instance in a LET share what its WITH gave", "b = if resolve.PRINTING { env } else { e };", "b = e;"),
    ("the second update of an EXCEPT may have any argument", "                    } else { stays(f, x); }", "                    }"),
    ("the parameters between two instances are lost", "bind_range(ld(d + F_PARAMS), args, resolve.root_outer(own), count, e,", "bind_range(ld(d + F_PARAMS), args, ld(d + F_OUTER), count, e,"),
    ("the parameters of the instance around are lost", "{ bind_range(params, args, 0, from, e, around) }", "{ around }"),
    ("a WITH expression is worked out among the names of the caller", "at(subs, i), own, chain);", "at(subs, i), e, chain);"),
    ("a kept value is used in another state", "(PRIMED == 0 && holds_still(ld(b + 48)))", "PRIMED == 0"),
    ("a kept value is used under a prime", "(PRIMED == 0 && holds_still(ld(b + 48)))", "holds_still(ld(b + 48))"),
]
HARMLESS = [    # the last three have no effect: such a definition has no parameter to lose, no call for other arguments stands inside the instance, nor one from another round of its LET
    ("the mark of an open instance is forgotten", "    bind(r, H_INST, 0, 0, chain)", "    chain"),
    ("the kept values are forgotten", "    bind(r, H_INST, 0, 0, chain)", "    own"),
    ("the instance around is opened without a mark", "{ enter_inst(parent, d, args, e, around, kept, true) }", "{ bind_range(params, args, 0, from, e, around) }"),
    ("no kept value is ever found", "if CHECKED && @unsafe { PLAIN } { return 0; }", "if true { return 0; }"),
    ("UNCHANGED opens a definition without names", "unchanged(body(d, n), names_for(d, n, 0, 0, e, 0, false, false), k);", "unchanged(body(d, n), 0, k);"),
    ("an open instance is used again for other arguments", "if !(k == R_LOCAL && na(a) == s || k == R_OPER && na(a) == R_PARAM && nb(a) == s)", "if false"),
    ("an open instance is used again in another round of its LET", "            if s == d { return 0; }\n", ""),
]


def build(folder, faults):
    shutil.rmtree(folder, ignore_errors=True)
    for part in ("src", "tools", "modules"): shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    if (REPO / ".cache").exists(): (folder / ".cache").symlink_to(REPO / ".cache")
    source = folder / "src/eval.blood"
    text, off = source.read_text(), "const CHECKED: bool = false;"
    assert text.count(off) == 1
    source.write_text(text.replace(off, off.replace("false", "true")))
    if faults:
        if missing := compiled.faulty(folder, [(what, "eval", old, new) for what, old, new in FAULTS + HARMLESS]): sys.exit("\n".join(missing))
        source, option = folder / "src/options.blood", '            else if same(a, "-stats")'
        text = source.read_text()
        assert text.count(option) == 1
        source.write_text(text.replace(option, '            else if same(a, "-fault") { let v: i64 = int_after("a fault number is missing."); @unsafe { mem.FAULT = v; } }\n' + option))
    p = subprocess.run([*os.environ.get("BLOOD_SLOT", "").split(), "bash", "build.sh", str(folder / "blood-tla")], cwd=folder, capture_output=True, text=True)
    if p.returncode: sys.exit(f"the program does not build: {(p.stdout + p.stderr)[-600:]}")


def specs(folders):
    """The folders with a T.tla, or a FuzzInput.tla, in which some module has an INSTANCE or an EXCEPT."""
    for c in sorted({c for f in folders for n in ("T.cfg", "FuzzInput.cfg") for c in Path(f).rglob(n)}):
        if c.with_suffix(".tla").exists() and any(re.search(r"\b(INSTANCE|EXCEPT)\b", m.read_text()) for m in c.parent.glob("*.tla")): yield c


def run(program, config, *options):
    """The status and the output, without the values that differ between two runs."""
    try: p = subprocess.run([program, *options, "-workers", "1", "-config", config.name, config.stem + ".tla"], cwd=config.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20)
    except subprocess.TimeoutExpired: return "time", b""
    return p.returncode, p.stdout


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--specs", type=Path, nargs="+", default=[REPO / "test/semantics"])
    p.add_argument("--faults", action="store_true")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--out", type=Path, default=REPO / "test/out/opened")
    p.add_argument("--no-build", action="store_true", help="take the program that is there")
    a = p.parse_args()
    folder, began = a.out.resolve() / ("faults" if a.faults else "checked"), time.time()
    if not a.no_build: build(folder, a.faults)
    cases = [(c, m) for c in specs(a.specs) for m in (("-engine=off",), ())]
    wrong = []
    with ThreadPoolExecutor(a.jobs) as pool:
        right = dict(zip(cases, pool.map(lambda x: run(folder / "blood-tla", x[0], *x[1]), cases)))
        for (c, m), (status, text) in right.items():
            if status in (99, "time") or status != "time" and status < 0: wrong.append(f"{c.parent.name} {' '.join(m)}: {status} {text[-120:]}")
        print(f"{len(cases) // 2} specs in both searches, {len(wrong)} wrong, {time.time() - began:.0f} s", flush=True)
        for i, (what, _, _) in enumerate((FAULTS + HARMLESS) if a.faults and not wrong else []):
            found, harmless = [], i >= len(FAULTS)
            def one(x):
                if len(found) >= 3: return
                status, text = run(folder / "blood-tla", x[0], "-fault", str(i), *x[1])
                # What is forgotten is worked out again, so a Print in it writes again.
                lines = lambda t: [l for l in t.splitlines() if not l.startswith((b"<<", b'"'))]
                if (status, lines(text)) != (right[x][0], lines(right[x][1])) if harmless else (status, text) != right[x]: found.append((status, x[0].parent.name, " ".join(x[1])))
            list(pool.map(one, cases))
            by = "by the check" if any(f[0] == 99 for f in found) else "by the answer"
            bad = bool(found) == harmless
            print(f"{'WRONG  ' if bad else 'fine   '} {what}: " + (f"{'changes' if harmless else 'noticed ' + by}: {found[0]}" if found else "no answer changes" if harmless else "NOT NOTICED"), flush=True)
            if bad: wrong.append(what)
    print("\n".join(wrong[:20]))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
