"""Counts the classes of symmetric states without the checker and without TLC's symmetry.

TLC writes the states of a spec whose config has no SYMMETRY. This module reads their text, applies every permutation to them and
counts how many are left. A spec that treats its model values alike must have as many distinct states with SYMMETRY. The specs
are random: variables of nested types, and steps that only name the model values that a quantifier gives them.
"""
import random
import re
import shutil

from common import read_answer, run, tlc_command

TOKEN = re.compile(r'\s*("(?:[^"\\]|\\.)*"|<<|>>|@@|:>|\|->|-?\d+|\w+|[{}\[\](),])')


def read_value(text):
    """A value as TLC prints it, as nested tuples that Python can sort: a set, a function as pairs, or a word."""
    tokens = TOKEN.findall(text)
    tokens.append("")
    at = 0

    def eat(t=None):
        nonlocal at
        if t is not None and tokens[at] != t:
            raise ValueError(f"{t} and not {tokens[at]} in {text[:80]}")
        at += 1
        return tokens[at - 1]

    def several(end, one):
        items = []
        while tokens[at] != end:
            if items:
                eat(",")
            items.append(one())
        eat(end)
        return items

    def field():
        name = eat()
        eat("|->")
        return ("0string", f'"{name}"'), value()

    def value():
        first = atom()
        if tokens[at] != ":>":
            return first
        eat()
        pairs = [(first, atom())]
        while tokens[at] == "@@":
            eat()
            x = atom()
            eat(":>")
            pairs.append((x, atom()))
        return "3function", tuple(sorted(pairs))

    def atom():
        t = eat()
        if t == "(":
            v = value()
            eat(")")
            return v
        if t == "{": return "2set", tuple(sorted(set(several("}", value))))
        # A tuple is the function on 1..n.
        if t == "<<": return "3function", tuple((("0number", i), v) for i, v in enumerate(several(">>", value), 1))
        if t == "[": return "3function", tuple(sorted(several("]", field)))
        if t[0] == '"': return "0string", t
        if t.lstrip("-").isdigit(): return "0number", int(t)
        return ("0boolean", t) if t in ("TRUE", "FALSE") else ("1model", t)

    v = value()
    eat("")
    return v


def read_states(text):
    states = []
    for block in re.split(r"^State \d+:.*\n", text, flags=re.M)[1:]:
        marks = list(re.finditer(r"^(?:/\\ )?(\w+) = ", block, re.M))
        ends = [m.start() for m in marks[1:]] + [len(block)]
        states.append(tuple(sorted((m[1], read_value(block[m.end():e])) for m, e in zip(marks, ends))))
    return states


def image(v, to):
    kind, x = v
    if kind[0] == "1": return kind, to.get(x, x)
    if kind[0] == "2": return kind, tuple(sorted({image(e, to) for e in x}))
    if kind[0] == "3": return kind, tuple(sorted((image(a, to), image(b, to)) for a, b in x))
    return v


def group(maps, points):
    """All products of the maps, as dictionaries."""
    found = {tuple(points)}
    new = list(found)
    while new:
        new = [p for p in {tuple(m.get(x, x) for x in q) for q in new for m in maps} if p not in found]
        found.update(new)
    return [dict(zip(points, p)) for p in found]


def count_classes(states, maps):
    seen, classes = set(), 0
    for s in states:
        if s in seen:
            continue
        classes += 1
        seen.update(tuple((n, image(v, m)) for n, v in s) for m in maps)
    return classes


# ---------------------------------------------------------------- symmetric specs

