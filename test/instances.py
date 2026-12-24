#!/usr/bin/env python3
"""Compare random specs with instances with TLC: python3 test/instances.py --checker bin/blood-tla [--count 500] [--seed 1] [--only-write]

There are four kinds: instances in instances with LET, EXCEPT, LAMBDA, CHOOSE, recursion and Print in them and in their WITH; actions and
properties that go through instances; calls with up to three parameters whose values are printed, also from a VIEW, a CONSTRAINT and
invariants; and EXCEPT with arguments that fit and that do not, where the program may answer "unsupported". $TLC_ANSWERS keeps TLC's answers, as for the other tests. TLC refuses some of them, and there the program has to refuse too. --only-write leaves the specs in OUT/specs, for opened.py and driver.py.
"""
import random
import shutil
import sys

from common import arguments, compare_all, judge, run, start, tlc_command


LEVELS = {"T": ["x", "y"], "M1": ["c", "u"], "M2": ["c", "d"], "M3": ["c", "e"]}
class Nested:
    """Instances in instances in instances, whose names are the same on purpose. T has x and y, M1 is opened as I(p) and J, M2 in M1 as
    K(p) and L, M3 in M2 as N(p). Every value is a small number. Some of the specs print."""
    def __init__(s, r):
        s.r = r; s.prints = r.random() < 0.4; s.n = 0; s.const = r.random() < 0.45
        # What constant definitions print before the search is a known difference, see section 19 of docs/engine.md. A definition of a
        # module can be constant in one instance and not in another. So only T prints, in what it calls and in the WITH of I(p).
        if s.const: s.prints = False
    def lam(s): s.last = s.fresh(); return s.last
    def fresh(s): s.n += 1; return f"z{s.n}"
    def num(s, names, d, m, at=False):
        """An expression whose value is a number; names are those in scope, m the module."""
        r = s.r
        if d <= 0: return r.choice(names + ["1", "2"] + (["@"] if at else []))
        e = lambda k=1, more=(): s.num(names + list(more), d - k, m, at)
        def let():
            z = s.fresh(); return f"(LET {z} == {e()} IN {s.num(names + [z, z], d - 1, m, at)})"
        def letop():
            z, a = s.fresh(), s.fresh(); return f"(LET {z}({a}) == {s.num(names + [a], d - 1, m, at)} IN {z}({e()}) + {z}({e(2)}))"
        def ch():
            z = s.fresh(); return f"(CHOOSE {z} \\in 0..12 : {z} >= ({e()}) % 7)"
        def fn():
            z = s.fresh(); return f"[{z} \\in 0..3 |-> {e(1, [z])}][({e(2)}) % 4]"
        def ex():
            return f"[<<{e(2)}, {e(2)}>> EXCEPT ![1] = {s.num(names, d - 1, m, True)}, ![2] = @ + {s.num(names, d - 2, m, True)}][{r.choice('12')}]"
        def q():
            z = s.fresh(); return f"(IF {r.choice(['\\A', '\\E'])} {z} \\in 0..2 : ({e(1, [z])}) % 3 {r.choice(['=', '#', '<'])} {z} THEN {e(2)} ELSE {e(2)})"
        def card():
            z = s.fresh(); return f"(IF {e()} \\in {{{e(1, [z])} : {z} \\in 0..2}} THEN 1 ELSE {e(2)})"
        def call():
            if m == 'M3x': return f"(({e()} * 3 + {e(2)}) % 8)"
            a = e(); b = s.num(names, d - 2, m, at)
            opts = [f"{r.choice(['Op', 'Op2', 'Up'])}({a})", "Val", f"Ap(LAMBDA {s.lam()} : {s.num(names + [s.last], d - 1, m, at)}, {b})", f"Rec(({a}) % 4)", f"Fun[({a}) % 3]"]
            own = m != "T"
            pre = {"T": ["I({})!", "I({})!", "J!", "I({})!K({})!", "I({})!L!", "J!K({})!"], "M1": ["K({})!", "K({})!", "L!", "K({})!N({})!"], "M2": ["N({})!", "N({})!"], "M3": []}[m]
            if own and (not pre or r.random() < 0.35): pre = [""]
            p = r.choice(pre)
            while "{}" in p: p = p.replace("{}", s.num(names, d - 2, m, at), 1)
            if own and p == "": opts[3:4] = []                     # no endless recursion
            if own and p == "": opts = [o for o in opts if s.allowed(o)]
            return "(" + p + r.choice(opts or ["Val"]) + ")" if p or s.allowed("Val") else "1"
        def pr(): return f'Print(<<"{m}", {r.randint(0, 99)}>>, {e()})' if s.prints and m == "T" else e()
        def opened():
            """An instance in a LET, with an @ in its WITH or a Print, whose operators are used more than once."""
            if m != "T" or s.const: return ex()
            i, w = s.fresh().upper(), lambda k, a: s.num(names, k, "M3x", a)
            if r.random() < .5:
                p, y = s.fresh(), r.choice([True, False])
                return (f"[<<{e(2)}, 3>> EXCEPT ![1] = (LET {i}({p}) == INSTANCE M1 WITH c <- {r.choice(['@', '@ + ' + p, w(1, True)])}, u <- {w(1, y)} IN "
                        f"[<<{e(2)}, 100>> EXCEPT ![{r.choice('12')}] = {i}({r.choice(['1', '@'])})!{r.choice(['Val', 'Op(1)', 'Op2(@)', f'Ap(LAMBDA zz{s.n} : zz{s.n} + @, 1)'])} + {r.choice(['0', '@'])}][{r.choice('12')}])][1]")
            c = f'Print(<<"L", {r.randint(0, 9)}>>, {w(1, False)})' if s.prints else w(1, False)
            return f"(LET {i} == INSTANCE M1 WITH c <- {c}, u <- {w(1, False)} IN {i}!{r.choice(['Val', 'Op(1)', 'Fun[1]'])} + {i}!{r.choice(['Val', 'Op2(2)', 'Rec(1)'])})"
        f = r.choice([let, letop, ch, fn, ex, q, card, pr, opened, opened, opened] + [call] * 9 + [lambda: f"({e()} + {e()})"] * 3 + [lambda: f"(({e()} * 2 + {e(2)}) % 9)"])
        return f()
    order = ["Val", "Op(", "Op2(", "Up(", "Ap(", "Fun["]
    limit = 0
    def allowed(s, o): return any(o.startswith(k) for k in s.order[:s.limit])
    def module(s, m, inner):
        r = s.r; own = LEVELS[m]; L = [f"---- MODULE {m} ----", "EXTENDS Integers, TLC", f"{'CONSTANTS' if s.const else 'VARIABLES'} {', '.join(own)}"] + (["CONSTANT F(_)"] if s.const else [])
        s.limit = 0
        if inner:
            i, names = inner
            for k, ps in names:
                ns = own + ps
                keep = s.prints; s.prints = s.prints and bool(ps)
                w = [f"{v} <- {s.num(ns, r.randint(0, 2), 'M3x', False)}" for v in LEVELS[i]]
                s.prints = keep
                f = r.choice(["F", "LAMBDA aa : F(aa) + 1", f"LAMBDA aa : (aa + {r.choice(ns)}) % 5", "LAMBDA aa : F((aa + " + r.choice(ns) + ") % 6)"])
                L.append(f"{k}{'(' + ', '.join(ps) + ')' if ps else ''} == INSTANCE {i} WITH {', '.join(w)}{', F <- ' + f if s.const else ''}")
        for k, head, ns in [("Val", "Val", own), ("Op(", "Op(p)", own + ["p", "p"]), ("Op2(", "Op2(a)", own + ["a"]), ("Up(", "Up(p)", own + ["p"]), ("Ap(", "Ap(G(_), a)", own + ["a"]), ("Fun[", "Fun[i \\in 0..2]", own + ["i"])]:
            b = s.num(ns, r.randint(1, 3), m, False)
            if k == "Ap(": b = f"G({b}) + G({r.choice(ns)})"
            if k == "Up(": b = f"{'F' if s.const else ''}({b}) + {r.choice(ns)}"
            L.append(f"{head} == ({b}) % 11"); s.limit += 1
        L += ["RECURSIVE Rec(_)", f"Rec(n) == IF n <= 0 THEN {r.choice(own)} ELSE ({r.choice((['F'] if s.const else []) + ['Op', 'Up'])}(Rec(n - 1)) + {r.choice(own + ['n'])}) % 11"]
        return L + ["===="]
    def spec(s, d):
        r = s.r; d.mkdir(parents=True)
        num = lambda ns, k: (f"x + y * {s.num([n for n in ns if n not in 'xy' and n != 'q'] + ['K'], k, 'T')}" if s.const else s.num(ns, k, 'T'))
        mods = {"M3": s.module("M3", None), "M2": s.module("M2", ("M3", [("N", ["p"])])), "M1": s.module("M1", ("M2", [("K", ["p"]), ("L", [])]))}
        T = ["---- MODULE T ----", "EXTENDS Integers, TLC", "VARIABLES x, y", "CONSTANT K", "Dbl(a) == (a * 2 + K) % 7"]; S = ["K"] if s.const else ["x", "y"]
        for k, ps in [("I", ["p"]), ("J", [])]:
            ns = S + ps
            pr = lambda v: f'Print(<<"{k}{v}", {ps[0] if ps else 0}>>, {s.num(ns, 1, "M3x")})' if s.prints and ps and r.random() < 0.6 else s.num(ns, r.randint(0, 2), "M3x")
            T.append(f"{k}{'(p)' if ps else ''} == INSTANCE M1 WITH c <- {pr('c')}, u <- {pr('u')}" + (f", F <- {r.choice(['Dbl', 'LAMBDA aa : (aa + ' + r.choice(ns) + ') % 5'])}" if s.const else ''))
        prime = r.random() < 0.4
        T.append("Init == x = 0 /\\ y = 0")
        a = [f"x' = ({num(['x', 'y'], 3)}) % 4 /\\ y' = ({num(['x', 'y'], 3)}) % 3",
             f"\\E p \\in 0..1 : x' = ({num(['x', 'y', 'p', 'p'], 3)}) % 4 /\\ y' = p",
             f"\\E p \\in {{0, 2}} : LET q == {num(['x', 'p'], 2)} IN x' = q % 4 /\\ y' = (q + {num(['y', 'p', 'q'], 2)}) % 3"]
        r.shuffle(a); a = a[:r.randint(1, 2)]
        guard = ""
        if prime: guard = f" /\\ ({num(['x', 'y'], 2)})' # {r.randint(0, 9)}"
        T.append("Next == (" + ") \\/ (".join(a) + ")" if not guard else "Next == (" + ") \\/ (".join(q + (guard if "LET" not in q else "") for q in a) + ")")
        T.append(f"Inv == ({num(['x', 'y'], 3)}) # {r.randint(0, 14)}")
        T.append(f"En == ENABLED (x' = {num(['x', 'y'], 2)} /\\ y' = x' /\\ x' < 6) \\/ x < 9")
        T.append("====")
        cfg = ["INIT Init", "NEXT Next", "CHECK_DEADLOCK FALSE", "CONSTANT K = 2"] + (["INVARIANT Inv"] if r.random() < 0.6 else []) + (["INVARIANT En"] if r.random() < 0.4 else [])
        for m, t in {**mods, "T": T}.items(): (d / f"{m}.tla").write_text("\n".join(t) + "\n")
        (d / "T.cfg").write_text("\n".join(cfg) + "\n")


