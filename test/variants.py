#!/usr/bin/env python3
"""Run each benchmark model with other constants and with every operator and variable renamed.

    python3 test/variants.py --checker build/blood-tla --set stage1

Nothing here matches a published file, so an answer that depends on a model's name, text or constants
shows up as a difference from the fresh TLC run. A model in BROKEN also runs with changes that each break one property.
"""
import sys
import zipfile
from pathlib import Path

from common import (BENCH, CONFIG_WORDS, arguments, code, compare_all, defined_names, differences, fresh_copy, judge,
                    run, start, tlc_command, tokens)
from models import STAGE1, models

# model: [(old text, new text)] for its config. A (file, old, new) entry edits a module instead.
# Every old text must occur exactly once.
CONSTANTS = {
    "DiningPhilosophers": [("N = 5", "N = 4")],
    "Queue": [("{a, b, c}", "{u, v}"), ("Capacity = 4", "Capacity = 3")],
    "GameOfLife": [("N = 4", "N = 3")],
    "Sailfish": [("TLCSailfish1.tla", "R == 1..5", "R == 1..3")],
    "Philosophers": [("Count = 5", "Count = 3")],
    "SlushSmall": [("{n1, n2, n3}", "{n1, n2}"), ("{l1, l2, l3}", "{l1, l2}"), ("{q1, q2, q3}", "{q1, q2}"),
                   (", {n3, l3, q3}", ""), ("SampleSetSize = 2", "SampleSetSize = 1"),
                   ("PickFlipThreshold = 2", "PickFlipThreshold = 1"), ("SlushIterationCount = 1", "SlushIterationCount = 2")],
    "Commit": [("{p1, p2, p3, p4, p5, p6, p7}", "{east, west, north, south}")],
    "MCbtree": [("{x,y,z}", "{x,y}"), ("MaxNode = 8", "MaxNode = 6"), ("MaxKey = 4", "MaxKey = 3")],
    "NanoMedium": [("{h1, h2, h3, h4}", "{h1, h2, h3}"), ("GenesisBalance = 3", "GenesisBalance = 2")],
    "MCBakery": [("N = 2", "N = 1"), ("MaxNat = 2", "MaxNat = 5")],
    "MCLamportMutex": [("N = 3", "N = 2"), ("MaxNat = 7", "MaxNat = 8"), ("maxClock = 6", "maxClock = 7")],
    "BinarySearch": [("{1,2,3,4,5}", "{2,3,7}"), ("MaxSeqLen = 8", "MaxSeqLen = 5")],
    "TokenRing": [("N = 6", "N = 5"), ("M = 6", "M = 4")],
    "ACP_SB": [("{ p0, p1, p2 }", "{ p0, p1 }")],
    "EWD998PCal": [("N = 3", "N = 2")],
    "CoffeeCan1000": [("MaxBeanCount = 1000", "MaxBeanCount = 37")],
    "FastPaxos": [("{0, 1, 2, 3, 4}", "{0, 1, 2}"), ("{1, 3}", "{1}")],
    "MultiPaxosSmall": [("Reads = {r1}", "Reads = {}")],
    "DieHard": [("DieHard.tla", "big   \\in 0..5", "big   \\in 0..7"), ("DieHard.tla", "big' = 5", "big' = 7"),
                ("DieHard.tla", "Min(big + small, 5)", "Min(big + small, 7)"), ("DieHard.tla", "NotSolved == big # 4", "NotSolved == big # 5")],
    "SlidingPuzzles": [("SlidingPuzzles.tla", "{<<1, 3>>, <<1, 4>>, <<2, 3>>, <<2, 4>>} \\notin board", "{<<1, 2>>, <<1, 3>>} \\notin board")],
    "CheckpointFailure": [("MaxLog = 3", "MaxLog = 2"), ("MaxNat = 5", "MaxNat = 3")],
    "Deadlock": [("Deadlock.tla", "Procs == {1, 2}", "Procs == {1, 2, 3}"), ("Deadlock.tla", "Locks == {1, 2}", "Locks == {1, 2, 3}"),
                 ("Deadlock.tla", "3 - p", "(p % 3) + 1"), ("Deadlock.tla", "{0, 1, 2}]", "0..3]")],
    "ReplicatedLogLive": [("Lag = 3", "Lag = 2")],
    "PaxosCommit": [("{r1, r2}", "{r1}")],
    "Philosophers7": [("Count = 7", "Count = 4")],
}

