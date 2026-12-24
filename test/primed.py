#!/usr/bin/env python3
"""Compare random specs whose operators put a prime on what they are given with TLC: python3 test/primed.py --checker bin/blood-tla [--count 500] [--seed 1] [--only-write]

With G(p) == p' an argument is read in the next state, though no prime stands at the call. This can go wrong where the compiler decides by the text
what an expression reads: a value that is remembered for too few variables, a function that is written for one caller and used by another, an
instance's own variable inside ENABLED that is taken for the constant in its WITH. So each value goes through several operators, some of which
use themselves, get an operator or a LAMBDA, name the value in a LET, or build a set or function that the compiler leaves to the evaluator.
The values go into a variable, a guard, a property of steps, and an ENABLED or a fairness condition of an instance. $TLC_ANSWERS keeps TLC's answers.
"""
import random
import shutil
import sys

from common import arguments, compare_all, judge, run, start, tlc_command


def operators(r, own):
    """Definitions, and the names of those that take a number and prime it. own: the variables that may be primed by name."""
    C, L, new = r.choice, ["Ap(Op(_), p) == Op(p)", "Pa(Op(_), p) == (Op(p))'", "Same(p) == p"], ["Same"]
    L += [f"B0(p) == {C(['p' + chr(39), '(p + 1)' + chr(39), 'p' + chr(39) + ' + p'])}",
          f"B1(p) == IF {C(['UNCHANGED p', 'UNCHANGED <<p, p>>', '[FALSE]_p', '<<TRUE>>_p', '<<TRUE>>_<<p>>'])} THEN 1 ELSE 2"]
    primes = ["B0", "B0", "B1"]
    L.append(f"B2(p) == {C(own)}' + p"); primes.append("B2")
    for i in range(r.randint(2, 5)):
        n, g = f"C{i}", C(primes)
        arg = C(["p", "p", "p + 0", "Same(p)", f"(LET w{i} == p IN w{i})", f"(IF p = 0 THEN p ELSE p)"])
        call = C([f"{g}({arg})", f"Ap({g}, {arg})", f"Ap(LAMBDA r{i} : {g}(r{i}), {arg})", f"Ap(LAMBDA r{i} : r{i}', {arg})", f"Pa(Same, {arg})", f"Pa(LAMBDA r{i} : r{i} + 1, {arg})"])
        form = r.randint(0, 9)
        if form <= 1: L.append(f"{n}(p) == {call}")
        elif form <= 4: L.append(f"{n}(p) == {C(['CHOOSE v{0} \\in DOMAIN ({1} :> 1) : TRUE', 'Cardinality(DOMAIN ({1} :> 1) \\cap {{0, 1}})', '(CHOOSE v{0} \\in BagToSet(SetToBag({{{1}}})) : TRUE)', '(({1} :> 1) @@ (0 :> 2))[0]', '(3 :> {1})[3]']).format(i, call)}")
        elif form <= 7: # uses itself; TLA+ allows no prime on its parameters, only on a variable. The way that primes comes first or last
            v = C(own); last = C([f"{C(primes)}({v})", f"{C(primes)}({v} + 0)", f"{v}'", f"Ap({C(primes)}, {v})", v])
            L += [f"RECURSIVE {n}r(_)", f"{n}r(k) == " + C([f"IF k <= 0 THEN {last} ELSE {n}r(k - 1)", f"IF k > 0 THEN {n}r(k - 1) ELSE {last}", f"IF k <= 0 THEN {last} ELSE {n}r(k - 1) + {C([v, 'k', '1'])}"])]
            L.append(f"{n}(p) == {C([n + 'r(p)', n + 'r(1)', n + 'r(2) + p', '(' + n + 'r(p))' + chr(39) if last == v else n + 'r(p + 1)'])}")
        elif form == 8: L.append(f"{n}(p) == LET h{i}(q) == {C(primes)}(q) t{i} == {call} IN h{i}({arg}) + t{i}")
        else: L.append(f"{n}(p) == Cardinality({{v{i} \\in 0..2 : v{i} <= {call}}})")
        primes += [n, n]
    return L, primes


