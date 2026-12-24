"""Random specs for test/conform.py whose Next is a random tree of the forms that docs/conform.md follows, and of some that it does not.

The status that a log has to get comes from section 1 of docs/conform.md, worked out here on the tree. A run can meet something that
ends it, an error (255) or a use that is not followed (75). Then every such status counts as right, because the page does not say
which of two comes first."""
import collections, itertools, shutil

import common
import conform as base
from conform import KINDS, DOMAINS, TEXTS, tla

BOOM = ("boom",)        # the value of an argument that has none: Head(<<>>)
VALUES = lambda t: DOMAINS[t]


class Definition:
    """name(params) == a list of parts, or a tree. params are (name, type), type "op" for an operator."""

    def __init__(self, name, params, parts=None, tree=None):
        self.name, self.params, self.parts, self.tree = name, params, parts, tree
        self.local = False      # made by a LET, so it knows the names around it

    def head(self):
        ps = ["Op(_)" if t == "op" else p for p, t in self.params]
        return self.name + (f"({', '.join(ps)})" if ps else "")


class Node:
    def __init__(self, kind, *a):
        self.kind, self.a = kind, a


def text(n):
    k, a = n.kind, n.a
    if k == "use": return a[0].name + (f"({', '.join(map(argument, a[1]))})" if a[1] else "")
    if k == "op": return f"Op({argument(a[0])})"
    if k == "or": return "(" + " \\/ ".join(f"({text(x)})" for x in a[0]) + ")"
    if k == "and": return "(" + " /\\ ".join(f"({text(x)})" for x in a[0]) + ")"
    if k == "guard": return a[0]
    if k == "ex": return "(\\E " + ", ".join(f"{p} \\in {TEXTS[t]}" for p, t in a[0]) + f" : {text(a[1])})"
    if k == "pattern": return f"(\\E <<{a[0][0][0]}, {a[0][1][0]}>> \\in {{{', '.join(f'<<{tla(x)}, {tla(y)}>>' for x, y in a[1])}}} : {text(a[2])})"
    if k == "all": return f"(\\A {a[0]} \\in {TEXTS[a[1]]} : {text(a[2])})"
    if k == "if": return f"(IF {a[0]} THEN {text(a[2])} ELSE {text(a[3])})"
    if k == "case": return "(CASE " + " [] ".join(f"{g} -> {text(x)}" for g, _, x in a[0]) + (f" [] OTHER -> {text(a[1])}" if a[1] else "") + ")"
    if k == "let": return f"(LET {a[0].head()} == {body(a[0])} IN {text(a[1])})"
    if k == "box": return f"[{text(a[0])}]_vars"
    if k == "angle": return f"<<{text(a[0])}>>_{a[1] or 'vars'}"
    if k == "implies": return f"({a[0]} => {text(a[2])})"
    if k == "loose": return a[1].format(text(a[0]))
    if k == "denied": return f"~{text(a[0])}"
    raise ValueError(k)


def argument(x):
    how, v = x[0], x[1]
    if how == "value": return tla(v)
    if how == "more": return f"{tla(v)} + 0"
    if how == "boom": return "Head(<<>>)"
    if how == "op": return v.name
    return v                                    # the name of a parameter, or that minus 1


def body(d): return d.parts[0] if d.parts else text(d.tree)


