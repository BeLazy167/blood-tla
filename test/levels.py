#!/usr/bin/env python3
"""Compare which modules our parser refuses with TLC's parser: python3 test/levels.py bin/blood-tla [--count 4000] [--seed 1] [--folders F ...]

It writes random modules that instantiate each other, with CONSTANTs that are operators, primes, ENABLED, temporal formulas, RECURSIVE
sections, LET, LAMBDA and instances in a LET. TLC's parser refuses about 60% of them, nearly all for a level. src/levels.blood follows
its code. TLC's parser checks all modules in a few processes, so 4,000 take about 20 seconds. --folders compares the T.tla in
the folders below F instead, such as test/semantics. It needs $TLABENCH.

--faults builds the parser alone with mistakes planted in the level check, and shows for each what notices it: the specs in semantics/ and
the random modules. $BLOOD_SLOT is a command that waits for its turn to build.
"""
import argparse
import os
import random
import re
import shutil
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import BENCH, HERE

T = BENCH / ".tools/tlc"
REPO = HERE.parent
FAULTS = [      # what, module, old text, new text
    ("SelectSeq and SortSeq do not give their members to the operator", "levels", "return (p == resolve.P_SELECTSEQ || p == resolve.P_SORTSEQ) && i == 1 && j == 0;", "return false;"),
    ("an instance does not look at what one name of the module gives to another", "levels", "if o != 0 && y != 0 && ld(o + GIVEN_OPERATOR) != 0 && ld(ld(y)) > highest(ld(o + GIVEN_OPERATOR), ld(p + 8))", "if false"),
    ("a LET keeps what stands below a prime", "levels", "    // SANY forgets here which names stand below a prime or ENABLED.\n    st(r + SPOILED, 0);\n", ""),
    ("a label keeps what stands below a prime", "levels", "        r = copied(of(na(n), e));\n        st(r + SPOILED, 0);\n", "        r = copied(of(na(n), e));\n"),
    ("an operator argument keeps what stands below a prime", "levels", "if o != 0 { st(d + SPOILED, 0); }", ""),
    ("non-Leibniz operators may be put in", "levels", "if !faithful(o) {", "if false {"),
    ("an instance in a LET counts only by its definitions", "levels", "while nc(n) != 0 && i < cnt(nc(n))", "while false"),
    ("what a constant depends on is not limited in a module with a level", "levels", "let l: i64 = if own && tag == 1 { CONSTANT } else", "let l: i64 ="),
    ("a variable of a module may be an action", "levels", "else if own && tag == 2 { VARIABLE }", ""),
    ("the operators of a RECURSIVE section are looked at once", "levels", "while i < to { of_definition(at(list, i + 1)); i = i + 2; }\n            // SANY", "// SANY"),
    ("the sections of an inner module are looked at once", "levels", "while inner && i < to {", "while false {"),
    ("the operators of a RECURSIVE section keep their own levels", "levels", "counted(ld(r + HAS), all, 0, 0);", ""),
    ("a theorem never gives a module a level", "levels", "while c && i < cnt(t) {", "while false {"),
    ("LOCAL definitions of an extended module count", "levels", "else if ld(d + F_MODULE) == name { LOCAL } else { HIDDEN }); }\n        i = i + 1;", "else { LOCAL }); }\n        i = i + 1;"),
    ("LOCAL instances of an extended module count", "levels", "else if at(roots, i + 3) == name { LOCAL } else { HIDDEN }", "else { LOCAL }"),
    ("LOCAL definitions are part of an instance", "levels", "if at(from, i + 4) == OPEN { OPEN } else { HIDDEN }", "OPEN"),
    ("parameters are known by their names", "resolve", "if ALONE != 0 && ROOT == 0 { lex.fresh(item(ld(src + parse.D_PARAMS), 2 * i)) } else { item(ld(src + parse.D_PARAMS), 2 * i) }", "item(ld(src + parse.D_PARAMS), 2 * i)"),
    ("an inner module is found by its name alone", "resolve", "!(at(INNERS, i) == scope && at(INNERS, i + 1) == s)", "!(at(INNERS, i + 1) == s)"),
    ("a module inside a RECURSIVE section is allowed", "resolve", "if ALONE != 0 && ROOT == 0 && UNRESOLVED > 0 {", "if false {"),
    ("an operator of an operator is an argument", "resolve", "if @unsafe { ROOT } == 0 || d == 0 { semantic(x, \"An operator that takes", "if false { semantic(x, \"An operator that takes"),
    ("RandomElement limits its argument", "levels", " || p == resolve.P_RANDOM;", ";"),
    ("the divisor of / is limited", "levels", " || p == resolve.P_UNSUPPORTED && s == lex.name(\"/\") && i == 1;", ";"),
    ("a formula after a label is one without it", "levels", "k == N_LET || k == N_AT || k == N_LABEL }", "k == N_LET || k == N_AT }"),
]