def actions(r, d):
    """Actions, guards, UNCHANGED, primes, ENABLED, fairness and properties that go through instances with a WITH for each variable."""
    d.mkdir(parents=True); C = r.choice; live = r.random() < 0.5
    e = lambda ns: C([C(ns), C(ns), f"({C(ns)} + {C(ns)})", f"({C(ns)} * 2 + {C(ns)}) % 3", f"(LET z == {C(ns)} IN z + z)", f"[<<{C(ns)}, 1>> EXCEPT ![1] = @ + {C(ns)}][1]", f"(IF {C(ns)} = {C(ns)} THEN {C(ns)} ELSE 1)", f"(CHOOSE z \\in 0..9 : z = {C(ns)} + 1)"])
    # M: v and w are variables that the actions may set; c is only read. t is a tuple of both.
    def module(name, inner):
        L = [f"---- MODULE {name} ----", "EXTENDS Integers", "VARIABLES v, w, c", "vars == <<v, w>>", "both == <<vars, c>>"]
        if inner:
            L.append(f"K(p) == INSTANCE N WITH v <- {C(['v', 'w'])}, w <- {C(['w', 'v', '<<v, w>>'])}, c <- {e(['c', 'p', 'v', 'w'])}")
        o = ["c", "v", "2"]; w_ok = name == "M"
        L += [f"Get(a) == ({e(['a', 'c', 'v'])}) % 3", f"Set(a) == v' = ({e(['a', 'c'])}) % 3",
              f"Keep == {C(['UNCHANGED w', 'UNCHANGED <<w>>', 'UNCHANGED <<w, w>>', chr(119) + chr(39) + ' = w'])}",
              f"KeepAll == {C(['UNCHANGED vars', 'UNCHANGED <<v, w>>', 'UNCHANGED <<vars, v>>', '[FALSE]_vars'])}",
              f"Act(p) == {C(['', 'c # p /\\ ', 'Get(p) # 1 /\\ ', 'ENABLED Set(p) /\\ '])}Set({C(['p', 'c', 'Get(p)'])}) /\\ Keep",
              f"Swap(p) == {C(['Get(p) < 2', 'c < 3', 'TRUE'])} /\\ Set(p + 1) /\\ {C(['Keep', 'Keep /\\ v # 9', 'w = w /\\ Keep'])}",
              f"En(p) == {C(['ENABLED Act(p)', 'ENABLED <<Act(p)>>_vars', 'ENABLED (Set(p) /\\ v\' # v)', 'ENABLED (Act(p) /\\ c\' = c)', 'ENABLED [Swap(p)]_v'])}",
              f"Pr(p) == {C(['Get(p)\' = Get(p)', 'c\' = c', '[Act(p)]_vars', '(v\' = v) \\/ Get(p)\' # 5', '<<Act(p)>>_v => v # v\''])}",
              "Fair(p) == " + C(["WF_vars(Act(p))", "SF_vars(Act(p))", "WF_v(Act(p) \\/ Swap(p))", "WF_vars(Act(p) /\\ c' = c)"]),
              "Go(p) == " + C(["[]<>(v = Get(p))", "<>[](c = v) \\/ []<>(v # p)", "(v = p) ~> (v = 0)", "[][Act(p)]_vars", "[]<><<Act(p)>>_vars", "[]<>(ENABLED Act(p))"])]
        return L + ["===="]
    I = f"INSTANCE M WITH v <- {{}}, w <- {{}}, c <- {{}}"
    sv = lambda ns: I.format(*C([("x", "y"), ("y", "x"), ("x", "<<y, x>>"), ("x", "y")]), e(ns))
    T = ["---- MODULE T ----", "EXTENDS Integers", "VARIABLES x, y", "vars == <<x, y>>", f"I(p) == {sv(['x', 'y', 'p', 'p'])}", f"J == {sv(['x', 'y', '1'])}", "Init == x = 0 /\\ y = 0"]
    p = lambda: C(["I({})!", "I({})!", "J!", "I({})!K({})!", "J!K({})!"]).replace("{}", C(["p", "1", "0"]), 1).replace("{}", C(["p", "x", "1"]))
    a = lambda: C([f"{p()}Act({C(['p', '1', 'x'])})", f"{p()}Swap({C(['p', '1'])})", f"{p()}Act(p)"])
    guards = lambda: C(["", "", f"{p()}Get(p) # 1 /\\ ", f"{p()}En(p) /\\ ", "p <= 1 /\\ "])
    after = lambda: C(["", "", "", f" /\\ {p()}Pr(p)", f" /\\ ({p()}Get(p))' # 2"])
    full = lambda q: f"({guards()}{q}{after()})"
    alts = [full(a()) for _ in range(r.randint(1, 3))] + [f"(x' = (x + p) % 3 /\\ y' = {p()}Get(p){after()})"] * (r.random() < .7) + [f"({p()}KeepAll)"] * (r.random() < .3)
    T.append("Next == \\E p \\in " + C(["0..1", "{0, 1}", "{1, 2}"]) + " : " + " \\/ ".join(alts))
    T.append("Inv == \\A p \\in 0..1 : " + C([f"{p()}En(p) \\/ x < {C('123')}", f"{p()}Get(p) # {C('0125')}", f"ENABLED {a()}", "TRUE"]))
    T.append(f"Spec == Init /\\ [][Next]_vars" + (f" /\\ {C(['WF_vars(Next)', '(' + chr(92) + 'A p ' + chr(92) + 'in 0..1 : ' + p() + 'Fair(p))', 'J!Fair(1)', 'I(1)!Fair(0)'])}" if live else ""))
    T.append(f"Prop == {C(['', chr(92) + 'A p ' + chr(92) + 'in 0..1 : '])}" + (f"{p()}Go(p)" if False else C(["J!Go(1)", "I(1)!Go(1)", "J!K(1)!Go(0)", "[][\\A p \\in 0..1 : " + p() + "Pr(p)]_vars"])))
    T.append("====")
    cfg = ["SPECIFICATION Spec", "CHECK_DEADLOCK FALSE"] + (["INVARIANT Inv"] if r.random() < .5 else []) + (["PROPERTY Prop"] if live or r.random() < .3 else [])
    for n, t in (("T", T), ("M", module("M", True)), ("N", module("N", False))): (d / f"{n}.tla").write_text("\n".join(t) + "\n")
    (d / "T.cfg").write_text("\n".join(cfg) + "\n")