class Trees(base.Spec):
    def __init__(self, r):
        self.r, self.known = r, {}
        self.vars = list(zip("uvw", r.sample(list(KINDS), 2)))
        self.actions, self.lines, self.moves, self.checks = {}, [], [], []
        self.definitions = []
        for name in ["Aa", "Bb", "Cc"][:r.choice([2, 3])]:
            self.action(name)
            params, parts = self.actions[name]
            self.moves.append(Definition(name, params, (self.lines[-1].split(" == ", 1)[1], parts)))
        for name in ["Ka", "Kb"]: self.checks.append(self.check(name))
        self.definitions = self.moves + self.checks
        self.count = 0
        self.next = Node("or", [self.tree(r.choice([1, 2, 2, 3])) for _ in range(r.choice([2, 3, 3]))])
        self.actions = {d.name: (d.params, d.parts) for d in self.all_uses()}
        limits = {"int": "{v} <= 4", "seq": "Len({v}) <= 3"}
        self.constraint = [(v, limits[t], (lambda x: x <= 4) if t == "int" else (lambda x: len(x[1]) <= 3)) for v, t in self.vars if t in limits]
        self.step_constraint = r.choice(self.vars)[0] if r.random() < 0.1 else None
        self.invariants, self.no_boolean = [], r.random() < 0.12
        for v, t in r.sample(self.vars, r.choice([0, 0, 1, 1, 2])): self.invariants.append((v, *r.choice(KINDS[t][3])))
        self.view = r.choice(self.vars)[0] if r.random() < 0.3 else None

    # ---------------------------------------- making one

    def check(self, name):
        """A definition that only looks at the next state."""
        r = self.r
        v, t = r.choice(self.vars)
        guard, kind, f = r.choice(KINDS[t][2])
        params = [("p", kind)] if kind else []
        i = [n for n, _ in self.vars].index(v)
        return Definition(name, params, (guard.format(v=v + "'", p="p"), [(i, f)]))

    def arguments(self, d, bound):
        r, out = self.r, []
        for _, t in d.params:
            names = [p for p, k in bound if k == t]
            if names and r.random() < 0.75: out.append(("name", r.choice(names)))
            elif r.random() < 0.06: out.append(BOOM + (None,))
            elif t == "int" and r.random() < 0.3: out.append(("more", r.choice(VALUES(t))))
            else: out.append(("value", r.choice(VALUES(t))))
        return out

    def guard(self):
        v, t = self.r.choice(self.vars)
        g, f = self.r.choice(KINDS[t][3])
        i = [n for n, _ in self.vars].index(v)
        return g.format(v=v), lambda s, e: f(s[i])

    def fresh(self, letter):
        self.count += 1
        return f"{letter}{self.count}"

    def look(self, bound):
        """A part that stands behind one that has made the step."""
        r = self.r
        use = Node("use", *(lambda d: (d, self.arguments(d, bound)))(r.choice(self.checks)))
        k = r.random()
        if k < 0.5: return use
        if k < 0.6: return Node("implies", *self.guard(), use)
        if k < 0.7:
            d = r.choice([d for d in self.checks if d.params] or [None])
            if d is None: return use
            p = self.fresh("i")
            return Node("all", p, d.params[0][1], Node("or", [Node("use", d, [("name", p)]), Node("guard", *self.guard())]))
        if k < 0.78: return Node("denied", use)
        return Node("loose", use, r.choice(["({} <=> TRUE)", "(IF {} THEN TRUE ELSE FALSE)", "(TRUE \\in {{{}}})", "(~~{})"]))

    def tree(self, depth, bound=()):
        r = self.r
        if depth == 0:
            d = r.choice(self.moves)
            free = [t for _, t in d.params if t not in [k for _, k in bound]]
            if not free or r.random() < 0.2: return Node("use", d, self.arguments(d, bound))
            names = [(self.fresh("i"), t) for t in free]
            return Node("ex", names, Node("use", d, self.arguments(d, bound + tuple(names))))
        form = r.choice(["or", "and", "and", "guarded", "ex", "pattern", "if", "case", "case", "let", "let", "box", "angle", "pass", "walk", "wrap"])
        inner = lambda b=bound: self.tree(depth - 1, b)
        if form == "or": return Node("or", [inner(), inner()])
        if form == "and": return Node("and", [inner()] + [self.look(bound) for _ in range(r.choice([1, 1, 2]))])
        if form == "guarded": return Node("and", [Node("guard", *self.guard()), inner()])
        if form == "ex":
            names = [(self.fresh("i"), r.choice(["int", "name"])) for _ in range(r.choice([1, 2]))]
            return Node("ex", names, inner(bound + tuple(names)))
        if form == "pattern":
            names = [(self.fresh("i"), r.choice(["int", "name"])) for _ in range(2)]
            pairs = [(r.choice(VALUES(names[0][1])), r.choice(VALUES(names[1][1]))) for _ in range(r.choice([1, 2, 3]))]
            return Node("pattern", names, pairs, inner(bound + tuple(names)))
        if form == "if": return Node("if", *self.guard(), inner(), inner())
        if form == "case": return Node("case", [(*self.guard(), inner()) for _ in range(r.choice([1, 2]))], inner() if r.random() < 0.7 else None)
        if form == "box": return Node("box", inner())
        if form == "angle": return Node("angle", inner(), r.choice([None, r.choice(self.vars)[0]]))
        if form == "let":
            # Several of these can have one name, with the parameters in another order.
            again = any(p in "ab" for p, _ in bound)
            params = r.sample([(self.fresh("a") if again else "a", "int"), (self.fresh("b") if again else "b", "name")], r.choice([0, 1, 2]))
            d = Definition(r.choice(["Dd", "Dd", "Ee"]), params, tree=self.tree(depth - 1, bound + tuple(params)))
            d.local = True
            if d.name in self.names_in(d.tree): d.name = self.fresh("Dd")
            use = Node("use", d, self.arguments(d, bound))
            free = [self.fresh("i") for _ in params]
            return Node("let", d, use if r.random() < 0.4 or not params else Node("ex", [(i, t) for i, (_, t) in zip(free, params)], Node("use", d, [("name", i) for i in free])))
        if form == "pass":
            d = next((d for d in self.moves if len(d.params) == 1), None)
            if d is None: return inner()
            t = d.params[0][1]
            w = Definition(self.fresh("Pass"), [("Op", "op"), ("e", t)], tree=Node("and", [Node("op", ("name", "e")), self.look(())]) if r.random() < 0.5 else Node("op", ("name", "e")))
            if r.random() < 0.3:
                g = Definition("Gg", [], tree=w.tree)
                g.local = True
                w.tree = Node("let", g, Node("use", g, []))
            self.definitions.append(w)
            return Node("use", w, [("op", d)] + self.arguments(Definition("", [("e", t)]), bound))
        if form == "walk":
            w = Definition(self.fresh("Walk"), [("n", "int")])
            w.tree = Node("if", "n = 0", lambda s, e: None if e["n"] is BOOM else e["n"] == 0, self.tree(depth - 1), Node("use", w, [("less", "n - 1")]))
            self.definitions.append(w)
            return Node("use", w, self.arguments(Definition("", [("n", "int")]), bound)) if r.random() < 0.5 else (lambda i: Node("ex", [(i, "int")], Node("use", w, [("name", i)])))(self.fresh("i"))
        w = Definition(self.fresh("Wrap"), [("c", "int")], tree=self.tree(depth - 1, (("c", "int"),)))
        self.definitions.append(w)
        return Node("use", w, self.arguments(Definition("", [("c", "int")]), bound))

    def names_in(self, n): return {d.name for d in self.all_uses(n)}

    def children(self, n):
        k, a = n.kind, n.a
        if k in ("or", "and"): return a[0]
        if k in ("ex", "let"): return [a[1]]
        if k in ("pattern", "all", "implies"): return [a[2]]
        if k == "if": return [a[2], a[3]]
        if k == "case": return [x for _, _, x in a[0]] + ([a[1]] if a[1] else [])
        if k in ("box", "angle", "loose", "denied"): return [a[0]]
        return []

    def all_uses(self, n=None, seen=None):
        """Every definition that is used below n."""
        seen = [] if seen is None else seen
        n = n or self.next
        if n.kind == "use":
            for d in [n.a[0]] + [x for how, x in ((y[0], y[1]) for y in n.a[1]) if how == "op"]:
                if d not in seen:
                    seen.append(d)
                    if d.tree: self.all_uses(d.tree, seen)
        for c in self.children(n): self.all_uses(c, seen)
        return seen

    def module(self, name="T"):
        vs = [v for v, _ in self.vars]
        first = " /\\ ".join(f"{v} \\in {{{', '.join(map(tla, KINDS[t][0]))}}}" for v, t in self.vars)
        lines = [("RECURSIVE " + d.name + "(_)\n" if d.name.startswith("Walk") else "") + f"{d.head()} == {body(d)}" for d in self.definitions]
        invariants = [f"Inv{i} == " + t.format(v=v) for i, (v, t, _) in enumerate(self.invariants)]
        if self.no_boolean and invariants: invariants[-1] = f"Inv{len(invariants) - 1} == IF {self.invariants[-1][1].format(v=self.invariants[-1][0])} THEN TRUE ELSE 5"
        return "\n".join([f"---- MODULE {name} ----", "EXTENDS Integers, Sequences, FiniteSets, TLC", "CONSTANT m", "VARIABLES " + ", ".join(vs), f"vars == <<{', '.join(vs)}>>",
                          f"Init == {first}", *lines, f"Next == {text(self.next)}", "Spec == Init /\\ [][Next]_vars",
                          "Bound == TRUE" + "".join(" /\\ " + c[1].format(v=c[0]) for c in self.constraint),
                          f"Moves == {self.step_constraint}' # {self.step_constraint}" if self.step_constraint else "Moves == TRUE",
                          f"View == {self.view or vs[0]}", *invariants, "===="]) + "\n"

    def config(self): return super().config() + ("VIEW View\n" if self.view else "")

    # ---------------------------------------- what it means. A step so far is t, None before a part has made it.

    def value(self, x, e):
        if x[0] == "name": return e[x[1]]
        if x[0] == "less": return e["n"] - 1
        return BOOM if x[0] == "boom" else x[1]

    def enter(self, d, given, e): return {**(e if d.local else {}), **{p: x for (p, _), x in zip(d.params, given)}}

    def parts(self, d, s, t, e, bad):
        """The steps by the parts of a definition that has no tree."""
        def ask(p):
            if p is BOOM: bad.add(255)
            return p is not BOOM
        if d in self.checks or t is not None:
            i, f = d.parts[1][0]
            p = e.get("p")
            if p is None or ask(p):
                if f(t[i], p): yield t
            return
        ways = [()]
        for v, what, i, f in d.parts[1]:
            p = e[d.params[i][0]] if i is not None else None
            if not ways or p is not None and not ask(p): return
            x = s[self.place(v)]
            if what == "guard": ways = ways if f(x, p) else []
            else: ways = [w + (n,) for w in ways for n in f(x, p)]
        yield from ways

    def walk(self, n, s, t, e, bad, want=None):
        """The steps (t, what is known) by n. Without want it is the names on the way, as (definition, arguments). With want, a function
        for one observation, only the steps by a use of its action: "yes", or the status that ends the run there."""
        k, a = n.kind, n.a
        go = lambda x, t=t, e=e: self.walk(x, s, t, e, bad, want)
        if want and not self.leads(n, want.name): return
        if k in ("use", "op"):
            d, given = (a[0], [self.value(x, e) for x in a[1]]) if k == "use" else (e["Op"], [self.value(a[0], e)])
            inside = self.enter(d, given, e)
            if want is None:
                if d.parts: yield from ((u, {(d, tuple(given))}) for u in self.parts(d, s, t, inside, bad))
                else: yield from ((u, names | {(d, tuple(given))}) for u, names in self.walk(d.tree, s, t, inside, bad))
                return
            fit = want.fit(d, given) if d.name == want.name else "no"
            if fit != "no": yield from ((u, fit) for u, _ in (((u, 0) for u in self.parts(d, s, t, inside, bad)) if d.parts else self.walk(d.tree, s, t, inside, bad)))
            if fit != "yes" and d.tree: yield from self.walk(d.tree, s, t, inside, bad, want)
        elif k == "guard":
            if a[1](s, e): yield t, set()
        elif k == "or":
            for x in a[0]: yield from go(x)
        elif k == "and":
            for i in (range(len(a[0])) if want else [None]):
                if want and not self.leads(a[0][i], want.name): continue
                ways = [(t, set() if want is None else None)]
                for j, x in enumerate(a[0]):
                    ways = [(u, (names | more) if want is None else more if j == i else names) for w, names in ways for u, more in self.walk(x, s, w, e, bad, want if j == i else None)]
                yield from ways
        elif k in ("ex", "pattern"):
            members = itertools.product(*[VALUES(kind) for _, kind in a[0]]) if k == "ex" else dict.fromkeys(a[1])
            # Members that the log rules out need not be tried, so an error may stay unseen.
            before = set(bad)
            for m in members: yield from go(a[-1], e={**e, **{p: x for (p, _), x in zip(a[0], m)}})
            if want and want.asks and 255 in bad - before: bad.discard(255); bad.add("perhaps")
        elif k == "all":
            members = VALUES(a[1])
            for i in (range(len(members)) if want else [None]):
                ways = [(t, set() if want is None else None)]
                for j, x in enumerate(members):
                    ways = [(u, (names | more) if want is None else more if j == i else names) for w, names in ways for u, more in self.walk(a[2], s, w, {**e, a[0]: x}, bad, want if j == i else None)]
                yield from ways
        elif k == "if":
            true = a[1](s, e)
            if true is None: bad.add(255); return
            yield from go(a[2] if true else a[3])
        elif k == "case":
            for _, f, x in a[0]:
                if f(s, e): yield from go(x); return
            if a[1]: yield from go(a[1])
            else: bad.add(255)
        elif k == "let": yield from go(a[1])
        elif k == "box":
            yield from go(a[0])
            if want is None: yield s, set()
        elif k == "angle":
            i = self.place(a[1]) if a[1] else None
            for u, names in go(a[0]):
                if u != s if i is None else u[i] != s[i]: yield u, names
        elif k == "implies":
            if a[1](s, e): yield from go(a[2])
            elif want is None: yield t, set()
        else:
            true = any(True for _ in self.walk(a[0], s, t, e, bad))
            if true != (k == "denied"): yield t, set() if want is None else 75

    def leads(self, n, name):
        """Whether a use of the name below n can make a step."""
        if n.kind == "denied": return False
        if n.kind == "op": return any(d.name == name for d in self.moves)      # which one it is comes out on the way
        if n.kind == "use":
            d = n.a[0]
            if d.name == name: return True
            passed = [x[1] for x in n.a[1] if x[0] == "op"]
            if passed: return any(p.name == name for p in passed) or any(self.leads(c, name) for c in self.children(d.tree) if c.kind != "op")
            if d.name.startswith("Walk"): return self.leads(d.tree.a[2], name)
            return bool(d.tree) and self.leads(d.tree, name)
        return any(self.leads(c, name) for c in self.children(n))

    def allowed(self, s, t):
        i = self.place(self.step_constraint) if self.step_constraint else None
        return self.inside(t) and (i is None or s[i] != t[i])

    def steps(self, s):
        """[(the next state, the names and arguments that this step has)], and in self.troubles what ends the run here."""
        if s not in self.known:
            out, bad = collections.defaultdict(set), set()
            for t, names in self.walk(self.next, s, None, {}, bad):
                if self.allowed(s, t): out[t] |= names | {("Next", ())}
            self.known[s] = list(out.items()), bad
        return self.known[s][0]

    def troubles(self, s): self.steps(s); return self.known[s][1]

    def keeps(self, s, bad):
        """Whether a state keeps the invariants. The first one that is false settles it."""
        for i, (v, _, f) in enumerate(self.invariants):
            if not f(s[self.place(v)]):
                if not (self.no_boolean and i == len(self.invariants) - 1): return False
                bad.add(255)
                return True
        return True

    def clean(self, s): return self.keeps(s, set())