# model: {the property that no longer holds: [(file, old text, new text)]}, on top of the other constants.
BROKEN = {
    "CoffeeCan1000": {
        "MonotonicDecrease": [("CoffeeCan.tla", "!.black = @ + 1, !.white = @ - 2]", "!.black = @ + 2, !.white = @ - 2]")],
        "LoopInvariant": [("CoffeeCan.tla", "/\\ can.white >= 1\n    /\\ can' = [can EXCEPT !.black = @ - 1]", "/\\ can.white >= 1\n    /\\ can' = [can EXCEPT !.white = @ - 1]")],
        "EventuallyTerminates": [("CoffeeCan.tla", "Termination ==\n    /\\ BeanCount = 1\n", "Rest == can.black = 0 /\\ can.white = 1 /\\ UNCHANGED can\nTermination ==\n    /\\ BeanCount = 1 /\\ can.white = 0\n"),
                                 ("CoffeeCan.tla", "    \\/ Termination\n", "    \\/ Termination\n    \\/ Rest\n")],
        "TerminationHypothesis": [("CoffeeCan.tla", "ELSE <>(can.black = 0 /\\ can.white = 1)", "ELSE <>(can.black = 1 /\\ can.white = 1)")],
    },
    "DiningPhilosophers": {
        "NoLivelock": [("PROPERTY NoLivelock NoStarvation", "PROPERTY NoLivelock"),
                       ("DiningPhilosophers.tla", "SF_vars(TakeLeft(p) \\/ TakeRight(p) \\/ Release(p))", "SF_vars(Release(p))")],
        "NoStarvation": [("DiningPhilosophers.tla", "SF_vars(TakeLeft(p) \\/ TakeRight(p) \\/ Release(p))", "WF_vars(TakeLeft(p) \\/ TakeRight(p) \\/ Release(p))")],
    },
    "TokenRing": {"Stab": [("TokenRing.tla", "![i] = c[i-1]]", "![i] = c[i]]")]},
    "ReplicatedLogLive": {
        "AllExtending": [("    InSync\n", ""), ("DistributedReplicatedLog.tla", "WF_vars(Extend(s)) /\\ WF_vars(Copy(s))", "WF_vars(Copy(s))")],
        "InSync": [("    AllExtending\n", "")],
    },
    # Models with SYMMETRY or a VIEW
    "FastPaxos": {
        "PaxosConsistency": [("Paxos.tla", "PaxosConsistency == [][decision = none]_", "PaxosConsistency == [][decision # none]_")],
        "FastNontriviality": [("FastPaxos.tla", "m.value = decision /\\ m.ballot \\in FastBallots", "m.value = decision /\\ m.ballot \\notin FastBallots")],
        # Only the first state breaks it: no invariant and no step does.
        "StartsWithValue": [("FastPaxos.tla", "FastTypeOK == ", "StartsWithValue == cValue \\in Values\n\nFastTypeOK == "),
                            ("PROPERTY PaxosConsistency", "PROPERTY PaxosConsistency StartsWithValue")],
    },
    "MultiPaxosSmall": {
        "TypeOK": [("MultiPaxos_MC.tla", "Len(observed) =< 2 * NumCommands", "Len(observed) < 2 * NumCommands")],
        "Linearizability": [("MultiPaxos_MC.tla", "IF k = 0 THEN \"nil\" ELSE order[k]", "IF k = 0 THEN \"none\" ELSE order[k]")],
    },
    "NanoMedium": {
        "SafetyInvariant": [("MCNano.tla", "  /\\ N!SafetyInvariant", "  /\\ N!SafetyInvariant\n  /\\ \\A n \\in Node : Cardinality(received[n]) < 2")],
    },
    "CheckpointFailure": {
        "TypeInvariant": [("CheckpointCoordination.tla", "  /\\ TimeoutCounter \\in LogIndex", "  /\\ TimeoutCounter \\in LogIndex /\\ TimeoutCounter < 2")],
    },
}


RESERVED = {"ASSUME", "AXIOM", "BY", "CASE", "CHOOSE", "CONSTANT", "DEF", "DEFINE", "DOMAIN", "ELSE", "ENABLED", "END",
            "EXCEPT", "EXTENDS", "HAVE", "IF", "IN", "INSTANCE", "LAMBDA", "LET", "LOCAL", "MODULE", "NEW", "OBVIOUS",
            "OMITTED", "OTHER", "PICK", "PROOF", "PROVE", "QED", "RECURSIVE", "SF", "STATE", "SUBSET", "TAKE", "THEN",
            "THEOREM", "UNCHANGED", "UNION", "USE", "VARIABLE", "WF", "WITH", "WITNESS", "TRUE", "FALSE"}


def library_modules():
    """{module name: text} of TLC's standard, community and TLAPS modules."""
    texts = {f.stem: f.read_text() for f in (BENCH / ".tools/tlc/tlapm-library").glob("*.tla")}
    for jar in ("CommunityModules-deps.jar", "tla2tools.jar"):
        with zipfile.ZipFile(BENCH / ".tools/tlc" / jar) as z:
            texts |= {Path(f).stem: z.read(f).decode(errors="replace") for f in z.namelist() if f.endswith(".tla")}
    return texts


