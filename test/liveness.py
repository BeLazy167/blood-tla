#!/usr/bin/env python3
"""Check temporal properties on random small specs against TLC and against the definition of the formulas.

    python3 test/liveness.py bin/blood-tla [--count 200] [--seed 1] [--ways old,ic,icg] [--jobs 4] [--keep FOLDER]

Each spec has one variable and a few actions between a few states. Its fairness and its property use every form: [], <>,
~>, inside each other and inside the operators of logic, WF, SF, and actions. Three answers are compared:

- that of TLC;
- that of the definition. decide() looks for a behaviour in the state graph that is fair and breaks the property. The
  graph is the one that the spec defines, and TLC writes its own beside it. It guesses for each state whether each [] and <> holds, and keeps the guesses that the laws
  []p = p /\\ []p' and <>p = p \\/ <>p' allow. It knows no tableau and no normal form;
- that of the checker, in each way: old is the search by the evaluator, the others are explained in src/compare.blood. In
  the way g no case takes a short cut, so ic against icg compares the fast way with the general one.

A behaviour that the checker prints has to be one of the graph, fair, and break the property by definition. Some specs have
two or three properties. Then the answer has to name just those that the behaviour breaks.
"""
import argparse
import random
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import read_answer, run, tlc_command

# ---------------------------------------------------------------- formulas
#
# ("in", states)  ("act", name)  ("not", f)  ("and", f, g)  ("or", f, g)  ("all", f)  ("ev", f)  ("true",)  ("false",)
# An act is <<A>>_x: a step of A that changes x. The text beside each formula is how the spec writes it.


def neg(f): return ("not", f)
def implies(f, g): return ("or", neg(f), g)


class Maker:
    def __init__(self, r, states, actions):
        self.r, self.states, self.actions = r, states, actions
        self.values = states                # what a bound name ranges over

    def state(self, bound=None):
        r = self.r
        some = sorted(r.sample(self.states, r.randint(1, max(1, len(self.states) - 1))))
        if bound and r.random() < 0.7:
            return ("bound", bound), f"x = {bound}"
        if len(some) == 1:
            i = some[0]
            return ("in", frozenset(some)), r.choice([f"x = {i}", f"x = {i}", f"(x = {i} \\/ x = {i})"])
        text = r.choice([f"x \\in {{{', '.join(map(str, some))}}}", " \\/ ".join(f"x = {i}" for i in some)])
        return ("in", frozenset(some)), f"({text})"

    def action(self):
        if "Joint" in self.actions and self.r.random() < 0.4:
            return "Joint"
        return self.r.choice(sorted(self.actions))

    def temporal(self, depth, acts, bound=None):
        """A temporal formula and its text. acts: it may hold actions, which TLC allows only outside of [] and <>."""
        r = self.r
        kinds = ["all", "ev", "often", "ends", "leads", "all", "ev", "often", "ends", "leads"]
        if depth > 0:
            kinds += ["and", "or", "not", "implies", "guard", "box in", "diamond in", "if", "forall", "exists", "leads in", "box in", "diamond in"]
        if acts:
            kinds += ["wf", "sf", "often act", "ends act"]
        k = r.choice(kinds)
        deeper = lambda a=acts: self.temporal(depth - 1, a, bound)
        if k in ("all", "ev", "often", "ends"):
            f, t = self.state(bound)
            return {"all": (("all", f), f"[]({t})"), "ev": (("ev", f), f"<>({t})"),
                    "often": (("all", ("ev", f)), f"[]<>({t})"), "ends": (("ev", ("all", f)), f"<>[]({t})")}[k]
        if k == "leads":
            (f, t), (g, u) = self.state(bound), self.state(bound)
            return ("all", implies(f, ("ev", g))), f"(({t}) ~> ({u}))"
        if k == "leads in":
            (f, t), (g, u) = self.state(bound), deeper(False)
            return ("all", implies(f, ("ev", g))), f"(({t}) ~> ({u}))"
        if k in ("and", "or", "implies"):
            (f, t), (g, u) = deeper(), deeper()
            return {"and": (("and", f, g), f"(({t}) /\\ ({u}))"), "or": (("or", f, g), f"(({t}) \\/ ({u}))"),
                    "implies": (implies(f, g), f"(({t}) => ({u}))")}[k]
        if k == "not":
            f, t = deeper()
            return neg(f), f"~({t})"
        if k == "guard":
            (f, t), (g, u) = self.state(bound), deeper()
            return implies(f, g), f"(({t}) => ({u}))"
        if k == "box in":
            (f, t), (g, u) = self.state(bound), deeper(False)
            return r.choice([(("all", implies(f, g)), f"[](({t}) => ({u}))"), (("all", ("or", f, g)), f"[](({t}) \\/ ({u}))"), (("all", g), f"[]({u})")])
        if k == "diamond in":
            (f, t), (g, u) = self.state(bound), deeper(False)
            return r.choice([(("ev", ("and", f, g)), f"<>(({t}) /\\ ({u}))"), (("ev", g), f"<>({u})")])
        if k == "if":
            (c, s), (f, t), (g, u) = self.state(bound), deeper(), deeper()
            return ("or", ("and", c, f), ("and", neg(c), g)), f"(IF {s} THEN {t} ELSE {u})"
        if k in ("forall", "exists") and not bound:
            some = sorted(r.sample(self.values, min(len(self.values), r.randint(1, 3))))
            f, t = self.temporal(depth - 1, acts, "i")
            parts = [with_bound(f, i) for i in some]
            whole = parts[0]
            for p in parts[1:]:
                whole = ("and" if k == "forall" else "or", whole, p)
            return whole, f"({chr(92)}{'A' if k == 'forall' else 'E'} i \\in {{{', '.join(map(str, some))}}} : {t})"
        if k in ("wf", "sf"):
            return self.fair(k, bound)
        if k in ("often act", "ends act"):
            return self.steps(k)
        self.action()                       # a draw that the specs of the seeds so far depend on
        return self.temporal(0, acts, bound)

    def steps(self, k):
        a = self.action()
        if k == "often act":
            return ("all", ("ev", ("act", a))), f"[]<><<{a}>>_x"
        # [A]_x is false of the steps that change x and are not of A.
        return ("ev", ("all", ("or", ("act", a), neg(("act", "Next"))))), f"<>[][{a}]_x"

    def fair(self, kind, bound=None):
        a = self.action()
        enabled = ("in", frozenset(s for s, t in self.actions[a] if s != t))
        if kind == "wf":
            return ("all", ("ev", ("or", neg(enabled), ("act", a)))), f"WF_x({a})"
        return ("or", ("ev", ("all", neg(enabled))), ("all", ("ev", ("act", a)))), f"SF_x({a})"