class Maker:
    """Two to four modules that instantiate each other. Most have one or two places whose level may be too high."""
    def __init__(s, r): s.r = r; s.n = 0; s.few = s.labels = s.reals = False; s.before = []
    def new(s, k="z"): s.n += 1; return f"{k}{s.n}"
    def e(s, names, ops, d, hot):
        """names: what may stand alone; ops: [(text, arity, arities of operator arguments)]; hot: how likely something with a level of its own is"""
        r = s.r; E = lambda n=None, dd=1: s.e(names if n is None else n, ops, d - dd, hot)
        if d <= 0 or r.random() < .12: return r.choice(names + ["1"])
        x = r.random()
        if x < hot:
            return r.choice([lambda: f"({E()})'", lambda: f"(ENABLED ({E()}))", lambda: f"(UNCHANGED {E()})", lambda: f"([{E()}]_({E()}))", lambda: f"([]({E()}))", lambda: f"(<>({E()}))", lambda: f"(({E()}) ~> ({E()}))", lambda: f"(WF_({r.choice(names)})({E()}))", lambda: f"(<<{E()}>>_({E()}))"])()
        def call():
            t, a = r.choice(ops); args = []
            for k in a:
                if k == 0: args.append(E())
                else:
                    # Seldom an operator that takes an operator itself, which the parser refuses here and allows in a WITH.
                    same = [o for o, b in ops if (b == [0] * k or len(b) == k and r.random() < .1) and "!" not in o]
                    if same and r.random() < .5: args.append(r.choice(same))
                    else: ps = [s.new("m") for _ in range(k)]; args.append(f"LAMBDA {', '.join(ps)} : {s.e(names + ps * 2, ops, d - 2, hot)}")
            return f"{t}({', '.join(args)})" if args else t
        if ops and x < hot + .42: return call()
        def let():
            f, p = s.new("l"), s.new("p"); k = r.choice([0, 1])
            return f"(LET {f}{f'({p})' if k else ''} == {E(names + [p] * 2 if k else None)} IN {s.e(names + ([] if k else [f]), ops + ([(f, [0])] if k else []), d - 1, hot)})"
        def rec():
            f, p = s.new("l"), s.new("p"); return f"(LET RECURSIVE {f}(_) {f}({p}) == IF {p} = 0 THEN {E()} ELSE {s.e(names + [p], ops + [(f, [0])], d - 1, hot / 2)} IN {f}({E()}))"
        def q(): z = s.new(); return f"({r.choice(['\\A', '\\E'])} {z} \\in {E()} : {E(names + [z])})"
        def label(): return f"({s.new('lab')}:: {E()})" if s.labels and not s.bound(names) else E()
        def standard(): return s.standard(E, lambda more: E(names + more), d)
        def c(): z = s.new(); return r.choice([f"(CHOOSE {z} \\in {E()} : {E(names + [z])})", f"{{{z} \\in {E()} : {E(names + [z])}}}", f"{{{E(names + [z])} : {z} \\in {E()}}}", f"[{z} \\in {E()} |-> {E(names + [z])}]", f"(CHOOSE {z} : {E(names + [z])})"])
        return r.choice([let, let, rec, q, c, label, label, standard, lambda: f"({E()} {r.choice(['+', '*', '=', '<', '/\\', '\\/', '=>', '\\in', '..'])} {E()})", lambda: f"({E()} {r.choice(['+', '*', '=', '/\\'])} {E()})", lambda: f"<<{E()}, {E()}>>", lambda: f"(IF {E()} THEN {E()} ELSE {E()})", lambda: f"{E()}[{E()}]", lambda: f"[{E()} EXCEPT ![{E()}] = @ + {E()}]", lambda: f"[a |-> {E()}].a", lambda: f"Print({E()}, {E()})", lambda: f"({E()} :> {E()})", lambda: f"SelectSeq({E()}, LAMBDA y{s.n}x : {E(names + [f'y{s.n}x'])})", lambda: f"(CASE {E()} -> {E()} [] OTHER -> {E()})"])()
    # Every operator of TLC's own modules that has a level rule of its own: the parser goes by its definition there. The ones that
    # take an operator come with a LAMBDA.
    STANDARD = """Seq({0}) Len({0}) Head({0}) Tail({0}) Append({0},{1}) SubSeq({0},{1},{2}) ({0}\\o{1}) SelectSeq({0},LAMBDA {x}:{X}) Cardinality({0}) IsFiniteSet({0}) Print({0},{1})
        PrintT({0}) Assert({0},{1}) TLCGet({0}) TLCSet({0},{1}) ({0}:>{1}) ({0}@@{1}) Permutations({0}) SortSeq({0},LAMBDA {x},{y}:{X}) RandomElement({0}) ToString({0}) TLCEval({0}) (-{0}) ({0}*{1})
        ({0}^{1}) ({0}%{1}) ({0}\\div{1}) ({0}..{1}) ({0}<{1}) ({0}\\geq{1}) ({0}/{1}) IsABag({0}) BagToSet({0}) SetToBag({0}) BagIn({0},{1}) ({0}(+){1}) ({0}(-){1}) BagUnion({0}) ({0}\\sqsubseteq{1})
        SubBag({0}) BagOfAll(LAMBDA {x}:{X},{0}) BagCardinality({0}) CopiesIn({0},{1})""".split("\n")
    STANDARD = [w for line in STANDARD for w in re.findall(r"\S*LAMBDA.*?\}\S*(?:,\S*)?|\S+", line)]

    def standard(s, E, inside, d):
        r = s.r
        form = r.choice([f for f in s.STANDARD if s.reals or "/{1}" not in f])
        x, y = s.new("k"), s.new("k")
        if "Seq({0},L" in form and r.random() < .5:
            # Its members go to the operator: too high for one that primes them.
            return form.replace("{X}", f"({x})' = 1").replace("{x}", x).replace("{y}", y).replace("{0}", f"<<{r.choice([E(), f'({E()})' + chr(39)])}>>")
        return form.replace("{X}", inside([x, x]) if "{x}" in form else "").replace("{x}", x).replace("{y}", y).replace("{0}", E()).replace("{1}", E()).replace("{2}", E())

    @staticmethod
    def bound(names): return any(n[0] in "zmky" and n[1:2].isdigit() for n in names)

    def parameters(s, n, letter="a"):
        """Names of parameters. Mostly the same few ones in every operator, because a check may mix them up."""
        return s.r.sample(["a", "b", "h"], n) if s.few else [s.new(letter) for _ in range(n)]

    def module(s, m, below, hot, inner_of=None):
        """A module with instances of those in below. inner_of: the names and operators of the module around it."""
        r = s.r
        main, inner = m == "T", inner_of is not None
        s.few, s.labels, s.reals = r.random() < .6, r.random() < .4, s.reals if inner else r.random() < .2
        V = ["x", "y"] if main else [f"v{s.new(m)}" for _ in range(r.choice([0, 1, 1, 2]))]
        C = [] if main else [f"c{s.new(m)}" for _ in range(r.randint(0, 2))]
        O = [f"F{s.new(m)}"] if not main and r.random() < .35 else []
        files, extends, L, shown = [], [] if inner else ["Reals" if s.reals else "Integers", "Sequences", "TLC", "Bags", "FiniteSets"], [], []
        declared = lambda V, C, O: ([f"VARIABLES {', '.join(V)}"] if V else []) + ([f"CONSTANTS {', '.join(C + [o + '(_)' for o in O])}"] if C or O else [])
        names, ops = V * 2 + C * 2, [(o, [0]) for o in O]
        L += declared(V, C, O)
        if inner: names, ops = names + inner_of[0], ops + inner_of[1]
        if not inner and r.random() < .3:
            # It extends a module with names and definitions of its own, some of them LOCAL.
            few, e = s.few, f"E{m}"
            Ve, Ce = [f"v{s.new('E')}" for _ in range(r.choice([0, 0, 1]))], [f"c{s.new('E')}" for _ in range(r.randint(0, 2))]
            own, known, lines = Ve * 2 + Ce * 2 or ["2"], [], []
            for i in range(r.randint(1, 3)):
                ps, local = s.parameters(r.choice([0, 0, 1])), r.random() < .5
                f = f"{e}op{i}"
                lines.append(f"{'LOCAL ' if local else ''}{f}{'(' + ', '.join(ps) + ')' if ps else ''} == {s.e(own + ps * 2, known, r.randint(0, 2), hot + .1)}")
                if not local: known.append((f, [0] * len(ps)))
            if r.random() < .15: lines.append(f"THEOREM {s.e(own, known, 1, hot + .1)}")
            files.append({"m": e, "text": "\n".join([f"---- MODULE {e} ----", f"EXTENDS {', '.join(extends)}", *declared(Ve, Ce, []), *lines, "===="]) + "\n"})
            extends.append(e); names += Ve * 2 + Ce * 2; ops += known; shown += known; s.few = few
            V, C = V + ([] if main else Ve), C + ([] if main else Ce)
        names = names or ["2"]
        below = list(below)
        if r.random() < (.12 if inner else .3) and not (inner and inner_of[2]):
            # Modules inside others often have the same name.
            few, labels = s.few, s.labels
            x = s.module("Inner", [], hot, (names, ops, True))
            s.few, s.labels = few, labels
            L += x["text"].rstrip().split("\n"); below += [x, x]

        def instance():
            b, k, ps, w = r.choice(below), s.new("I"), s.parameters(r.randint(0, 2), "q"), []
            labels, s.labels = s.labels, False      # a WITH is in no definition
            for v in b["V"]: w.append(f"{v} <- {r.choice(V) if V and r.random() < .5 else s.e(names + ps * 3, ops, r.randint(0, 2), hot / 2)}")
            for c in b["C"]: w.append(f"{c} <- {r.choice(['([](1 = 2))', '(' + r.choice(names) + ')' + chr(39)]) if b['O'] and r.random() < .3 else s.e((C or ['2']) + ps * 2 + (names if r.random() < .3 else []), ops if r.random() < .4 else [], r.randint(0, 2), hot / 4)}")
            for o in b["O"]:
                same, p = [f for f, a in ops if (a == [0] or len(a) == 1 and r.random() < .3) and "!" not in f], s.new("m")
                if r.random() < .4:
                    # Whether such an operator may be put in depends on what stands below a prime, which the parser forgets in places.
                    h, a = s.new("H"), s.new("a")
                    under = r.choice([f"({a})'", f"ENABLED ({a} = 1)", f"UNCHANGED {a}", a])
                    form = r.choice(["{}", "LET {z} == {} IN {z}", "LET {z} == 1 IN {}", "{z}:: {}", "Taken" + h + "(LAMBDA {z} : {}, 1)", "(IF TRUE THEN {} ELSE 1)"]).replace("{z}", s.new("lab"))
                    before = [f"Taken{h}(G{h}(_), a) == G{h}(a)"] if "Taken" in form else []
                    before.append(f"{h}({a}) == {form.replace('{}', under)}")
                    s.before += before
                    w.append(f"{o} <- {h}")
                    continue
                w.append(f"{o} <- {r.choice(same) if same and r.random() < .5 else f'LAMBDA {p} : ' + s.e([p] * 3 + (C or ['2']) + ps, [], 1, hot / 2)}")
            s.labels = labels
            return f"{k}{'(' + ', '.join(ps) + ')' if ps else ''} == INSTANCE {b['m']}{' WITH ' + ', '.join(w) if w else ''}", [(k, len(ps), f, a) for f, a in b["shown"]]

        def via(i, depth):
            k, n, f, _ = i
            args = [s.e(names, ops, depth, hot / 2) for _ in range(n)]
            return f"{k}{'(' + ', '.join(args) + ')' if n else ''}!{f}"
        for j in range(r.randint(0 if below and not main else 1, 5)):
            f, k = f"{s.new(m)}op{j}", r.random()
            if below and k < .4:
                line, found = instance()
                L += [*s.before, line]; s.before = []
                for x in r.sample(found, min(len(found), 3)):
                    g, saved = s.new("g"), names
                    ps = s.parameters(sum(y == 0 for y in x[3]))
                    names = names + ps
                    path, names, it = via(x, 1), saved, iter(ps)
                    ar = [next(it) if y == 0 else (O[0] if O and y == 1 else f"LAMBDA {', '.join(f'u{s.n}{z}' for z in range(y))} : u{s.n}0") for y in x[3]]
                    L.append(f"{g}{'(' + ', '.join(ps) + ')' if ps else ''} == {path}{'(' + ', '.join(ar) + ')' if ar else ''}{r.choice(['', '', ' + 1'])}")
                    ops.append((g, [0] * len(ps))); shown.append(ops[-1])
                continue
            if below and k < .52:
                # An instance in a LET, of which nothing may be used, or of which there may be nothing to use.
                (line, found), ps = instance(), s.parameters(r.choice([0, 0, 1]))
                L += s.before; s.before = []
                x = r.choice(found) if found and r.random() < .7 else None
                use = "1" if not x or any(x[3]) else f"{via(x, 1)}{'(' + ', '.join(s.e(names, ops, 1, hot) for _ in x[3]) + ')' if x[3] else ''}"
                if ps:
                    # Its WITH has the parameters of the operator, one of which may be an operator.
                    b, higher = r.choice(below), s.new("H")
                    w = [f"{v} <- {r.choice(ps + names)}" for v in b["V"]] + [f"{c} <- {r.choice(ps + (C or ['2']))}" for c in b["C"]] + [f"{o} <- {higher}" for o in b["O"]]
                    line, use = f"{s.new('I')} == INSTANCE {b['m']}{' WITH ' + ', '.join(w) if w else ''}", r.choice(["1", ps[0]])
                    L.append(f"{f}({higher}(_), {ps[0]}) == LET {line} IN {use}"); ops.append((f, [1, 0]))
                else: L.append(f"{f} == LET {line} IN {use}"); ops.append((f, []))
                shown.append(ops[-1])
                continue
            a = r.choice([[], [0], [0, 0], [1, 0], [0], [1]])
            ps = s.parameters(len(a))
            own, taken = [p for p, y in zip(ps, a) if y == 0], [(p, [0]) for p, y in zip(ps, a) if y]
            head = f"{f}{'(' + ', '.join(p + ('(_)' if y else '') for p, y in zip(ps, a)) + ')' if ps else ''}"
            if k > .85 and a and not taken:
                g, two = f + "b", r.random() < .5
                L.append(f"RECURSIVE {f}({', '.join('_' for _ in a)}){f', {g}(_)' if two else ''}")
                # The parser counts the operators without a definition also in a module inside the section.
                if r.random() < .03 and not inner: L += ["---- MODULE Between ----", f"{s.new('H')} == 1", "===="]
                me = ops + [(f, a)] + ([(g, [0])] if two else [])
                L.append(f"{head} == IF {ps[0]} = 0 THEN {s.e(names + own * 2, ops, 1, hot / 2)} ELSE {s.e(names + own * 2, me, 2, hot / 3)}")
                if two: L.append(f"{g}(b) == {s.e(names + ['b'], me, 2, hot / 2)}"); ops.append((g, [0])); shown.append(ops[-1])
            else:
                local = r.random() < .08 and not main
                body = s.e(names + own * 3, ops + taken * 2, r.randint(1, 3), hot)
                if s.labels and r.random() < .3: body = f"{s.new('lab')}:: {body}"
                L.append(f"{'LOCAL ' if local else ''}{head} == {body}")
                if local: ops.append((f, a)); continue
            ops.append((f, a)); shown.append(ops[-1])
        s.labels = False        # a label stands in a definition only
        if r.random() < .15: L.append(f"ASSUME {s.e(C or ['2'], [], r.randint(0, 1), 0)}")
        if r.random() < .15: L.append(f"THEOREM {s.e(names, ops, r.randint(0, 2), hot)}")
        L = [f"---- MODULE {m} ----", *([f"EXTENDS {', '.join(extends)}"] if extends else []), *L, "===="]
        return {"m": m, "V": V, "C": C, "O": O, "shown": shown, "text": "\n".join(L) + "\n", "files": files}