def calls(r, d):
    """One to three nested instances with one to three parameters each, whose operators have LET operators and use themselves. They are called in
    Next, in invariants that print the values, in a CONSTRAINT, a VIEW and a property of steps."""
    d.mkdir(parents=True)
    C = r.choice

    def e(names, ops, depth=0):
        """A number. ops: [(name, how many arguments)]"""
        k, E = r.random(), lambda more=(): e(names + list(more), ops, depth + 1)
        new = lambda letter: f"{letter}{r.randint(100, 9999)}{depth}"
        if depth > 3 or k < .30: return C(names + [str(r.randint(0, 3))])
        if k < .50: return f"({E()} {C('+-*')} {E()})"
        if k < .68 and ops: o, a = C(ops); return f"{o}({', '.join(E() for _ in range(a))})"
        if k < .78: v, a, b = new("l"), f"a{depth}", f"b{depth}"; return f"(LET {v}({a}, {b}) == {E([a, b])} IN {v}({E()}, {E()}) + {v}(1, {E()}))"
        if k < .84: v = new("z"); return f"(LET {v} == {E()} IN {v} + {v})"
        if k < .90: v = new("q"); return f"(IF \\E {v} \\in 0..2 : {v} > {E([v])} THEN {E()} ELSE {E()})"
        if k < .95: v = new("f"); return f"[{v} \\in 0..2 |-> {E([v])}][{r.randint(0, 2)}]"
        return f"Ap(LAMBDA m{depth} : {E([f'm{depth}'])}, {E()})"

    ap, inner = "Ap(Op(_), v) == Op(v) + Op(1)", None
    for level in range(C([1, 2, 2, 3]), 0, -1):
        names, body, ops = ["c", "d"], [], []
        if inner:
            ps = C([["p"], ["p", "q"], ["q", "p"], ["p", "q", "s"]])
            body.append(f"K({', '.join(ps)}) == INSTANCE {inner[0]} WITH c <- {e(names + ps, [], 1)}, d <- {e(names + ps, [], 1)}")
            for i, (o, a) in enumerate(inner[1]):
                xs = [f"x{j}" for j in range(a)]
                body.append(f"X{i}({', '.join(xs)}) == K({', '.join(e(names + xs, [], 2) for _ in ps)})!{o}({', '.join(xs)})")
                ops.append((f"X{i}", a))
        body.append(f"Rec(n, y) == IF n <= 0 THEN {e(names + ['y'], ops, 1)} ELSE LET g(u) == {e(names + ['u', 'y', 'n'], ops, 2)} IN g(n) - Rec(n - 1, g(y) % 3)")
        shown = []
        for i in range(r.randint(1, 3)):
            a = r.randint(1, 2)
            xs = r.sample(["a", "b", "p", "q"], a) if r.random() < .5 else ["a", "b"][:a]
            body.append(f"O{i}({', '.join(xs)}) == ({e(names + xs, ops)}) % 11")
            shown.append((f"O{i}", a)); ops.append((f"O{i}", a))
        if r.random() < .6: body.append(f"O9(a) == Rec(a % 3, {e(names + ['a'], ops, 2)}) % 7"); shown.append(("O9", 1))
        (d / f"M{level}.tla").write_text("\n".join([f"---- MODULE M{level} ----", "EXTENDS Integers", "VARIABLES c, d", ap, "RECURSIVE Rec(_, _)", *body, "===="]) + "\n")
        inner = f"M{level}", shown
    ps = C([["p", "q"], ["p"], ["q", "p", "s"]])

    def call(*more):
        ns, (o, a) = ["x", "y", *more], C(inner[1])
        return f"I({', '.join(e(ns, [], 2) for _ in ps)})!{o}({', '.join(e(ns, [], 2) for _ in range(a))})"
    step = C([lambda: f"x' = {call()} % 5 /\\ y' = (y + 1) % 3", lambda: f"\\E k \\in 0..2 : x' = {call('k')} % 5 /\\ y' = {call('k')} % 3", lambda: f"y' = (y + 1) % 4 /\\ x' = IF {call()} > 2 THEN 0 ELSE x + 1 - x"])()
    (d / "T.tla").write_text("\n".join(["---- MODULE T ----", "EXTENDS Integers, TLC", "VARIABLES x, y", ap,
        f"I({', '.join(ps)}) == INSTANCE M1 WITH c <- {e(['x', 'y'] + ps, [], 1)}, d <- {e(['x', 'y'] + ps, [], 1)}", "Init == x = 0 /\\ y = 1", f"Next == {step}", "Spec == Init /\\ [][Next]_<<x, y>>",
        f"Shown == PrintT(<<x, y, {call()}, {call()}>>)", f"Never == \\A p \\in 0..1 : {call('p')} # 12", f"Small == x \\in -9..9 /\\ {call()} # 13",
        f"View == <<x, y, {call()}>>", f"Steps == [][{call()} # 14]_<<x, y>>", "===="]) + "\n")
    (d / "T.cfg").write_text("SPECIFICATION Spec\nCHECK_DEADLOCK FALSE\nINVARIANTS Shown Never\nCONSTRAINT Small\n" + ("VIEW View\n" if r.random() < .3 else "") + ("PROPERTY Steps\n" if r.random() < .4 else ""))