def with_bound(f, i):
    if f[0] == "bound":
        return ("in", frozenset([i]))
    if f[0] == "pick":                      # a formula for each value
        return dict(f[1])[i]
    return tuple(with_bound(g, i) if isinstance(g, tuple) else g for g in f)


def with_more(seed, makers, fair, props):
    """Gives about a third of the specs one or two more properties. The first of the makers writes them."""
    r = random.Random(f"more {seed}")
    if r.random() > 0.35: return
    for m in makers: m.r = r
    # The denials of several <>[]p are joined into one condition, of which only a part may be worked out.
    alike = r.random() < 0.5
    for name in ["Second", "Third"][:2 if alike else r.randint(1, 2)]:
        if alike:
            f, text = makers[0].state()
            new, text = ("ev", ("all", f)), f"<>[]({text})"
        else: new, text = makers[0].temporal(r.choice([0, 0, 1]), True)
        wanted = new
        for f in [*fair, *(f for f, _ in props.values())]: wanted = ("and", f, wanted)
        if len(subformulas(wanted, [])) <= 10: props[name] = (new, text)


def all_of(formulas):
    whole, *rest = formulas
    for f in rest: whole = ("and", whole, f)
    return whole


def make(seed):
    r = random.Random(seed)
    n = r.randint(2, 5)
    states = list(range(n))
    actions = {}
    for name in "ABC"[:r.randint(1, 3)]:
        actions[name] = sorted({(r.choice(states), r.choice(states)) for _ in range(r.randint(1, n + 1))})
    actions["Next"] = sorted(set().union(*actions.values()))
    start = sorted(r.sample(states, r.randint(1, min(2, n))))
    m = Maker(r, states, actions)
    fair = [m.fair(r.choice(["wf", "wf", "sf"])) for _ in range(r.choice([0, 1, 1, 2, 2, 3]))]
    if r.random() < 0.15:
        fair.append(m.temporal(1, True))
    prop, text = m.temporal(r.choice([0, 1, 2, 2, 3]), True)

    def steps(pairs):
        by = {}
        for s, t in pairs:
            by.setdefault(s, []).append(t)
        return " \\/ ".join(f"(x = {s} /\\ " + (f"x' = {ts[0]}" if len(ts) == 1 else f"x' \\in {{{', '.join(map(str, ts))}}}") + ")" for s, ts in by.items())
    lines = ["---- MODULE T ----", "EXTENDS Integers", "VARIABLE x", "Init == " + " \\/ ".join(f"x = {s}" for s in start)]
    lines += [f"{a} == {steps(p)}" for a, p in actions.items() if a != "Next"]
    lines += ["Next == " + " \\/ ".join(a for a in actions if a != "Next")]
    props = {"Prop": (prop, text)}
    with_more(seed, [m], [f for f, _ in fair], props)
    lines += ["Spec == Init /\\ [][Next]_x" + "".join(f" /\\ {t}" for _, t in fair), *(f"{name} == {t}" for name, (_, t) in props.items()), "====", ""]
    return {"files": {"T.tla": "\n".join(lines)}, "cfg": f"SPECIFICATION Spec\nPROPERTY {' '.join(props)}\nCHECK_DEADLOCK FALSE\n",
            "fair": [f for f, _ in fair], "props": {name: f for name, (f, _) in props.items()}, "prop": all_of([f for f, _ in props.values()]), "actions": actions, "graph": reached(set(start), set(actions["Next"]))}