def write(folder, seed):
    r = random.Random(seed)
    maker, below, hot = Maker(r), [], r.choice([0, .03, .08, .15])
    for m in ["C", "B", "A"][-r.randint(1, 3):]: below.append(maker.module(m, below, hot))
    folder.mkdir(parents=True)
    for x in [*below, maker.module("T", below, hot)]:
        for y in [x, *x["files"]]: (folder / f"{y['m']}.tla").write_text(y["text"])


def theirs(folders, out, jobs):
    """{folder: (whether TLC's parser refuses it, its first error)}"""
    classes = out / "classes"
    classes.mkdir(exist_ok=True)
    subprocess.run([T / "jdk/bin/javac", "-nowarn", "-d", classes, "-cp", T / "tla2tools.jar", HERE / "Levels.java"], check=True, capture_output=True)

    def some(k):
        names = out / f"folders-{k}.txt"
        names.write_text("\n".join(map(str, folders[k::jobs])))
        p = subprocess.run([T / "jdk/bin/java", "-Xmx1g", "-XX:+UseSerialGC", "-XX:TieredStopAtLevel=1", "-cp", f"{T}/tla2tools.jar:{T}/CommunityModules-deps.jar:{classes}",
                            "Levels", names, T / "tlapm-library"], capture_output=True, text=True, errors="replace")
        return [line.split("\t") for line in p.stdout.splitlines()]
    with ThreadPoolExecutor(jobs) as pool:
        return {Path(c[0]): (c[1] == "1", c[2]) for part in pool.map(some, range(jobs)) for c in part if len(c) == 3}