def spec(r, d):
    d.mkdir(parents=True)
    C = r.choice
    ops, names = operators(r, ["a", "b"])
    argument = lambda ns: C([C(ns), C(ns), C(ns), f"{C(ns)} + 0", f"{C(ns)} + {C(ns)}", f"(LET t == {C(ns)} IN t)", "1"])
    value = lambda names, ns: C([f"{C(names)}({argument(ns)})", f"{C(names)}({argument(ns)})", f"({C(names)}({argument(ns)}) + {C(names)}({argument(ns)}))"])
    sets = C([["a' = 1", "b' = b"], ["a' = 1", "b' = 1"], ["a' \\in 0..1", "b' = a"], ["a' = 1 - a", "UNCHANGED b"], ["a' = b", "b' = a"]])
    step = " /\\ ".join([*sets, f"{value(names[2:], ['a', 'b'])} {C(['=', '#', '>', '='])} {r.randint(0, 3)}"])
    A = ["---- MODULE A ----", "EXTENDS Integers, TLC, FiniteSets, Bags", "VARIABLES a, b", *ops, f"Step == {step}", "Can == ENABLED Step",
         f"Val == {value(names, ['a', 'b'])}", "Some == ENABLED <<Step>>_" + C(["a", "<<a, b>>"]), "Fair == [][Step]_<<a, b>> /\\ WF_<<a, b>>(Step)", "Always == [][Step \\/ TRUE]_a /\\ WF_a(Step)", "===="]
    ops, names = operators(r, ["x", "y"])
    given = lambda: C(["0", "0", "1", "x", "y", "x % 2", "1 - y", "x + 0"])
    mine = lambda: C([value(names, ["x", "y"])] * 3 + ["I!Val", "J!Val", "(IF I!Can THEN 1 ELSE 2)", "(IF J!Some THEN 1 ELSE 2)"])
    moves = [f"x = {C('012')} /\\ x' = {C(['1', '2', 'x', '1 - x', 'x + 1', 'y'])} /\\ y' = {C(['0', '1', 'x', '1 - y'])} /\\ z' = {mine()} % 5" for _ in range(r.randint(1, 3))]
    if r.random() < .5: moves.append(f"x' \\in 0..1 /\\ UNCHANGED y /\\ z' = {mine()} % 5")
    if r.random() < .3: moves.append(f"x' = (x + 1) % 3 /\\ y' = x' /\\ {mine()} # {r.randint(0, 3)} /\\ z' = {mine()} % 5")
    T = ["---- MODULE T ----", "EXTENDS Integers, TLC, FiniteSets, Bags", "VARIABLES x, y, z", *ops, "vars == <<x, y, z>>", f"I == INSTANCE A WITH a <- {given()}, b <- {given()}",
         f"J == INSTANCE A WITH a <- {given()}, b <- {given()}", "Init == x = 0 /\\ y \\in 0..1 /\\ z = 0", "Next == \\/ " + "\n        \\/ ".join(moves), "Spec == Init /\\ [][Next]_vars",
         f"Inv == {C(['I!Can', '~I!Can', 'J!Some', '~J!Some', 'TRUE', 'z # 1', 'z < 4'])}", f"Steps == [][{mine()} # {r.randint(0, 3)}]_vars", f"Live == {C(['I', 'J'])}!{C(['Fair', 'Always'])}", "===="]
    cfg = ["SPECIFICATION Spec", "CHECK_DEADLOCK FALSE"] + ["INVARIANT Inv"] * (r.random() < .5) + ["PROPERTY Steps"] * (r.random() < .2) + ["PROPERTY Live"] * (r.random() < .35)
    for n, t in (("T", T), ("A", A)): (d / f"{n}.tla").write_text("\n".join(t) + "\n")
    (d / "T.cfg").write_text("\n".join(cfg) + "\n")


def main():
    p = arguments(__doc__, timeout=60)
    p.add_argument("--count", type=int, default=500)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--only-write", action="store_true")
    args = p.parse_args()
    start(args)
    specs = args.out / "specs"
    shutil.rmtree(specs, ignore_errors=True)
    for i in range(args.seed, args.seed + args.count): spec(random.Random(i), specs / f"p{i:06}")
    if args.only_write: return 0

    def check(name):
        folder = specs / name
        want, got = run(tlc_command(500), folder, "T.cfg", "T.tla", 60), run(args.command, folder, "T.cfg", "T.tla", args.timeout, args.memory_gb)
        (folder / "tlc.txt").write_text(want.text)
        (folder / "output.txt").write_text(got.text)
        return judge(name, want, got, folder, "T.tla", "T.cfg")

    return compare_all(sorted(d.name for d in specs.iterdir()), check, args)


if __name__ == "__main__":
    sys.exit(main())