# ---------------------------------------------------------------- instances

class Module(Maker):
    """A module with variables of its own, and maybe an instance of another module in it.

    A state is the tuple of what its variables are, in T the value of x. An action is a set of steps between such states. A
    formula of the module inside is about the states of that module: lift() makes it one about the states out here, by what is
    put in for the variables. So ENABLED and WF inside ask for the next values of the variables that are declared there,
    whatever is put in for them. That is what TLA+ says and TLC does.
    """
    def __init__(self, r, names, sizes, states, actions):
        super().__init__(r, states, actions)
        self.names, self.sizes, self.values = names, sizes, list(range(max(sizes)))
        self.inside, self.defs, self.with_parameter = None, [], set()
        self.wraps, self.count = random.Random(f"wraps {r.random()}"), 0
        # Operators that use themselves come from numbers of their own, so that a seed keeps its meaning.
        self.deep, self.passes = random.Random(f"deep {self.wraps.getstate()[1][:4]}"), set()

    def of(self, s): return s if isinstance(s, tuple) else (s,)

    def subscript(self):
        """The text of a subscript, and whether a step changes it."""
        some = [(n, [j]) for j, n in enumerate(self.names)]
        if len(some) > 1: some += [(f"<<{', '.join(self.names)}>>", [0, 1]), ("v", [0, 1]), ("v", [0, 1])]
        text, places = self.r.choice(some)
        return text, lambda s, t: any(self.of(s)[j] != self.of(t)[j] for j in places)

    def state(self, bound=None):
        r = self.r
        if bound and r.random() < 0.7:
            j = r.randrange(len(self.names))
            return ("pick", tuple((i, ("in", frozenset(s for s in self.states if self.of(s)[j] == i))) for i in self.values)), f"{self.names[j]} = {bound}"
        k = r.random()
        if k < 0.15:
            a = self.action()
            return ("in", frozenset(s for s, t in self.actions[a])), f"(ENABLED {a})"
        if k < 0.3:
            a, (text, changes) = self.action(), self.subscript()
            return ("in", frozenset(s for s, t in self.actions[a] if changes(s, t))), f"(ENABLED <<{a}>>_{text})"
        if k < 0.45 and self.inside:
            f, text = self.inside.module.state()
            return self.use(f, text, bound)
        some = sorted(r.sample(self.states, r.randint(1, max(1, min(4, len(self.states) - 1)))))
        one = lambda s: " /\\ ".join(f"{n} = {v}" for n, v in zip(self.names, self.of(s)))
        return ("in", frozenset(some)), "(" + " \\/ ".join(f"({one(s)})" for s in some) + ")"

    def use(self, f, text, bound=None):
        """A formula of the module inside, by a name that it gets there."""
        there, r = self.inside, self.r
        name = f"F{len(there.module.defs)}"
        v0 = there.module.names[0]
        kind = r.random()
        if kind < 0.15:
            there.module.defs.append(f"{name}(qa) == LET qg(qb) == qa = qb /\\ {v0} >= 0 /\\ ({text}) IN qg(1)")
            call = f"{name}(1)"
        elif kind < 0.25:
            there.module.defs.append(f"{name}(qa) == LET qap(qH(_), qu) == qH(qu) /\\ {v0} >= 0 qg(qb) == qa = qb /\\ {v0} >= 0 /\\ ({text}) IN qap(qg, 1)")
            call = f"{name}(1)"
        else:
            there.module.defs.append(f"{name} == {text}")
            call = name
        if there.parameter and bound and r.random() < 0.7:
            return ("pick", tuple((i, lift(f, there.means(i), self.states)) for i in self.values)), f"{there.name}({bound})!{call}"
        i = r.choice(self.values)
        return lift(f, there.means(i), self.states), (f"{there.name}({i})" if there.parameter else there.name) + f"!{call}"

    def temporal(self, depth, acts, bound=None):
        if self.inside and self.r.random() < 0.4:
            f, text = self.inside.module.temporal(min(depth, 1), acts)
            return self.use(f, text, bound)
        f, text = super().temporal(depth, acts, bound)
        return f, self.wrapped(text)

    def wrapped(self, text):
        """The same formula, said in another way: through a LET, a condition that needs no state, or an operator that is passed."""
        w, x = self.wraps, self.names[0]
        if w.random() > 0.35: return text
        self.count += 1
        h = f"h{self.count}"
        return w.choice([f"(LET {h}(q{h}) == {text} IN {h}({x}))", f"(LET {h}(q{h}, p{h}) == q{h} IN {h}({text}, 1 \\div 0))",
                         f"(IF 1 = 1 \\/ {x} = 0 THEN {text} ELSE FALSE)", f"(IF 1 = 1 => {x} # {x} /\\ FALSE THEN TRUE ELSE {text})",
                         f"(IF LET k{h} == 1 IN k{h} = 2 /\\ {x} = 0 THEN FALSE ELSE {text})",
                         f"(LET {h}(q{h}) == IF q{h} \\in {{1, 2}} THEN {text} ELSE FALSE IN {h}(2))",
                         f"(LET {h}(Op{h}(_)) == Op{h}(0) IN {h}(LAMBDA q{h} : {text}))",
                         f"(\\E a{h} \\in {{0, 1}} : LET g{h} == a{h} = 0 /\\ {x} >= 0 /\\ ({text}) IN g{h})",
                         f"(\\E a{h} \\in {{0, 1}} : LET g{h}(b{h}) == a{h} = b{h} /\\ {x} >= 0 /\\ ({text}) IN g{h}(0))",
                         f"(\\E a{h} \\in {{0, 1}} : LET ap{h}(H{h}(_), u{h}) == H{h}(u{h}) /\\ {x} >= 0 g{h}(b{h}) == a{h} = b{h} /\\ {x} >= 0 /\\ ({text}) IN ap{h}(g{h}, 0))",
                         f"(LET RECURSIVE r{h}(_) r{h}(a{h}) == LET g{h}(b{h}) == a{h} * 10 + b{h} + ({x} - {x}) IN IF a{h} = 0 THEN g{h}(1) ELSE g{h}(r{h}(a{h} - 1) % 10) IN r{h}(2) = 21 /\\ ({text}))"])

    def steps(self, k):
        a, (text, changes) = self.action(), self.subscript()
        mine = ("act", frozenset((s, t) for s, t in self.actions[a] if changes(s, t)))
        if k == "often act":
            return ("all", ("ev", mine)), f"[]<><<{a}>>_{text}"
        return ("ev", ("all", ("or", mine, neg(self.any_step(changes))))), f"<>[][{a}]_{text}"

    def any_step(self, changes): return ("act", frozenset((s, t) for s in self.states for t in self.states if changes(s, t)))

    def fair(self, kind, bound=None):
        a, (text, changes) = self.action(), self.subscript()

        def formula(steps):
            steps = frozenset((s, t) for s, t in steps if changes(s, t))
            enabled = ("in", frozenset(s for s, t in steps))
            if kind == "wf": return ("all", ("ev", ("or", neg(enabled), ("act", steps))))
            return ("or", ("ev", ("all", neg(enabled))), ("all", ("ev", ("act", steps))))
        if bound and self.r.random() < 0.7:
            self.with_parameter.add(a)
            return ("pick", tuple((i, formula({(s, t) for s, t in self.actions[a] if self.of(t)[0] != i})) for i in self.values)), f"{kind.upper()}_{text}({a}Not({bound}))"
        return formula(self.actions[a]), f"{kind.upper()}_{text}({a})"

    def whole(self, first):
        """Init /\\ [][Next]_v and fairness: what a refinement has to keep."""
        changes = lambda s, t: s != t
        f = ("and", ("in", frozenset(first)), ("all", ("or", ("act", frozenset((s, t) for s, t in self.actions["Next"] if s != t)), neg(self.any_step(changes)))))
        text = "Init /\\ [][Next]_" + (self.names[0] if len(self.names) == 1 else "v")
        for _ in range(self.r.choice([0, 1, 1, 1, 2])):
            g, more = self.fair(self.r.choice(["wf", "wf", "sf"]))
            f, text = ("and", f, g), f"{text} /\\ {more}"
        return f, text

    def one_step(self, s, t):
        """The text of a step. What comes later may use the next value of what came before."""
        r, s, t = self.r, self.of(s), self.of(t)
        parts, order = [f"{n} = {v}" for n, v in zip(self.names, s)], list(range(len(s)))
        if s == t and len(s) > 1 and r.random() < 0.5:
            return "(" + " /\\ ".join(parts + [r.choice(["UNCHANGED v", f"UNCHANGED <<{', '.join(self.names)}>>"])]) + ")"
        r.shuffle(order)
        for i, j in enumerate(order):
            n, m = self.names[j], self.sizes[j]
            some = [f"{n}' = {t[j]}"] * 2 + [f"{n}' = ({self.names[k]} + {(t[j] - s[k]) % m}) % {m}" for k in order]
            some += [f"{n}' = ({self.names[k]}' + {(t[j] - t[k]) % m}) % {m}" for k in order[:i]] * 2
            if s[j] == t[j]: some += [f"UNCHANGED {n}"] * 6
            parts.append(self.passed(r.choice(some), order[:i], t))
        return "(" + " /\\ ".join(parts) + ")"

    def passed(self, text, known, t):
        """The same part of a step, with its value from an operator that uses itself as often as the state says."""
        w, often = self.deep, self.deep.choice(self.names)
        if w.random() > 0.3: return text
        if known and w.random() < 0.6:
            # It reads the next value of a variable that has one by now, which inside an ENABLED is a variable of its own.
            k = w.choice(known)
            self.passes.add(k)
            return f"{text} /\\ Later{k}({often}) = {t[k]}"
        if " = " not in text: return text
        self.passes.add("Pass")
        n, e = text.split(" = ", 1)
        return f"{n} = Pass({often}, {e})"

    def text(self, name, first, next_, last=()):
        lines = [f"---- MODULE {name} ----", "EXTENDS Integers", "VARIABLE" + ("S " if len(self.names) > 1 else " ") + ", ".join(self.names)]
        if len(self.names) > 1: lines.append(f"v == <<{', '.join(self.names)}>>")
        operators = len(lines)
        one = lambda s: "(" + " /\\ ".join(f"{n} = {v}" for n, v in zip(self.names, self.of(s))) + ")"
        lines.append("Init == " + " \\/ ".join(one(s) for s in first))
        if self.inside: lines.append(self.inside.text)
        for a, steps in self.actions.items():
            if a == "Joint": lines.append(f"Joint == {self.joint}")
            elif a != "Next": lines.append(f"{a} == " + " \\/ ".join(self.one_step(s, t) for s, t in steps))
        lines.append("Next == " + " \\/ ".join(next_))
        lines += [f"{a}Not(q) == {a} /\\ {self.names[0]}' # q" for a in sorted(self.with_parameter)]
        if "Pass" in self.passes: lines[operators:operators] = ["RECURSIVE Pass(_, _)", "Pass(n0, z0) == IF n0 <= 0 THEN z0 ELSE Pass(n0 - 1, z0)"]
        for k in sorted(self.passes - {"Pass"}):
            lines[operators:operators] = [f"RECURSIVE Later{k}(_)", f"Later{k}(n0) == IF n0 <= 0 THEN {self.names[k]}' ELSE Later{k}(n0 - 1)"]
        return "\n".join([*lines, *self.defs, *last, "====", ""])