def reachable(roots, texts):
    """The modules of `texts` that `roots` import, directly or not."""
    found, todo = set(), list(roots)
    while todo:
        name = todo.pop()
        if name in texts and name not in found:
            found.add(name)
            todo += [t for kind, t in code(texts[name]) if kind == "name" and t in texts]
    return found


def fields(source):
    """Names used as record fields. Renaming them would change the strings in a record's domain."""
    toks, out = code(source), set()
    for i, (kind, text) in enumerate(toks[1:-1], 1):
        before, after = toks[i - 1][1], toks[i + 1][1]
        if kind == "name" and (before == "." or after == "|->" or (after == ":" and before in ("[", ","))):
            out.add(text)
    return out


def rename(folder, module, config, library):
    """Rename what the model's modules define, in the modules and the config, and rename its main module."""
    local = {f.stem: f.read_text() for f in folder.glob("*.tla")}
    texts = {**library, **local}
    used = reachable([module.removesuffix(".tla")], texts)
    # A library module can import a module that the model ships, as BagsExt does with Folds. That one stays as it is.
    fixed = reachable([n for n in used if n not in local], texts)
    sources = {folder / f"{n}.tla": local[n] for n in used - fixed}
    names = set().union(*(defined_names(s) for s in sources.values()))
    # A name that an imported library module also defines stays: that module may be the one that means it.
    shared = set().union(*(defined_names(texts[n]) for n in fixed))
    names -= shared | set(CONFIG_WORDS) | {f.stem for f in sources} | set().union(*(fields(s) for s in sources.values()))
    # A new name is as long as the old one, because the columns of /\\ and \\/ lists carry meaning.
    # The name is spelled backwards where that gives a free identifier. One- and two-letter names stay.
    taken = {t for s in sources.values() for kind, t in code(s) if kind == "name"} | RESERVED
    new = {}
    for i, name in enumerate(sorted(n for n in names if len(n) > 2)):
        backwards = name[::-1]
        new[name] = backwards if backwards[0].isalpha() and backwards not in taken else f"q{i:0{len(name) - 1}d}"
        if new[name] in taken or len(new[name]) != len(name):
            sys.exit(f"{folder.name}: no free name for {name}")
        taken.add(new[name])
    change = lambda text: "".join(new.get(t, t) if kind == "name" else t for kind, t in tokens(text))
    for f, source in sources.items():
        f.write_text(change(source))
    (folder / config).write_text(change((folder / config).read_text()))
    main = folder / module
    head, _, rest = main.read_text().partition("MODULE " + main.stem)
    (folder / "Renamed.tla").write_text(head + "MODULE Renamed" + rest)
    main.unlink()
    return "Renamed.tla", len(new)


def edit(folder, config, edits):
    for e in edits:
        file, old, new = (config, *e) if len(e) == 2 else e
        text = (folder / file).read_text()
        if text.count(old) != 1:
            sys.exit(f"{folder.name}: {old!r} occurs {text.count(old)} times in {file}")
        (folder / file).write_text(text.replace(old, new))


def main():
    p = arguments(__doc__, timeout=120)
    p.add_argument("--set", choices=["stage1", "safety", "all"], default="stage1", help="the same sets as models.py")
    args = p.parse_args()
    start(args)
    known, library = models(), library_modules()
    chosen = (args.only.split(",") if args.only else STAGE1 if args.set == "stage1"
              else [i for i, m in known.items() if args.set == "all" or not m["temporal"]])

    def check(case):
        name, change = case
        m = known[name]
        renamed = change == "renamed"
        label = f"{name}-{change}"
        folder = fresh_copy(m["folder"], args.out / label)
        module, config = m["module"], m["config"]
        edit(folder, config, CONSTANTS[name] + BROKEN.get(name, {}).get(change, []))
        before = None
        if renamed:
            before = run(tlc_command(), folder, config, module, 300)
            module, count = rename(folder, module, config, library)
        want = run(tlc_command(), folder, config, module, 300)
        (folder / "tlc.txt").write_text(want.text)
        got = run(args.command, folder, config, module, args.timeout, args.memory_gb)
        (folder / "output.txt").write_text(got.text)
        row = judge(label, want, got, folder, module, config)
        if want.verdict in ("error", "none"):
            row["fail"].append(f"the variant itself is broken, TLC says: {want.line()}")
        if change in BROKEN.get(name, {}) and want.names != [change]:
            row["fail"].append(f"the variant does not break {change}, TLC says: {want.line()}")
        if renamed:
            row["notes"].append(f"{count} names changed")
            # Renaming can change which violation a search meets first, but never a complete search.
            if before.verdict != want.verdict or (want.verdict == "ok" and differences(before, want)[0]):
                row["fail"].append(f"renaming changed TLC's own answer from: {before.line()}")
        return row

    return compare_all([(name, change) for name in chosen for change in ("constants", "renamed", *BROKEN.get(name, {}))], check, args)


if __name__ == "__main__":
    sys.exit(main())