def plant(out, jobs, folders):
    """Every mistake has to make the parser refuse something else than TLC's parser, in a spec of semantics/ or in a random module."""
    import compiled
    folder = out / "faults"
    for part in ("src", "tools", "modules"): shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    shutil.copy(HERE / "parser/parser.blood", folder)
    if (REPO / ".cache").exists(): (folder / ".cache").symlink_to(REPO / ".cache")
    if missing := compiled.faulty(folder, FAULTS): sys.exit("\n".join(missing))
    program = folder / "parser.blood"
    program.write_text(program.read_text().replace("fn fault(a: &str) {}", "fn fault(a: &str) { let p: i64 = keep(a); let mut i: i64 = 0; @unsafe { mem.FAULT = 0; while i < str_len(a) { mem.FAULT = mem.FAULT * 10 + ldb(p + i) - 48; i = i + 1; } } }"))
    p = subprocess.run([*os.environ.get("BLOOD_SLOT", "").split(), "bash", "build.sh", folder / "parser", "parser.blood"], cwd=folder, capture_output=True, text=True)
    if p.returncode: sys.exit(f"the parser does not build: {(p.stdout + p.stderr)[-600:]}")
    status = lambda f, *more: subprocess.run([folder / "parser", f, "T", T / "tlapm-library", *more], capture_output=True).returncode
    specs = sorted(f.parent for f in (HERE / "semantics").glob("*/T.tla"))
    missed = 0
    with ThreadPoolExecutor(jobs) as pool:
        right = {f: c for f, c in zip(specs + folders, pool.map(status, specs + folders))}
        for i, fault in enumerate(FAULTS):
            found = [[f for f, c in zip(some, pool.map(lambda f: status(f, str(i)), some)) if c != right[f]] for some in (specs, folders)]
            missed += not any(found)
            print(f"{'fine   ' if any(found) else 'MISSED '} {fault[0]}: {len(found[0])} specs ({', '.join(f.name for f in found[0][:2]) or 'NONE'}), {len(found[1])} random modules", flush=True)
    return 1 if missed else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program", type=Path)
    p.add_argument("--count", type=int, default=4000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--folders", type=Path, nargs="+")
    p.add_argument("--faults", action="store_true")
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--out", type=Path, default=HERE / "out/levels")
    a = p.parse_args()
    out, program = a.out.resolve(), a.program.resolve()
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    if a.folders: folders = sorted({f.parent.resolve() for x in a.folders for f in x.rglob("T.tla")})
    else:
        folders = [out / f"specs/{i:07}" for i in range(a.seed, a.seed + a.count)]
        for i, f in enumerate(folders): write(f, a.seed + i)
    if a.faults: return plant(out, a.jobs, folders)
    # Behind the parser this config is an error with status 151, so 150 is only the parser.
    config = out / "none.cfg"
    config.write_text("INIT NoSuchInit\nNEXT NoSuchNext\n")

    def ours(f):
        r = subprocess.run([program, f"-DTLA-Library={T}/tlapm-library", "-config", config, "T.tla"], cwd=f, capture_output=True, text=True, errors="replace", timeout=30)
        return r.returncode, r.stdout
    want = theirs(folders, out, a.jobs)
    with ThreadPoolExecutor(a.jobs) as pool: got = dict(zip(folders, pool.map(ours, folders)))
    wrong = 0
    for f in folders:
        refused, why = want.get(f, (None, "TLC's parser gave no answer"))
        status, text = got[f]
        if refused is None or refused != (status == 150) or status < 0:
            wrong += 1
            if wrong <= 20: print(f"{f}: TLC's parser {'refuses' if refused else 'accepts'} it, we end with {status}: {(why if refused else ' '.join(text.split())[-200:])[:260]}")
    levels = sum(bool(refused and re.search(r"evel|primed|Leibniz|not of form|both temporal", why)) for refused, why in want.values())
    print(f"{len(folders)} specs, {sum(w[0] for w in want.values())} refused by TLC's parser, {levels} of them for a level; {wrong} with a difference")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