class Instance:
    """name == INSTANCE of a module, with an expression for each of its variables."""
    def __init__(self, r, name, file, outer, module):
        self.name, self.module, self.outer, self.parts, given = name, module, outer, [], []
        self.parameter = r.random() < (0.75 if name == "L" else 0.3)
        for n, m in zip(module.names, module.sizes):
            text, f = self.expression(r, m)
            self.parts.append(f)
            if text != n or r.random() < 0.5: given.append(f"{n} <- {text}")
        self.text = f"{name}{'(p)' if self.parameter else ''} == INSTANCE {file}" + (" WITH " + ", ".join(given) if given else "")

    def expression(self, r, m):
        """An expression whose values are below m, and what it is: a function of the values of the variables and of p."""
        j = r.randrange(len(self.outer.names))
        v, size, k, c, d = self.outer.names[j], self.outer.sizes[j], r.randrange(1, 4), r.randrange(self.outer.sizes[j]), r.randrange(m)
        some = [(f"{v} % {m}", lambda s, p: s[j] % m), (f"({v} + {k}) % {m}", lambda s, p: (s[j] + k) % m),
                (f"(IF {v} = {c} THEN {d} ELSE {v} % {m})", lambda s, p: d if s[j] == c else s[j] % m),
                (f"[q \\in 0..{size - 1} |-> (q * {k}) % {m}][{v}]", lambda s, p: s[j] * k % m), (str(d), lambda s, p: d)]
        if size <= m: some += [(v, lambda s, p: s[j])] * 3
        if len(self.outer.names) > 1: some += [(" + ".join(self.outer.names).join("()") + f" % {m}", lambda s, p: sum(s) % m)] * 2
        if self.parameter: some = [(f"({v} + p) % {m}", lambda s, p: (s[j] + p) % m), some[0], (f"(IF {v} = p THEN {d} ELSE {v} % {m})", lambda s, p: d if s[j] == p else s[j] % m)]
        return r.choice(some)

    def means(self, p):
        """The state of the module inside for each state out here."""
        return {s: tuple(f(self.outer.of(s), p) for f in self.parts) for s in self.outer.states}