class Symmetric:
    """A random spec that treats the members of P and Q alike. p, p2 and q name members that a quantifier picks, s a subset of P."""

    def __init__(self, seed):
        self.r = random.Random(seed)
        n = self.r.choice([2, 2, 3, 3, 3, 4])
        typed = self.r.random() < 0.15
        self.p = [f"A_{i}" if typed else f"m{i}" for i in range(1, n + 1)]
        self.q = [f"n{i}" for i in range(1, self.r.choice([0, 0, 2, 3]) + 1)]
        self.two = bool(self.q)

    def type(self, d):
        """What a variable holds: (a first value, a new value, how a step changes it)."""
        r = self.r
        k = r.choice(["point", "number", "string"] if d == 0 else ["point", "number", "set", "set", "sequence", "sequence", "function", "function", "record", "pair", "partial", "mixed", "wide", "other"])
        if k == "point": return r.choice(["p0", "none"]), r.choice(["p", "p2"]), lambda v: "p"
        if k == "other" and self.two: return "q0", "q", lambda v: "q"
        if k == "number" or k == "other": m = r.choice([2, 3, 90]); return "0", "k", lambda v: f"(({v} + {r.choice([1, 1, 2, 31])}) % {m})"
        if k == "string": return '"a"', '(IF k = 0 THEN "b" ELSE "a")', lambda v: f'(IF {v} = "a" THEN "b" ELSE "a")'
        first, new, change = self.type(d - 1)
        again = first.replace("p0", "p2").replace("q0", "q")        # the same in a step
        if k == "set":
            most = r.choice([1, 2, 2, 3])
            return r.choice(["{}", f"{{{first}}}"]), f"{{{new}}}", lambda v: f"(IF Cardinality({v}) < {most} THEN {v} \\cup {{{new}}} ELSE {{{new}}})"
        if k == "sequence":
            most = r.choice([1, 2, 2, 3])
            return "<<>>", f"<<{new}>>", lambda v: f"(IF Len({v}) < {most} THEN Append({v}, {new}) ELSE Tail({v}))"
        if k == "function":
            over = self.two and r.random() < 0.3
            i, s = ("q", "Q") if over else ("p", "P")
            return f"[i{d} \\in {s} |-> {first}]", f"[i{d} \\in {s} |-> IF i{d} = {i} THEN {new} ELSE {again}]", lambda v: f"[{v} EXCEPT ![{i}] = {change('@')}]"
        if k == "record":
            return f"[a |-> {first}, b |-> 0]", f"[a |-> {new}, b |-> k]", lambda v: r.choice([f"[{v} EXCEPT !.a = {change('@')}]", f"[{v} EXCEPT !.b = 1 - @]"])
        if k == "pair": return f"<<{first}, 0>>", f"<<{new}, k>>", lambda v: f"<<{change(f'{v}[1]')}, k>>"
        # A function whose domain changes has no shape of its own.
        if k == "partial": return "[x \\in {} |-> 0]", f"[x{d} \\in s |-> {new}]", lambda v: f"[x{d} \\in s |-> {new}]"
        # Values of two kinds that TLC can compare, because a model value has no type here.
        if k == "mixed" and self.p[0][0] == "m": return "none", f"(IF k = 0 THEN p ELSE <<{new}>>)".replace("THEN p ELSE", "THEN none ELSE"), lambda v: f"(IF {v} = none THEN {new} ELSE none)"
        n = r.choice([22, 33, 70])
        return "{}", f"{{<<p, {n}>>}}", lambda v: f"(IF Cardinality({v}) < 2 THEN {v} \\cup {{<<p, k * {n - 1} + 1>>}} ELSE {{}})"

    def symmetry(self):
        """The definition, and the same maps for this module."""
        r, p, q = self.r, self.p, self.q
        swaps = lambda s: [{a: b, b: a} for a, b in zip(s, s[1:])]
        all_of = lambda s: f"Permutations({{{', '.join(s)}}})"
        maps, text = swaps(p), all_of(p)
        if len(p) > 2 and r.random() < 0.2:
            turn = dict(zip(p, p[1:] + p[:1]))
            maps, text = [turn], "Turns"
        elif len(p) > 2 and r.random() < 0.2:
            maps, text = swaps(p[1:]), all_of(p[1:])
        elif len(p) > 2 and r.random() < 0.2:
            text = " \\cup ".join(all_of(x) for x in zip(p, p[1:]))
        if q and r.random() < 0.8: maps, text = maps + swaps(q), f"{text} \\cup {all_of(q)}"
        return maps, text

    def spec(self):
        r = self.r
        names = [f"v{i}" for i in range(1, r.choice([1, 2, 2, 3, 3]) + 1)]
        r.shuffle(names)
        types = [self.type(r.choice([1, 2, 2, 3])) for _ in names]
        maps, sym = self.symmetry()
        points = self.p + self.q
        steps = []
        for _ in range(r.choice([1, 2, 3])):
            changed = r.sample(range(len(names)), r.randint(1, len(names)))
            steps.append("(" + " /\\ ".join(f"{n}' = {r.choice([types[i][1], types[i][2](n), types[i][2](n)])}" if i in changed else f"{n}' = {n}" for i, n in enumerate(names)) + ")")
        lines = ["---- MODULE T ----", "EXTENDS Integers, Sequences, FiniteSets, TLC", f"CONSTANTS {', '.join(points)}, none", f"VARIABLES {', '.join(names)}",
                 f"P == {{{', '.join(self.p)}}}", f"Q == {{{', '.join(self.q)}}}",
                 "Turns == {(" + " @@ ".join(f"{a} :> {b}" for a, b in zip(self.p, self.p[1:] + self.p[:1])) + "), (" + " @@ ".join(f"{a} :> {a}" for a in self.p) + ")}",
                 f"Sym == {sym}",
                 "Init == \\E p0 \\in P" + (", q0 \\in Q" if self.q else "") + " : " + " /\\ ".join(f"{n} = {t[0]}" for n, t in zip(names, types)),
                 "Next == \\E p, p2 \\in P, k \\in 0..1" + (", q \\in Q" if self.q else "") + " : \\E s \\in {{p}, {p, p2}, P} : " + " \\/ ".join(steps), "===="]
        config = "INIT Init\nNEXT Next\nCHECK_DEADLOCK FALSE\nCONSTANTS " + " ".join(f"{c} = {c}" for c in [*points, "none"]) + "\n"
        return "\n".join(lines) + "\n", config, group(maps, points)


def expected(folder, seed, most=4000):
    """Writes a spec, and returns how many classes its states have: None when TLC does not finish it or it has too many states."""
    text, config, maps = Symmetric(seed).spec()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "T.tla").write_text(text)
    (folder / "T.cfg").write_text(config)
    answer = run([*tlc_command(500), "-dump", "{dir}/states"], folder, "T.cfg", "T.tla", 8)
    dump = folder / "states.dump"
    try:
        if answer.exit in (150, 151):
            raise ValueError(f"{folder}: TLC refuses the spec")
        if answer.verdict != "ok" or answer.distinct > most:
            return None, answer
        states = read_states(dump.read_text())
        if len(states) != answer.distinct:
            raise ValueError(f"{folder}: read {len(states)} of {answer.distinct} states")
        return count_classes(states, maps), answer
    finally:
        dump.unlink(missing_ok=True)
        shutil.rmtree(folder / "tlc-states", ignore_errors=True)
        (folder / "T.cfg").write_text(config + "SYMMETRY Sym\n")