def excepts(r, d):
    """EXCEPT with keys that fit and keys that do not, on all that TLC makes functions with, in every place where a spec works something out."""
    d.mkdir(parents=True)
    C = r.choice
    made = ["[a |-> 1]", "[a |-> 1, b |-> 2]", "<<1>>", "<<1, 2>>", "<<>>", "[i \\in {1} |-> i]", "[i \\in {1, 2} |-> i]", "[i \\in 1..2 |-> i]", '[i \\in {"a"} |-> 1]', "[i \\in 1..0 |-> i]", "[i \\in {} |-> i]", '("a" :> 1)', "(1 :> 1)",
            "[i \\in {m} |-> 1]", "[i \\in {m, t_1} |-> 1]", "SetToBag({1, 2})", '[i \\in 1..2, j \\in {1, 2} |-> i]', "Append(<<1>>, 2)", "[i \\in {2, 3} |-> i]"]
    # Mostly one way to make a function in a spec: with several it may not be known here how a value was made.
    kinds = [C(made)] * 3 + ([C(made)] if r.random() < .3 else [])
    key = lambda: C(["m", "m", "m", "1", "2", '"a"', "t_1", "<<1, 1>>"])
    update = lambda: C([f"![{key()}] = {C(['2', '@', '7'])}"] * 5 + ["!.a = 3"])
    value = lambda f=None: f"[{f or C(kinds)} EXCEPT {', '.join(update() for _ in range(C([1, 1, 2, 3])))}]"
    place = C(["assume", "init", "next", "invariant", "constant", "constraint", "instance"])
    L = ["---- MODULE T ----", "EXTENDS Integers, Sequences, TLC" + C([", Bags", ""] if "Bag" not in "".join(kinds) else [", Bags"]), "CONSTANTS m, t_1", "VARIABLE x"]
    if r.random() < .2: L.append(f"Unused == {C(made[:15])}")
    if place == "assume": L.append(f"ASSUME {C(['', 'Named == '])}{value()} {C(['=', '#'])} {C(kinds)}")
    if place == "constant": L.append(f"Known == {value()}")
    if place == "instance":
        L.append("I == INSTANCE M WITH c <- m")
        (d / "M.tla").write_text(f"---- MODULE M ----\nEXTENDS Integers, Sequences, TLC{', Bags' if 'Bag' in ''.join(kinds) else ''}\nCONSTANT c\nOp(f) == [f EXCEPT ![c] = 5]\n====\n")
    L.append(f"Init == x = {value() if place == 'init' else 'Known' if place == 'constant' else C(kinds)}")
    L.append(f"Next == x' = {value(C(['x', None])) if place == 'next' else 'I!Op(x)' if place == 'instance' else 'x'}")
    L += [f"Inv == {value('x')} # 0 \\/ TRUE" if place == "invariant" else "Inv == TRUE", f"Con == {value('x')} = {value('x')}" if place == "constraint" else "Con == TRUE", "===="]
    (d / "T.tla").write_text("\n".join(L) + "\n")
    (d / "T.cfg").write_text("INIT Init\nNEXT Next\nINVARIANT Inv\nCONSTRAINT Con\nCONSTANTS m = m t_1 = t_1\n")