def lift(f, means, states):
    if f[0] == "in":
        return ("in", frozenset(s for s in states if means[s] in f[1]))
    if f[0] == "act":
        return ("act", frozenset((s, t) for s in states for t in states if (means[s], means[t]) in f[1]))
    return tuple(lift(g, means, states) if isinstance(g, tuple) else g for g in f)


def module_inside(r, outer, name, file, names, first):
    """Puts an instance of a new module into a module. Its actions are often what those of the module do to its variables."""
    sizes = tuple(r.randint(2, 3 if len(names) == 1 else 2) for _ in names)
    states = [(a,) for a in range(sizes[0])] if len(names) == 1 else [(a, b) for a in range(sizes[0]) for b in range(sizes[1])]
    module = Module(r, names, sizes, states, {})
    there = outer.inside = Instance(r, name, file, outer, module)
    means, like = there.means(r.choice(outer.values)), r.random() < 0.6
    for a in ["N", "M"][:r.randint(1, 2)]:
        some = {(means[s], means[t]) for s, t in outer.actions[r.choice(sorted(outer.actions))]} if like else set()
        if not some or r.random() < 0.4: some |= {(r.choice(states), r.choice(states)) for _ in range(r.randint(1, 3))}
        if r.random() < 0.6:
            st_self = r.choice(states)
            some.add((st_self, st_self))
        module.actions[a] = sorted(some)
    module.actions["Next"] = sorted(set().union(*module.actions.values()))
    module.first = sorted({means[s] for s in first}) if like or r.random() < 0.5 else sorted(r.sample(states, 1))
    # An action out here and one of the instance at once: that one is entered inside an ENABLED.
    if r.random() < 0.8:
        a, b, p = r.choice([a for a in outer.actions if a != "Next"]), r.choice(sorted(module.actions)), r.choice(outer.values)
        now = there.means(p)
        outer.joint = f"{a} /\\ {name}{f'({p})' if there.parameter else ''}!{b}"
        outer.actions["Joint"] = [(s, t) for s, t in outer.actions[a] if (now[s], now[t]) in module.actions[b]]
    return module