class Want:
    """What one observation asks of an action."""

    def __init__(self, o):
        self.name, self.ps = o["action"], o.get("params")
        self.asks = bool(self.ps)

    def fit(self, d, given):
        """yes, no, or the status that this argument ends the run with when the step comes about."""
        names = [p for p, _ in d.params]
        if self.ps is None: return "yes"
        if isinstance(self.ps, list):
            if len(self.ps) != len(given): return "no"
            asked = list(zip(self.ps, given))
        else:
            if any(p not in names for p in self.ps): return "no"
            asked = [(j, given[names.index(p)]) for p, j in self.ps.items()]
        if any(x is not BOOM and not isinstance(x, Definition) and not base.fits(j, x) for j, x in asked): return "no"
        open_ = [255 if x is BOOM else 75 for _, x in asked if x is BOOM or isinstance(x, Definition)]
        return open_[0] if open_ else "yes"


class Case(base.Case):
    make = Trees

    def __init__(self, r):
        super().__init__(r)
        self.limit = None
        if r.random() < 0.4: self.change(r)

    def pick_name(self, r, names):
        label = lambda n: (n[0] if isinstance(n[0], str) else n[0].name, [x.name if isinstance(x, Definition) else x for x in n[1]])
        d, given = r.choice(sorted(names, key=lambda n: str(label(n))))
        if isinstance(d, str): return d, given, [], True
        # An argument without a value, or one that is an operator, cannot be in a log.
        some = [(p, x) for (p, _), x in zip(d.params, given) if x is not BOOM and not isinstance(x, Definition)]
        if r.random() < 0.05: return d.name, (0,) * len(given), [p for p, _ in d.params], True
        return d.name, [x for _, x in some], [p for p, _ in some], len(some) == len(given)

    def change(self, r):
        o = r.choice(self.trace)
        if "action" in o and r.random() < 0.3:
            o["action"] = r.choice(sorted(set(self.spec.actions) | {"Next"}))
            if r.random() < 0.7: o.pop("params", None)
            if isinstance(o.get("params"), dict): o["params"] = {k: v for k, v in o["params"].items() if self.has_parameter(o["action"], k)}
        else: super().change(r)

    def has_parameter(self, name, p): return any(p == q for d in self.spec.all_uses() if d.name == name for q, _ in d.params)

    def named(self, o, s):
        """(the states after s that observation o can mean, what ends the run)"""
        spec, bad, out = self.spec, set(), set()
        want = Want(o)
        if want.name == "Next":
            bad |= spec.troubles(s) if want.fit(Definition("Next", []), ()) == "yes" else set()
            return {t for t, _ in spec.steps(s) if self.sees(o, t)} if want.fit(Definition("Next", []), ()) == "yes" else set(), bad
        if not spec.leads(spec.next, want.name): return out, {75}       # every use is denied
        for t, how in spec.walk(spec.next, s, None, {}, bad, want):
            if spec.allowed(s, t) and self.sees(o, t):
                if how == "yes": out.add(t)
                else: bad.add(how)
        return out, bad

    def step_fits(self, o, t, names):
        """For the behaviours that are printed: whether one of the names of a step is the one in the log."""
        if not self.sees(o, t): return False
        return "action" not in o or any((d if isinstance(d, str) else d.name) == o["action"] for d, _ in names)

    def status(self, record=None):
        """The set of the statuses that are right."""
        spec, bad = self.spec, set()
        mark = lambda s, c: (s, c and spec.keeps(s, bad))
        looks = "action" not in self.trace[0]
        now = {mark(s, True) for s in spec.first() if self.hidden or not looks or self.sees(self.trace[0], s)}
        maybe = set()
        def ends():
            if "perhaps" in bad: bad.discard("perhaps"); maybe.add(255)
            return bool(bad)
        for i, o in enumerate(self.trace):
            if ends(): return bad | maybe
            for _ in range(self.hidden):
                for s, _c in now: bad |= spec.troubles(s)
                if ends(): return bad | maybe
                now = now | {mark(t, c) for s, c in now for t, _ in spec.steps(s)}
            if ends(): return bad | maybe
            after = set()
            if i > 0 or not looks:
                for s, c in now:
                    if "action" in o:
                        found, more = self.named(o, s)
                        bad |= more
                    else:
                        bad |= spec.troubles(s)
                        found = {t for t, _ in spec.steps(s) if self.sees(o, t)}
                    after |= {mark(t, c) for t in found}
            if i == 0 and looks or self.stutter and "action" not in o: after |= {(s, c) for s, c in now if self.sees(o, s)}
            if ends(): return bad | maybe
            now = after
            if not now: return {20} | maybe
            if not any(c for _, c in now): return {12} | maybe
        return {0} | maybe

    def graph_spec(self):
        """For TLC: the spec with every step printed, to compare it with the one that is worked out here."""
        vs = ", ".join(v for v, _ in self.spec.vars)
        return f"---- MODULE Graph ----\nEXTENDS T\nSeen == (Bound' {'/\\ Moves' if self.spec.step_constraint else ''}) => PrintT(<<\"step\", <<{vs}>>, <<{vs}>>'>>)\n====\n"

    def ask_tlc(self, folder):
        """Whether TLC finds the steps that are worked out here. It has nothing to say about names, so this returns None or what is wrong."""
        spec = self.spec
        (folder / "Graph.tla").write_text(self.graph_spec())
        (folder / "Graph.cfg").write_text("SPECIFICATION Spec\nCONSTANT m = m\nCHECK_DEADLOCK FALSE\nCONSTRAINT Bound\n" + ("ACTION_CONSTRAINTS Seen Moves\n" if spec.step_constraint else "ACTION_CONSTRAINT Seen\n"))
        code, out = base.run([c.replace("{dir}", str(folder.resolve())) for c in common.tlc_command(500)] + ["-workers", "1", "-config", "Graph.cfg", "Graph.tla"], folder, 120)
        shutil.rmtree(folder / "tlc-states", ignore_errors=True)
        mine, seen, trouble = set(), set(spec.first()), False
        left = list(seen)
        while left:
            s = left.pop()
            trouble = trouble or bool(spec.troubles(s))
            for t, _ in spec.steps(s):
                mine.add((s, t))
                if t not in seen: seen.add(t); left.append(t)
        if trouble: return None if code not in (0, None) else f"TLC ended with {code}, but an error is expected"
        if code != 0: return f"TLC ended with {code}: {out[-500:]}"
        pairs = set()
        for piece in base.re.split(r'<< ?"step",', " ".join(out.split()))[1:]:
            depth, i = 1, 0
            while depth:
                depth += piece.startswith("<<", i) - piece.startswith(">>", i)
                i += 2 if piece[i:i + 2] in ("<<", ">>") else 1
            _, before, after = base.read('<<"step",' + piece[:i])[1]
            pairs.add((before[1], after[1]))
        return None if pairs == mine else f"steps that only TLC has {list(pairs - mine)[:2]}, only here {list(mine - pairs)[:2]}"