def main():
    p = arguments(__doc__, timeout=60)
    p.add_argument("--count", type=int, default=500)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--kinds", default="nested,actions,calls,excepts")
    p.add_argument("--only-write", action="store_true")
    args = p.parse_args()
    start(args)
    specs = args.out / "specs"
    shutil.rmtree(specs, ignore_errors=True)
    for i in range(args.seed, args.seed + args.count):
        r = random.Random(i)
        kinds = args.kinds.split(",")
        kind = kinds[i % len(kinds)]
        {"nested": lambda f: Nested(r).spec(f), "actions": lambda f: actions(r, f), "calls": lambda f: calls(r, f), "excepts": lambda f: excepts(r, f)}[kind](specs / f"{kind}_{i:06}")
    if args.only_write: return 0

    def check(name):
        folder = specs / name
        want, got = run(tlc_command(500), folder, "T.cfg", "T.tla", 60), run(args.command, folder, "T.cfg", "T.tla", args.timeout, args.memory_gb)
        (folder / "tlc.txt").write_text(want.text)
        (folder / "output.txt").write_text(got.text)
        row = judge(name, want, got, folder, "T.tla", "T.cfg")
        # The program may say that it cannot tell what TLC does here, but never give another answer.
        if row["fail"] and name.startswith("excepts") and "unsupported: TLC refuses an EXCEPT" in got.text:
            unsure.append(name)
            row["notes"], row["fail"] = [f"unsupported here: {'; '.join(row['fail'])}"], []
        return row

    unsure = []
    status = compare_all(sorted(d.name for d in specs.iterdir()), check, args)
    print(f"{len(unsure)} of them only because the program says that it does not support the EXCEPT")
    return status


if __name__ == "__main__":
    sys.exit(main())