def make_instance(seed):
    """A spec with x, an instance of a module Abs in it, and sometimes one of a module Low in Abs."""
    r = random.Random(f"instance {seed}")
    while True:
        n = r.randint(2, 5)
        states = list(range(n))
        actions = {a: sorted({(r.choice(states), r.choice(states)) for _ in range(r.randint(1, n + 1))}) for a in "ABC"[:r.randint(1, 3)]}
        own = list(actions)
        actions["Next"] = sorted(set().union(*actions.values()))
        start = sorted(r.sample(states, r.randint(1, min(2, n))))
        t = Module(r, ("x",), (n,), states, actions)
        abs_ = module_inside(r, t, "I", "Abs", r.choice([("a",), ("a",), ("x",), ("a", "b"), ("a", "b"), ("x", "a"), ("b", "x")]), start)
        low = None
        if r.random() < 0.65:
            low = module_inside(r, abs_, "L", "Low", r.choice([("c",), ("x",), ("a",), ("c", "a")]), abs_.first)
        fair = [t.fair(r.choice(["wf", "wf", "sf"])) for _ in range(r.choice([0, 1, 1, 2]))]
        if r.random() < 0.15:
            fair.append(t.temporal(0, True))
        k = r.random()
        if k < 0.55: prop, text = t.use(*abs_.whole(abs_.first))
        elif k < 0.75 and low: prop, text = t.use(*abs_.use(*low.whole(low.first)))
        else: prop, text = t.temporal(r.choice([0, 1, 1, 2]), True)
        wanted = neg(prop)
        for f, _ in fair: wanted = ("and", f, wanted)
        # The definition guesses about each [] and <>, so there may not be too many.
        if "!" in text + "".join(u for _, u in fair) + getattr(t, "joint", "") and len(subformulas(wanted, [])) <= 9: break
    props = {"Prop": (prop, text)}
    with_more(seed, [t, abs_, *([low] if low else [])], [f for f, _ in fair], props)
    last = ["Spec == Init /\\ [][Next]_x" + "".join(f" /\\ {u}" for _, u in fair), *(f"{name} == {u}" for name, (_, u) in props.items())]
    files = {"T.tla": t.text("T", start, own, last), "Abs.tla": abs_.text("Abs", abs_.first, [a for a in abs_.actions if a in "NM"])}
    if low: files["Low.tla"] = low.text("Low", low.first, [a for a in low.actions if a in "NM"])
    return {"files": files, "cfg": f"SPECIFICATION Spec\nPROPERTY {' '.join(props)}\nCHECK_DEADLOCK FALSE\n",
            "fair": [f for f, _ in fair], "props": {name: f for name, (f, _) in props.items()}, "prop": all_of([f for f, _ in props.values()]), "actions": {}, "graph": reached(set(start), set(actions["Next"]))}


# ---------------------------------------------------------------- the definition

def reached(first, steps):
    states = set(first)
    while more := {t for s, t in steps if s in states} - states:
        states |= more
    return first, states, {(s, t) for s, t in steps if s in states}


def read_graph(path):
    """The first states and the steps of the graph that TLC wrote, by the value of x."""
    text = path.read_text()
    value = {m[1]: int(m[2]) for m in re.finditer(r'^(-?\d+) \[label="x = (\d+)"', text, re.M)}
    first = {value[m[1]] for m in re.finditer(r'^(-?\d+) \[label="[^"]*",style = filled\]', text, re.M)}
    steps = {(value[m[1]], value[m[2]]) for m in re.finditer(r"^(-?\d+) -> (-?\d+)", text, re.M)}
    return first, set(value.values()), steps


def subformulas(f, found):
    for g in f[1:]:
        if isinstance(g, tuple):
            subformulas(g, found)
    if f[0] in ("all", "ev") and f not in found:
        found.append(f)
    return found


def value(f, step, guess, actions):
    """Whether f holds in the first state of a step, when guess says which [] and <> hold there."""
    k = f[0]
    if k in ("all", "ev"):
        return guess[f]
    if k == "in":
        return step[0] in f[1]
    if k == "act":                          # by name, or the very steps
        return step in f[1] if isinstance(f[1], frozenset) else step[0] != step[1] and step in actions[f[1]]
    if k == "not":
        return not value(f[1], step, guess, actions)
    a = value(f[1], step, guess, actions)
    return (a and value(f[2], step, guess, actions)) if k == "and" else (a or value(f[2], step, guess, actions))


def decide(graph, fair, prop, actions):
    """Whether some behaviour of the graph is fair and breaks the property."""
    first, states, steps = graph
    wanted = ("not", prop)
    for f in fair:
        wanted = ("and", f, wanted)
    boxes = subformulas(wanted, [])
    index = {f: i for i, f in enumerate(boxes)}
    steps = steps | {(s, s) for s in states}
    after = {s: [t for u, t in steps if u == s] for s in states}

    class Guess:                            # the bits of a number, as value() wants them
        def __init__(self, bits): self.bits = bits
        def __getitem__(self, f): return bool(self.bits >> index[f] & 1)

    seen, edges, roots = {}, {}, []

    def goes_on(node):
        """The nodes after this one: the laws say what each [] and <> has to be there."""
        s, bits = node
        guess, out = Guess(bits), []
        for t in after[s]:
            must, free = 0, 0
            for f, i in index.items():
                now, body = guess[f], value(f[1], (s, t), guess, actions)
                if f[0] == "all":           # []p = p /\ []p'
                    if now and not body:
                        break
                    if now: must |= 1 << i
                    elif body: pass         # has to be false there
                    else: free |= 1 << i
                else:                       # <>p = p \/ <>p'
                    if not now and body:
                        break
                    if now and not body: must |= 1 << i
                    elif now: free |= 1 << i
            else:
                sub = free
                while True:                 # every choice of the free ones
                    out.append((t, must | sub))
                    if sub == 0: break
                    sub = (sub - 1) & free
        return out

    todo = []
    for s in first:
        for bits in range(1 << len(boxes)):
            guess = Guess(bits)
            if any(value(wanted, (s, t), guess, actions) for t in after[s]):
                # No act stands outside of [] and <>, so the step does not matter.
                roots.append((s, bits)); todo.append((s, bits))
    while todo:
        node = todo.pop()
        if node in edges: continue
        edges[node] = goes_on(node)
        todo += [m for m in edges[node] if m not in edges]
    # A component is good when no <>p is only promised in it and no []p is denied without a reason.
    for part in components(edges):
        inside = set(part)
        inner = [(a, b) for a in part for b in edges[a] if b in inside]
        if not inner: continue
        good = True
        for f, i in index.items():
            seen_f = {bool(a[1] >> i & 1) for a in part}
            if f[0] == "ev" and seen_f == {True}:
                good &= any(value(f[1], (a[0], b[0]), Guess(a[1]), actions) for a, b in inner)
            if f[0] == "all" and seen_f == {False}:
                good &= any(not value(f[1], (a[0], b[0]), Guess(a[1]), actions) for a, b in inner)
        if good: return True
    return False


def components(edges):
    number, low, stack, on, out, count = {}, {}, [], set(), [], 0
    for root in edges:
        if root in number: continue
        work = [(root, iter(edges[root]))]
        number[root] = low[root] = count; count += 1; stack.append(root); on.add(root)
        while work:
            v, it = work[-1]
            for w in it:
                if w not in number:
                    number[w] = low[w] = count; count += 1; stack.append(w); on.add(w)
                    work.append((w, iter(edges[w])))
                    break
                if w in on: low[v] = min(low[v], number[w])
            else:
                work.pop()
                if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == number[v]:
                    part = []
                    while True:
                        w = stack.pop(); on.discard(w); part.append(w)
                        if w == v: break
                    out.append(part)
    return out


def on_lasso(f, trace, back, i, actions):
    """Whether f holds from place i on in a behaviour that goes from its end back to place back."""
    k, n = f[0], len(trace)
    if k in ("all", "ev"):
        return (all if k == "all" else any)(on_lasso(f[1], trace, back, j, actions) for j in range(min(i, back), n))
    if k == "not": return not on_lasso(f[1], trace, back, i, actions)
    if k in ("and", "or"):
        return (all if k == "and" else any)(on_lasso(g, trace, back, i, actions) for g in f[1:])
    return value(f, (trace[i], trace[i + 1] if i + 1 < n else trace[back]), {}, actions)


def is_finite(answer):
    """Whether TLC found a behaviour that breaks the property already by its beginning. Then it does not ask for fairness."""
    return answer.exit == 12 or any(t in answer.text for t in ("Error: Invariant ", "Error: Action property ", "is violated by the initial state"))


def wrong_names(answer, spec):
    """TLC names each property that the behaviour that it shows breaks, and no other."""
    if "Error: Temporal propert" not in answer.text: return None
    trace = [int(s["x"]) for s in answer.states]
    back = answer.back - 1 if answer.back else len(trace) - 1
    # TLC says "State 4: Stuttering" also for a loop back to state 4 that ends in a state equal to the one before it.
    if not answer.back and answer.numbers and answer.numbers[-1] <= len(trace): back = answer.numbers[-1] - 1
    broken = [name for name, f in spec["props"].items() if not on_lasso(f, trace, back, 0, spec["actions"])]
    return None if answer.names == broken else f"names {', '.join(answer.names)}, but the behaviour breaks {', '.join(broken) or 'nothing'}"


def wrong_trace(answer, spec, graph):
    first, _, steps = graph
    trace = [int(s["x"]) for s in answer.states]
    if not trace: return "no behaviour is shown"
    back = answer.back - 1 if answer.back else len(trace) - 1
    if trace[0] not in first: return "the behaviour does not begin in a first state"
    for s, t in [*zip(trace, trace[1:]), (trace[-1], trace[back])]:
        if s != t and (s, t) not in steps: return f"no step leads from {s} to {t}"
    if is_finite(answer):
        return None if not on_lasso(spec["prop"], trace, back, 0, spec["actions"]) else "the behaviour keeps the property"
    if not all(on_lasso(f, trace, back, 0, spec["actions"]) for f in spec["fair"]): return "the behaviour is not fair"
    return None if not on_lasso(spec["prop"], trace, back, 0, spec["actions"]) else "the behaviour keeps the property"


# ---------------------------------------------------------------- the check

def check(program, ways, seed, base, make=make):
    """What is wrong with the spec of this seed: a list of lines, and what kinds of answers there were."""
    folder = Path(base) / f"s{seed}"
    folder.mkdir(parents=True, exist_ok=True)
    spec = make(seed)
    files, saved = {**spec["files"], "T.cfg": spec["cfg"]}, folder / "tlc.txt"
    same = all((folder / name).exists() and (folder / name).read_text() == text for name, text in files.items())
    for name, text in files.items(): (folder / name).write_text(text)
    if same and saved.exists() and (folder / "graph.dot").exists():
        text, status = saved.read_text().rsplit("\nexit ", 1)
        want = read_answer(text, None if status == "None" else int(status))
    else:
        want = run([*tlc_command(400), "-dump", "dot", "graph"], folder, "T.cfg", "T.tla", 60)
        saved.write_text(f"{want.text}\nexit {want.exit}")
    out, kind = [], {0: "holds", 12: "broken by a finite behaviour", 13: "broken"}.get(want.exit, f"status {want.exit}")
    graph = None
    if want.exit is None:                   # TLC's tableau can take minutes. Then the definition judges alone.
        graph, kind = spec["graph"], "too slow"
        want.exit = 13 if decide(graph, spec["fair"], spec["prop"], spec["actions"]) else 0
    elif want.exit in (0, 12, 13):
        graph, wrote = spec["graph"], read_graph(folder / "graph.dot")
        # TLC stops at a violation before it has the whole graph.
        if wrote != graph if want.exit == 0 else not all(a <= b for a, b in zip(wrote, graph)):
            out.append("TLC's graph is not the one that the spec defines")
        if is_finite(want): kind = "broken by a finite behaviour"
        # TLC tests []P and [][A]_v on every state and step, whatever the fairness still allows.
        if decide(graph, [] if is_finite(want) else spec["fair"], spec["prop"], spec["actions"]) != (want.exit != 0):
            out.append(f"TLC ends with status {want.exit}, but the definition says something else")
        if want.exit and (bad := wrong_names(want, spec)): out.append(f"TLC {bad}")
    elif want.exit not in (75, 77, 255):     # it refuses the formula, see docs/engine.md
        out.append(f"TLC ends with status {want.exit}")
    for way in ways:
        got = run([program, "-engine=" + ("off" if way == "old" else way)], folder, "T.cfg", "T.tla", 20)
        line = lambda a: f"{a.exit} {a.generated} {a.distinct} {a.queue} {a.depth} {bool(a.loops)}"
        if line(got) != line(want) and not (want.exit == got.exit and want.exit in (75, 255)) and not (kind == "too slow" and got.exit == want.exit):
            out.append(f"{way} says {line(got)}, TLC {line(want)}")
        elif graph and want.exit and (bad := wrong_trace(got, spec, graph) or wrong_names(got, spec)):
            out.append(f"{way}: {bad}")
        if "DIFFERENT" in got.text:
            out.append(f"{way}: " + next(l for l in got.text.splitlines() if "DIFFERENT" in l))
    return seed, out, kind, len(spec["props"])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=200)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--instances", action="store_true", help="specs with INSTANCE ... WITH expressions")
    p.add_argument("--ways", default="old,ic,icg")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--keep", help="write the specs and TLC's answers here, and use the answers that are there")
    args = p.parse_args()
    program, kinds, bad, several = str(Path(args.program).absolute()), {}, 0, 0
    with tempfile.TemporaryDirectory() as folder, ThreadPoolExecutor(args.jobs) as pool:
        for seed, out, kind, count in pool.map(lambda s: check(program, args.ways.split(","), s, args.keep or folder, make_instance if args.instances else make), range(args.seed, args.seed + args.count)):
            kinds[kind] = kinds.get(kind, 0) + 1
            bad += bool(out); several += count > 1
            for line in out:
                print(f"seed {seed}: {line}", flush=True)
    print(f"{args.count} specs, {several} of them with several properties, {bad} with a difference; TLC: " + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
