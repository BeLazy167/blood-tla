#!/usr/bin/env python3
"""Compare what stage 3b compiles with the evaluator, on random specs that take many steps.

    python3 test/recalled.py bin/blood-tla [--count 1000] [--seed 1] [--ways ic,ictp] [--jobs 5] [--part 0/1]

These are the specs of sequences.py with operators that use themselves, functions whose domain changes (@@, :>, EXCEPT,
DOMAIN and bags), sets of records with too many possible members for a bit each, a record or a model value in one
variable, SelectSeq, SortSeq and filters of sets that TLC does not list. A few operations in each hundred are ones on
which TLC fails, such as an argument outside the domain.
"""
import argparse, sys, tempfile
from pathlib import Path

import compiled, driver, sequences

CHANGING = {
    "mp": ("map", None), "mq": ("map", None), "bg": ("bag", None), "fb": ("procbag", None), "ml": ("mail", None), "mk": ("mail", None), "le": ("lease", None),
    "es": ("edges", "SUBSET ((0..3) \\X (0..3))"), "tk": ("tick", None), "lg": ("huge", None),
}
FIRST = {"map": "[none \\in {} |-> 0]", "bag": "EmptyBag", "procbag": "[i \\in Procs |-> EmptyBag]", "mail": "{}", "lease": "m1", "tick": "0", "edges": "{<<0, 1>>}", "huge": "Many(65)"}
# How a value of a type stays small enough for a variable.
LIMITED = {"int": "({}) % 5", "bool": "{}", "ints": "({}) \\ {{9}}", "map": "Modest({})", "bag": "Light({})", "mail": "Post({})", "seqint": "First({}, 2)", "name": "{}", "proc": "{}"}


class Maker(sequences.Maker):
    VARIABLES = {**sequences.Maker.VARIABLES, **CHANGING}

    def __init__(self, seed):
        super().__init__(seed)
        self.variables = self.r.sample([v for v in CHANGING if v not in ("tk", "lg")], self.r.choice([1, 2, 2])) + self.variables[: self.r.choice([1, 2])]
        if self.r.random() < 0.3:
            self.variables[0] = "mp" if "mp" not in self.variables else self.variables[0]
        self.variables = list(dict.fromkeys(self.variables))
        # The records of a stored set are made from a number that changes. Otherwise the few that there are get a bit each.
        if any(self.type_of(v) == "mail" for v in self.variables):
            self.variables.append("tk")
        if self.r.random() < 0.1:
            # A stored set of about 64 members, up to which a filter is a word of bits
            self.variables = ["lg", *self.variables[:2]]
        if self.r.random() < 0.4:
            # One that takes the answer of an operator and stays small
            self.variables.append(self.r.choice([v for v in ("b", "x", "S", "sn") if v not in self.variables]))
        # Two variables of one shape, for which an operator could give the answer of the other
        if self.r.random() < 0.4:
            self.variables += [w for v, w in (("mp", "mq"), ("ml", "mk"), ("x", "y")) if v in self.variables and w not in self.variables][:1]
        self.scope = [(v, self.type_of(v)) for v in self.variables]
        self.shared, self.lines = [], []
        self.many = self.r.random() < 0.04
        self.with_keys = self.r.random() < 0.1
        if self.many or self.r.random() < 0.7:
            self.share()

    @staticmethod
    def type_of(v):
        return CHANGING[v][0] if v in CHANGING else sequences.Maker.type_of(v)

    # ---- operators that the branches of a step and the invariants have in common ----

    def share(self):
        """Operators that read variables of this state and of the next, some of them through themselves. Each is
        [name, type, types of its arguments, the variables whose next value it reads, whether it uses itself, whether it takes a
        set of subsets]. One that does has no code of its own, so the evaluator works it out and its values are remembered."""
        types = [self.type_of(v) for v in self.variables if self.type_of(v) in LIMITED]
        for i in range(self.r.choice([1, 2, 3, 4])):
            name = f"S{i}"
            t = self.r.choice(types) if types and self.r.random() < 0.6 else self.r.choice(["int", "bool", "bool", "ints"])
            takes = [self.r.choice([self.type_of(self.r.choice(self.variables)), "int", "proc"]) for _ in range(self.r.choice([0, 1, 1, 2, 2]))]
            takes = ["int" if u in ("any", "fixed") else u for u in takes]
            nexts = set(self.r.sample(self.variables, self.r.randint(0, len(self.variables)))) if self.r.random() < 0.7 else set()
            itself = self.many or self.r.random() < 0.6
            passes = self.many or itself and self.r.random() < 0.5
            names = [self.fresh() for _ in takes]
            scope, primed, errors = self.scope, self.primed, self.errors
            self.scope, self.primed, self.errors = scope + list(zip(names, takes)), nexts, errors / 3
            if itself:
                n = self.fresh()
                self.scope.append((n, "int"))
                last = self.part_of_answer(t)
                op, first = ["P" + n], ["P" + n]
                if not passes: op, first = [], []
                elif t == "int": last = f"({last} + (Cardinality({op[0]}) % 4))"
                again = lambda: f"{name}({', '.join(op + [f'{n} - 1'] + [self.given(u, x) for u, x in zip(takes, names)])})"
                more = {"int": lambda: f"(({self.r.choice([self.value('int', 1), '1'])} + {again()}) % 7)", "bool": lambda: self.r.choice([f"({self.truth(1)} /\\ {again()})", f"({self.truth(1)} \\/ {again()})", f"~{again()}"])}.get(t, again)
                step = self.r.choice([more, more, again])()
                if self.r.random() < 0.5: step = f"(IF {self.truth(1)} THEN {step} ELSE {again()})"
                self.lines += [f"RECURSIVE {name}({', '.join(['_'] * (passes + len(takes) + 1))})", f"{name}({', '.join(first + [n] + names)}) == IF {n} <= 0 THEN {last} ELSE {step}"]
            else:
                self.lines.append(f"{name}{'(' + ', '.join(names) + ')' if names else ''} == {self.part_of_answer(t)}")
            self.scope, self.primed, self.errors = scope, primed, errors
            one = (name, t, takes, nexts, itself, passes)
            if itself and self.r.random() < 0.5:
                # One call for all, so that a condition, a value and each branch take the same expression
                self.lines.append(f"W{i} == {self.called_with(one)}")
                one = (f"W{i}", t, [], nexts, False, False)
            self.shared.append(one)
        if self.r.random() < 0.12 and self.names_of("int"):
            # A search that is written out at first and makes the step too large, so that all of it is written again
            self.lines.append(f"Big == CHOOSE o \\in 0..1 : \\E l \\in 1..50, m \\in 1..50, n \\in 1..150 : (l + m + n + {self.r.choice(self.names_of('int'))}) % 2 = o")

    def part_of_answer(self, t):
        """A value that is seldom written out, because it takes an operator that uses itself or a search."""
        if t == "bool":
            if self.r.random() < 0.1: return f"(IF {self.truth(2)} THEN {self.truth(2)} ELSE {self.r.choice(['1', chr(34) + 'a' + chr(34), '{}'])})"
            return self.pick(lambda: self.truth(2), lambda: f"({self.value('int', 2)} < {self.value('int', 2)})", lambda: f"({self.truth(2)} /\\ Sum({self.value('ints', 1)}) # 1)")
        if t == "int":
            return self.pick(lambda: f"(Sum({{{self.value('int', 1)}, {self.value('int', 1)}}}) % 7)", lambda: f"({self.value('int', 2)} % 7)", lambda: self.value("int", 2))
        return self.value(t, 2)

    def given(self, t, name):
        """An argument for the next call: mostly the same one, or another of its type without a prime, which TLC refuses there."""
        if self.r.random() < 0.6: return name
        primed, self.primed = self.primed, set()
        text = self.value(t, 1)
        self.primed = primed
        return text

    def called_with(self, one):
        name, _, takes, _, itself, passes = one
        arguments = [str(self.r.randint(0, 3)) if self.r.random() < 0.3 else self.how_deep()] if itself else []
        primed = self.primed
        if itself: self.primed = set()
        arguments += [self.value(u, self.r.choice([0, 0, 1, 2])) for u in takes]
        self.primed = primed
        if passes: arguments.insert(0, self.r.choice(["SUBSET {m1}", "SUBSET {m1, m2}"]))
        return f"{name}({', '.join(arguments)})" if arguments else name

    def how_deep(self):
        """How often an operator uses itself, from a variable, so that it cannot be written out for each depth."""
        v = self.r.choice(self.variables)
        t = self.type_of(v)
        if t == "int": return f"({v} % 4)"
        if t in ("ints", "procs", "mail", "edges", "farset", "messages"): return f"(Cardinality({v}) % 4)"
        if t in ("map", "bag"): return f"Cardinality(DOMAIN {v})"
        if t in sequences.ELEMENT: return f"(Len({v}) % 4)"
        return f"(IF {v} = {v} /\\ {self.truth(0)} THEN 3 ELSE 1)"

    def common(self, t, share=0.25):
        """A use of an operator of this type whose variables have all got a next value, or None."""
        if some := [one for one in self.shared if one[1] == t and one[3] <= self.primed]:
            if self.r.random() < share:
                return self.called_with(self.r.choice(some))
        return None

    def between(self):
        """A set of functions with several domains, whose members TLC goes through in its own order."""
        names = self.r.sample(['{"a"}', '{"b"}', '{"a", "b"}', '{"a", "c"}'], self.r.choice([2, 2, 3]))
        sets = [f"[{s} -> {self.r.choice(['0..1', '{1, 2}', '{2, 0}'] if ',' in s else ['0..3', '0..1', '{2, 1}'])}]" for s in names]
        return f"UNION {{{', '.join(sets)}}}"

    def with_old(self, t, d):
        """The new value in an EXCEPT, by operators in a LET or passed on that stand around the @."""
        n, z = "O" + self.fresh(), self.fresh()
        x = lambda *more: self.within([("@", t), *more], lambda: self.value(t, d - 1))
        if t != "int":
            return x()
        return self.pick(x, lambda: "@ + 1", lambda: f"(LET {n}({z}) == {x((z, 'int'))} IN {n}({x()}))", lambda: f"(LET {n}({z}) == {z} + @ IN {n}(@) + {n}({x()}))", lambda: f"(LET {n} == @ IN {n} + {x()})",
                         lambda: f"(LET {n}({z}) == {z} + @ IN Get([{self.value('map', d - 1)} EXCEPT ![{self.r.choice(NAMES)}] = {n}(@)], {self.r.choice(NAMES)}))", lambda: f"Use(LAMBDA {z} : {z} + @, {x()})",
                         lambda: f"Get(Some3({self.r.choice([f'LAMBDA {z} : {z} > @', f'LAMBDA {z} : {z} # @'])}, {self.value('seqint', d - 1)}, {self.value('map', d - 1)}), \"a\")",
                         lambda: f"Get([{self.value('map', d - 1)} EXCEPT ![{self.r.choice(NAMES)}] = Use(LAMBDA {z} : {z} + @, @)], {self.r.choice(NAMES)})")

    def within(self, names, part):
        self.scope += names
        text = part()
        del self.scope[len(self.scope) - len(names):]
        return text

    # ---- values ----

    def key(self, d):
        return self.value("name", d - 1) if self.r.random() < 0.97 or not self.errors else "1"

    def map(self, d):
        if d < 0: return self.r.choice(["[none \\in {} |-> 0]", "<<>>", '("a" :> 1)'])
        m = lambda: self.value("map", d - 1)
        x = lambda: self.value("int", d - 1)
        n = self.fresh()
        return self.pick(lambda: f"({self.key(d)} :> {x()})", lambda: f"({m()} @@ {m()})", lambda: f"(({self.key(d)} :> {x()}) @@ {m()})", lambda: f"({m()} @@ ({self.key(d)} :> {x()}))",
                         lambda: f"[{m()} EXCEPT ![{self.key(d)}] = {x()}]", lambda: f"[{m()} EXCEPT ![{self.key(d)}] = {self.with_old('int', d)}]",
                         lambda: f"Without({m()}, {self.key(d)})", lambda: f"[{n} \\in {{{self.key(d)}, {self.key(d)}}} |-> {x()}]")

    def bag(self, d):
        if d < 0: return self.r.choice(["EmptyBag", 'SetToBag({[k |-> "go"]})'])
        b = lambda: self.value("bag", d - 1)
        return self.pick(lambda: f"({b()} (+) SetToBag({{{self.message(d - 1)}}}))", lambda: f"({b()} (-) SetToBag({{{self.message(d - 1)}}}))", lambda: f"More({b()}, {self.message(d - 1)})",
                         lambda: f"Fewer({b()}, {self.message(d - 1)})", lambda: f"({b()} (+) {b()})", lambda: f"{self.value('procbag', d - 1)}[{self.value('proc', d - 1)}]")

    def procbag(self, d):
        return self.function("procbag", "Procs", "proc", "bag", d)

    def letter(self, d):
        """A record of a kind that has more than 256 values."""
        x = lambda: f"((tk * {self.r.choice([1, 3, 5])} + {self.r.randint(0, 7)}) % 8)" if self.r.random() < 0.7 and "tk" in self.variables else f"({self.value('int', d - 1)} % 8)"
        return self.pick(lambda: f"[k |-> {self.r.choice(NAMES)}, n |-> {x()}, v |-> <<{x()}, {x()}>>]", lambda: f"[k |-> {self.r.choice(NAMES)}, n |-> {x()}, v |-> <<{x()}, 1>>]",
                         lambda: f"[k |-> \"z\", from |-> {self.value('proc', d - 1)}, w |-> [i \\in Procs |-> {x()}]]")

    def mail(self, d):
        if d < 0: return self.r.choice(["{}", '{[k |-> "a", n |-> 1, v |-> <<7, 1>>]}'])
        s = lambda: self.value("mail", d - 1)
        return self.pick(lambda: f"({s()} \\cup {{{self.letter(d)}}})", lambda: f"({s()} \\cup {{{self.letter(d)}}})", lambda: f"({s()} \\cup {{{self.letter(d)}, {self.letter(d)}}})", lambda: f"({s()} \\ {{{self.letter(d)}}})",
                         lambda: f"({s()} {self.r.choice(['\\cup', '\\cap', '\\'])} {s()})", lambda: self.with_name("letter", lambda n: f"{{{n} \\in {s()} : {self.about_letter(n, d)}}}"))

    def about_letter(self, n, d):
        test = self.r.choice([f"{n}.k = {self.r.choice(NAMES)}", f"{n}.k # {self.value('name', 0)}", f"({n}.k # \"z\" => {n}.n {self.r.choice(['<', '=', '>'])} {self.value('int', 0)})",
                              f"({n}.k # \"z\" /\\ {n}.v[1] = {self.value('int', 0)})"])
        return f"{n}.n < 5" if self.r.random() < self.errors * 3 else test

    def lease(self, d):
        return self.pick(lambda: "m1", lambda: f"[node |-> {self.value('proc', d - 1)}, c |-> {self.value('int', d - 1)}]", lambda: f"(IF {self.truth(d - 1)} THEN m1 ELSE [node |-> m2, c |-> {self.value('int', d - 1)}])")

    def tick(self, d):
        return self.r.choice(["tk", "0", "3"])

    def huge(self, d):
        h = "lg" if "lg" in self.variables else "Many(65)"
        if d < 0: return h
        x = self.r.choice(["1", "64", "65", f"(({self.value('int', d - 1)} % 3) + 63)"])
        return self.pick(lambda: f"({h} \\cup {{One({x})}})", lambda: f"({h} \\ {{One({x})}})", lambda: self.with_name("one", lambda n: f"{{{n} \\in {h} : {n}.{self.r.choice(['a # 64', 'a > 0', 'a > 1', 'b # 37'])}}}"), lambda: h)

    def edges(self, d):
        x = lambda: self.r.choice(["0", "1", "2", "3", f"({self.value('int', d - 1)} % 4)"])
        if d < 0: return self.r.choice(["{}", "{<<0, 1>>, <<1, 2>>}"])
        return self.pick(lambda: f"({self.value('edges', d - 1)} \\cup {{<<{x()}, {x()}>>}})", lambda: f"({self.value('edges', d - 1)} \\ {{<<{x()}, {x()}>>}})")

    def value(self, t, d):
        """Now and then a value that an operator works out that uses itself, or one from a function whose domain changes."""
        if d > 0 and (text := self.common(t)):
            return text
        if d > 0 and t == "map" and self.r.random() < 0.08:
            n = self.fresh()
            return f"(CHOOSE {n} \\in {self.between()} : {self.r.choice(['TRUE', f'Get({n}, {self.r.choice(NAMES)}) = 0', f'Cardinality(DOMAIN {n}) >= 1'])})"
        if d > 0 and t == "int" and self.r.random() < 0.2:
            v = lambda u: self.value(u, d - 1)
            return self.pick(lambda: f"Sum({v('ints')})", lambda: f"Fact({v('int')} % 5)", lambda: f"Cardinality(DOMAIN {v('map')})", lambda: f"Get({v('map')}, {self.key(d)})", lambda: f"BagCardinality({v('bag')})",
                             lambda: f"CopiesIn({self.message(d - 1)}, {v('bag')})", lambda: f"Cardinality({v('mail')})", lambda: f"Cardinality(Reach({v('edges')}, {{{self.r.randint(0, 3)}}}))", lambda: f"table[{v('int')} % 4]",
                             lambda: f"Len(SelectSeq({v('seqint')}, LAMBDA z : z > {self.r.randint(0, 2)}))", lambda: f"{v('map')}[{self.key(d)}]" if self.r.random() < self.errors * 5 else f"Largest({v('ints')})")
        if d > 0 and t == "ints" and self.r.random() < 0.15:
            return self.pick(lambda: f"DOMAIN {self.value('seqint', d - 1)}", lambda: f"Reach({self.value('edges', d - 1)}, {{{self.r.randint(0, 3)}}})", lambda: self.with_name("name", lambda n: f"{{Get({self.value('map', d - 1)}, {n}) : {n} \\in DOMAIN {self.value('map', d - 1)}}}"))
        if d > 0 and t == "seqint" and self.r.random() < 0.2:
            q = self.value(t, d - 1)
            if self.r.random() < 0.15: return f"SubSeq({q}, {self.value('int', d - 1)} - {self.r.randint(1, 3)}, {self.value('int', d - 1)} - {self.r.randint(1, 2)})"
            return self.pick(lambda: f"Reversed({q})", lambda: f"SelectSeq({q}, LAMBDA z : z # {self.value('int', 0)})", lambda: f"SortSeq({q}, LAMBDA y, z : y < z)")
        return super().value(t, d)

    def truth(self, d):
        if d > 0 and (text := self.common("bool")):
            return text
        if self.primed and self.r.random() < 0.06:
            some = self.r.sample(sorted(self.primed), self.r.randint(1, min(2, len(self.primed))))
            return f"(UNCHANGED {some[0]})" if len(some) == 1 else f"(UNCHANGED <<{', '.join(some)}>>)"
        if d > 0 and self.r.random() < 0.03:
            a, b, n = self.between()[7:-1], self.between()[7:-1], self.fresh()
            return self.r.choice([f"{{{a}, {b}}} = {{{b}, {a}}}", f"Cardinality({{{a}, {b}}}) = {self.r.randint(2, 5)}", f"(\\E {n} \\in {{{a}, {b}}} : {self.value('map', d - 1)} \\in {n})"])
        mine = [t for t in ("map", "bag", "procbag", "mail", "lease", "edges", "huge") if any(u == t for _, u in self.scope)]
        if d <= 0 or not mine or self.r.random() < 0.45:
            return super().truth(d)
        t = self.r.choice(mine)
        if t == "huge":
            h, n = self.value(t, d - 1), self.fresh()
            some = lambda: f"{{{n} \\in {h} : {self.r.choice([f'{n}.a > {self.r.choice([0, 0, 1, 60])}', f'{n}.b # {self.r.choice([37, 5])}', f'{n}.b % 2 = 0'])}}}"
            return self.r.choice([f"Cardinality({some()}) {self.r.choice(['<', '>'])} {self.r.randint(62, 65)}", f"{some()} {self.r.choice(['=', '#', '\\subseteq'])} {h}", f"{some()} = {some()}", f"(\\E {n} \\in {some()} : {n}.a = {self.r.choice([1, 64, 65])})"])
        v = lambda: self.value(t, d - 1)
        both = lambda: f"{v()} {self.r.choice(['=', '#'])} {v()}"
        n = self.fresh()
        if t == "mail" and self.r.random() < 0.4:
            return self.about_filter(d)
        more = {
            "map": [f"{self.key(d)} \\in DOMAIN {v()}", f"(\\A {n} \\in DOMAIN {v()} : {n} # \"b\")", f"(\\E {n} \\in DOMAIN {v()} : Get({v()}, {n}) = {self.r.randint(0, 2)})", f"DOMAIN {v()} \\subseteq {{\"a\", \"b\"}}", f"{v()} = <<>>", f"{v()} \\in {self.between()}", f"(\\E {n} \\in {self.between()} : {n} = {v()})"],
            "bag": [f"BagIn({self.message(d - 1)}, {v()})", f"(\\E {n} \\in DOMAIN {v()} : {n}.k = \"go\")", f"{v()} = EmptyBag"],
            "procbag": [f"(\\E {n} \\in Procs : BagIn({self.message(d - 1)}, {v()}[{n}]))"],
            "mail": [f"{self.letter(d)} \\in {v()}", f"{v()} \\subseteq {v()}", f"({self.r.choice(['\\A', '\\E'])} {n} \\in {v()} : {self.about_letter(n, d)})", f"{v()} = {{}}", f"Cardinality({v()}) < 3", f"{v()} \\in SUBSET [k : Names, n : 0..7, v : [1..2 -> 0..7]]"],
            "lease": [f"{v()} = m1", f"({v()} \\in [node : Procs, c : Int] \\cup {{m1}})", f"(le # m1 => le.node = {self.r.choice(compiled.MODELS)})" if ("le", "lease") in self.scope else f"{v()} # m1", "le.c < 3" if ("le", "lease") in self.scope and self.r.random() < self.errors * 3 else f"{v()} # m1"],
            "edges": [f"{self.r.randint(0, 3)} \\in Reach({v()}, {{0}})", f"Reach({v()}, {{0}}) = Reach({v()}, {{1}})", f"Path({v()}, 0, {self.r.randint(1, 3)}, 3)"],
        }
        return both() if self.r.random() < 0.3 else self.r.choice(more[t])

    def about_filter(self, d):
        """A filter of a stored set against the set itself, whose members are the ones that tell the two apart."""
        s = self.r.choice([u for u, k in self.scope if k == "mail"])
        part = lambda: self.with_name("letter", lambda m: f"{{{m} \\in {s} : {self.about_letter(m, d)}}}")
        f, n = part(), self.fresh()
        some = self.r.choice(["\\E", "\\A"])
        return self.r.choice([
            f"({some} {n} \\in {s} : {n} {self.r.choice(['\\in', '\\notin'])} {f})", f"{f} {self.r.choice(['=', '#'])} {s}", f"{s} \\subseteq {f}", f"{f} \\subseteq {part()}", f"{f} = {part()}",
            f"Cardinality({f}) < Cardinality({s})", f"({some} {n} \\in {f} : {self.about_letter(n, d)})", f"Cardinality({f} \\cup {part()}) = Cardinality({s})", f"({f} \\cap {part()}) = {{}}",
            f"({s} \\ {f}) = {part()}", f"{s} \\in SUBSET {f}", f"({some} {n} \\in {s} : {{{n}}} \\subseteq {f})", f"(LET F == {f} IN {some} {n} \\in {s} : {n} \\in F)",
            f"Cardinality({{{n} \\in {s} : {n} \\in {f}}}) = {self.r.randint(0, 2)}"])

    # ---- actions ----

    def new_value(self, v):
        if v not in CHANGING:
            return super().new_value(v)
        t = self.type_of(v)
        if t == "tick":
            return self.r.choice(["tk", "(tk + 1) % 5", "(tk + 1) % 5", "(tk + 3) % 5"])
        if t == "huge":
            n = self.fresh()
            return self.pick(lambda: v, lambda: self.huge(1), lambda: f"{{{n} \\in {v} : {n}.{self.r.choice(['a # 64', 'a > 1', 'b # 37', 'b >= 0'])}}}", lambda: f"Many({self.r.randint(64, 67)})")
        if t == "map":
            return self.pick(lambda: f"Modest(({self.key(1)} :> ({self.value('int', 1)} % 3)) @@ {v})", lambda: f"[{v} EXCEPT ![{self.key(1)}] = (@ + 1) % 3]", lambda: f"Without({v}, {self.key(1)})", lambda: f"Modest({self.value('map', 2)})")
        if t == "bag":
            return f"Light({self.pick(lambda: f'More({v}, {self.message(1)})', lambda: f'More({v}, {self.message(1)})', lambda: f'Fewer({v}, {self.message(1)})', lambda: self.value('bag', 2))})"
        if t == "procbag":
            p = self.value("proc", 1)
            return f"[{v} EXCEPT ![{p}] = Light({self.r.choice(['More', 'More', 'Fewer'])}(@, {self.message(1)}))]"
        if t == "mail":
            return f"Post({self.pick(lambda: f'{v} \\cup {{{self.letter(1)}}}', lambda: f'{v} \\cup {{{self.letter(1)}}}', lambda: self.value('mail', 2))})"
        if t == "lease":
            return self.pick(lambda: "m1", lambda: f"[node |-> {self.value('proc', 1)}, c |-> {self.value('int', 1)} % 3]", lambda: f"(IF {v} = m1 THEN {v} ELSE [{v} EXCEPT !.c = (@ + 1) % 3])")
        return self.value(t, 1)

    def leaves(self, rest):
        """Gives these variables their next values, some of them the old ones."""
        parts = []
        for v in self.r.sample(rest, len(rest)):
            t = self.type_of(v)
            if self.r.random() < 0.45: parts.append(self.r.choice([f"UNCHANGED {v}", f"{v}' = {v}"]))
            elif t == "map" and self.r.random() < 0.25: parts.append(f"{v}' \\in {self.between()}")
            elif t == "int" and self.r.random() < 0.2: parts.append(f"{v}' \\in UNION {{{{{self.r.randint(2, 3)}, {self.r.randint(0, 1)}}}, {self.r.randint(0, 1)}..{self.r.randint(1, 2)}}}")
            else: parts.append(f"{v}' = {self.new_value(v)}")
            self.primed.add(v)
        return parts

    def branches(self):
        """Some ways to change the variables, which leave others as they are and work out the last one, or a condition, with one operator."""
        old = set(self.primed)
        one = self.r.choice([s for s in self.shared if s[1] in LIMITED])
        last = [v for v in self.variables if v not in old and v not in one[3] and self.type_of(v) == one[1]]
        ways, same = [], None
        def call():
            # Mostly the same words in each branch, so that only what surrounds them tells the calls apart
            nonlocal same
            if same is None or self.r.random() < 0.3: same = self.called_with(one)
            return same
        for _ in range(self.r.choice([2, 2, 3])):
            self.primed = set(old)
            v = self.r.choice(last) if last and self.r.random() < 0.85 else None
            parts = self.leaves([u for u in self.variables if u not in old and u != v])
            if v and self.r.random() < 0.8 or one[1] != "bool" and v: parts.append(f"{v}' = {LIMITED[one[1]].format(call())}")
            elif one[1] == "bool": parts.append(self.r.choice(["", "~"]) + call() + (f" /\\ {v}' = {v}" if v else ""))
            else: parts.append(f"{call()} {self.r.choice(['=', '#'])} {self.called_with(one)}")
            if self.r.random() < 0.3: parts.insert(0, self.within([], lambda: self.before(old)))
            ways.append("(" + " /\\ ".join(parts) + ")")
        self.primed = old
        return "(" + " \\/ ".join(ways) + ")"

    def before(self, old):
        primed, self.primed = self.primed, set(old)
        text = self.truth(1)
        self.primed = primed
        return text

    def action(self, d):
        """Sometimes a step that goes through a held set or the arguments of a function, or branches that have an operator in common."""
        if d > 0 and any(s[1] in LIMITED for s in self.shared) and self.r.random() < 0.4:
            return self.branches()
        rest = [v for v in self.variables if v not in self.primed and v in CHANGING and self.type_of(v) in ("mail", "map", "bag")]
        if d <= 0 or not rest or self.r.random() < 0.6:
            return super().action(d)
        v = self.r.choice(rest)
        t = self.type_of(v)
        old, n = set(self.primed), self.fresh()
        self.primed = old | {v}
        inner = {"mail": "letter", "map": "name", "bag": "message"}[t]
        after = self.with_name(inner, lambda m: super(Maker, self).action(d - 1).replace(m, n))
        self.primed = old
        s, x = {"mail": (v, f"{v} \\ {{{n}}}"), "map": (f"DOMAIN {v}", f"[{v} EXCEPT ![{n}] = (@ + 1) % 3]"), "bag": (f"DOMAIN {v}", f"Fewer({v}, {n})")}[t]
        guard = self.about_letter(n, 1) if t == "mail" else f"{n} # \"b\"" if t == "map" else f"{n}.k # \"stop\""
        return f"(\\E {n} \\in {s} : {guard} /\\ {v}' = {x} /\\ {after})"

    def first(self):
        return {**super().first(), **FIRST}

    def definitions(self):
        return super().definitions() + [
# The names in these are none of a variable.
            "LOCAL INSTANCE TLC", "LOCAL INSTANCE Bags",
            "RECURSIVE Sum(_)", "Sum(dd) == IF dd = {} THEN 0 ELSE LET aa == CHOOSE aa \\in dd : TRUE IN aa + Sum(dd \\ {aa})",
            "RECURSIVE Fact(_)", "Fact(nn) == IF nn <= 0 THEN 1 ELSE nn * Fact(nn - 1)",
            "RECURSIVE Reversed(_)", "Reversed(qq) == IF qq = <<>> THEN <<>> ELSE Append(Reversed(Tail(qq)), Head(qq))",
            "RECURSIVE Reach(_, _)", "Reach(ee, dd) == LET rr == dd \\cup {aa[2] : aa \\in {ff \\in ee : ff[1] \\in dd}} IN IF rr = dd THEN dd ELSE Reach(ee, rr)",
            "RECURSIVE Path(_, _, _, _)", "Path(ee, aa, bb, nn) == nn > 0 /\\ (<<aa, bb>> \\in ee \\/ \\E zz \\in 0..3 : <<aa, zz>> \\in ee /\\ Path(ee, zz, bb, nn - 1))",
            "table[nn \\in 0..3] == IF nn = 0 THEN 1 ELSE 2 * table[nn - 1]",
            "Largest(dd) == IF dd = {} THEN 0 ELSE CHOOSE aa \\in dd : \\A bb \\in dd : aa >= bb",
            "Get(mm, aa) == IF aa \\in DOMAIN mm THEN mm[aa] ELSE 0", "Without(mm, aa) == [zz \\in DOMAIN mm \\ {aa} |-> mm[zz]]", "Modest(mm) == [zz \\in DOMAIN mm |-> mm[zz] % 3]",
            "More(bb, aa) == IF aa \\in DOMAIN bb THEN [bb EXCEPT ![aa] = @ + 1] ELSE [zz \\in DOMAIN bb \\cup {aa} |-> IF zz = aa THEN 1 ELSE bb[zz]]",
            "Fewer(bb, aa) == IF aa \\notin DOMAIN bb THEN bb ELSE IF bb[aa] = 1 THEN [zz \\in DOMAIN bb \\ {aa} |-> bb[zz]] ELSE [bb EXCEPT ![aa] = @ - 1]",
            "Light(bb) == IF BagCardinality(bb) > 2 THEN EmptyBag ELSE bb", "Post(dd) == IF Cardinality(dd) > 2 THEN {} ELSE dd", "Use(Op(_), zz) == Op(zz)", "Some3(Op(_), qq, mm) == [mm EXCEPT ![\"a\"] = Len(SelectSeq(qq, Op))]",
            "One(nn) == [a |-> nn, b |-> (nn * 37) % 1000]", "Many(nn) == {One(ii) : ii \\in 1..nn}",
        ] + self.lines

    def spec(self):
        text, config = super().spec()
        extra = []
        if self.shared:
            # A test of every state or step with an operator that the steps use too
            self.primed = set()
            for name, primed in (("Again", set()), ("After", set(self.variables))):
                self.primed = primed
                some = [s for s in self.shared if s[3] <= primed]
                if not some or self.r.random() < 0.4: continue
                one = self.r.choice(some)
                x = self.called_with(one)
                extra.append(f"{name} == " + (f"{x} \\/ {self.truth(1)} \\/ {self.truth(1)}" if one[1] == "bool" else f"{x} # {self.value(one[1], 0) if one[1] != 'int' else self.r.randint(1, 7)} \\/ {self.truth(1)}"))
                config += f"{('ACTION_CONSTRAINT' if primed else self.r.choice(['CONSTRAINT', 'CONSTRAINT', 'INVARIANT']))} {name}\n"
        if any(line.startswith("Big") for line in self.lines):
            text = text.replace("\nNext == ", "\nNext == Big >= 0 /\\ ", 1).replace("Big >= 0 /\\ ", "Big >= 0 /\\ (", 1)
            at = text.index("Big >= 0 /\\ (")
            end = text.index("\n", at)
            text = text[:end] + ")" + text[end:]
        if self.r.random() < 0.08:
            # What is printed of the states of an error, where <<>> and a function without arguments may have to be told apart
            v = self.r.choice(self.variables)
            maps = [u for u in self.variables if self.type_of(u) == "map"]
            extra.append(f"Alias == [one |-> {v}, two |-> {f'[{maps[0]} EXCEPT ![{self.r.choice(NAMES)}] = 1]' if maps else v}]")
            config += "ALIAS Alias\n"
        if self.many:
            # Variables that no step changes, so that the others have high numbers
            still = [f"z{i}" for i in range(70)]
            text = text.replace("VARIABLES ", f"VARIABLES {', '.join(still)}, ", 1).replace("\nInit == ", "\nInit == " + " /\\ ".join(f"{v} = 0" for v in still) + " /\\ (", 1)
            for name, tail in (("Init", ")"), ("Next", f") /\\ UNCHANGED <<{', '.join(still)}>>")):
                at = text.index(f"\n{name} == ") + 1
                end = text.index("\n", at)
                text = text[:end] + tail + text[end:]
            text = text.replace("\nNext == ", "\nNext == (", 1)
        return text.replace("\n====\n", "\n" + "".join(line + "\n" for line in extra) + "====\n"), config


NAMES = compiled.NAMES
WAYS = ["ic", "ictp", "iqc", "rcp", "icm", "c", "icu"]

# Faults in what is new: what, the module, the text that is changed, the text it becomes.
# Five more were tried and no spec was found that they give another answer for:
# - signature() in recall.blood without the variables read whole, or without the variable of each part. Each says what the other
#   does, so the first fault here leaves out both.
# - INSIDE = false in read(): the key gets more parts than it needs.
# - held.blood does not ask when a member of a set has no bit: the shapes give a variable bits only when they cover all members.
# - view_words() without TESTING: the step asks at once, and not through the helper, which fails too.
# - written() that says at once that the code is there: until it is done only the function itself can call it.
FAULTS = [
    ("the variables behind a key left out", "recall", """    push_word(whole); push_word(whole_next);
    let mut i: i64 = 0;
    while i < @unsafe { drive.W } { push_word(ld(masks + i * 8)); i = i + 1; }
    i = 0;
    while i < count { let f: i64 = tables.shape_id(ld(shapes + i * 8)); push_word(f); push_word(ld(parts + i * 24 + 8)); push_word(if ld(parts + i * 24 + 8) == 2 { -1 } else { ld(parts + i * 24 + 16) }); i = i + 1; }
""", """    let mut i: i64 = 0;
    while i < @unsafe { drive.W } { push_word(ld(masks + i * 8)); i = i + 1; }
    i = 0;
    while i < count { let f: i64 = tables.shape_id(ld(shapes + i * 8)); push_word(f); push_word(ld(parts + i * 24 + 8)); i = i + 1; }
"""),
    ("an empty place taken for a key of zeros", "tables", "let mut other: i64 = two(tape.XOR, tape.emit(tape.AT, slot, 0, 0), tag);", "let mut other: i64 = int(0);"),
    ("an answer that stays behind when two change places", "tables", "            while i < n { let x: i64 = ld(p + i);", "            while i < n - 8 { let x: i64 = ld(p + i);"),
    ("what prints is remembered", "tables", "        if lex.ranks() != ranks || mem.out_len() != written { link.leave(); }\n", ""),
    ("a test that fails taken for FALSE", "tables", "st(ld(ASKED) + T_ANSWER, UNDECIDED);", "st(ld(ASKED) + T_ANSWER, 0);"),
    ("one table for values of two shapes", "tables", "else if k != shape.HELD { value.push_word(shape.a(s)); value.push_word(shape.b(s)); }", ""),
    ("a name with its value of the last time", "recall", "st(b + 40, NONE); st(b + 48, 0); st(b + 56, 0);", ""),
    ("one table for two values of a name", "recall", "push_word(if ld(b + 8) == FIXED { ld(b + 16) } else if", "push_word(if ld(b + 8) == FIXED { 0 } else if"),
    ("a variable that is not in the key", "recall", "                    code.read_all(code.b_of(d), masks);\n", ""),
    ("the next state taken for this one", "recall", "let d: i64 = ld((if next || made { code.NXT } else { code.CUR }) + v * 8);", "let d: i64 = ld((if made { code.NXT } else { code.CUR }) + v * 8);"),
    ("an answer for this path taken for one of the state", "recall", "        if made || ld(j + J_NEXT) != 0 { code.READ_NEXT = true; }\n", ""),
    ("a member that is not added", "held", "        if !placed { push_word(x); }\n", ""),
    ("\\cap for \\", "held", "== (what == H_CAP) { push_word", "{ push_word"),
    ("\\cup that forgets the second set", "held", "push_members(v); push_members(u);", "push_members(v);"),
    ("\\subseteq that looks at one member", "held", "while i < size(v) && value.member(elem(v, i), u) { i = i + 1; } return if i == size(v)", "while i < 1 && value.member(elem(v, i), u) { i = i + 1; } return if i == 1"),
    ("\\in for any value", "held", "return if value.member(v, the_set(b)) { 1 } else { 0 };", "return 1;"),
    ("an argument of any function", "held", "return if value.member(v, value.arguments(f)) { 1 } else { 0 };", "return 1;"),
    ("a place one too far", "held", "if what == H_POSITION { while i < size(list) && !value.same(v, elem(list, i)) { i = i + 1; } return i; }", "if what == H_POSITION { while i < size(list) && !value.same(v, elem(list, i)) { i = i + 1; } return i + 1; }"),
    ("a loop that begins with the second member", "held", "let i: i64 = tape.emit(tape.CELL, int(0), 0, 0);", "let i: i64 = tape.emit(tape.CELL, int(1), 0, 0);"),
    ("a loop that runs once", "held", "            code.go(ld(r + 16));\n", ""),
    ("the arguments of a sequence from 0", "held", "code.plus(two(tape.SHL, at, int(6)), 64)", "two(tape.SHL, at, int(6))"),
    ("a loop over what is no function", "held", "if arguments { ask_if(tape.GTU, code.plus(k, 0 - value.FCN), int(1), code.Q_KINDS); } else", "if arguments { } else"),
    ("a filter that every member passes", "held", "            if live() { code.go_true(parse.na(n), env, false, no); }\n", ""),
    ("a loop over a filtered set that takes every member", "held", "if b_of(d) == 2 { code.go_if(", "if false { code.go_if("),
    ("a filtered set taken for the whole set in \\in", "code", "let rows: i64 = opened(d);", "let rows: i64 = if ld(d) == ROWS { a_of(d) } else { d };"),
    ("the size of a filtered set taken from the whole set", "held", "tape.pick(two(tape.XOR, bits, int(ALL)), tape.one(tape.COUNT, bits), seqs.fixed_word(seqs.row_at(x), 0))", "seqs.fixed_word(seqs.row_at(x), 0)"),
    ("a filtered set with the wrong members", "held", "if ((tables.third() >> i) & 1) == 1 {", "if ((tables.third() >> (i + 1)) & 1) == 1 {"),
    ("a member added behind all others", "held", "            if c > 0 && !placed { push_word(x); placed = true; }\n", ""),
    ("a loop over a..b without b", "code", "go_if(tape.GT, at, a_of(b_of(s)), end);", "go_if(tape.GE, at, a_of(b_of(s)), end);"),
    ("a value of a list that is no number taken for one", "code", "NO_NUMBER = by_table(a_of(d), others, n);", "NO_NUMBER = int(0);"),
    ("an operator that calls itself for ever", "calls", "        ask_if(tape.GE, depth, int(DEEPEST), code.Q_DEEP);\n", ""),
    ("a call that failed taken for one with a result", "calls", "ask_if(tape.NE, tape.emit(tape.CODE_CALL, 0, 0, ld(f + F_CODE)), int(0), code.Q_DEEP);", "tape.emit(tape.CODE_CALL, 0, 0, ld(f + F_CODE));"),
    ("arguments in the wrong order", "calls", "tape.emit(tape.PUT, int(ld(f + F_GIVEN)), ld(ops + i * 8), i * 8);", "tape.emit(tape.PUT, int(ld(f + F_GIVEN)), ld(ops + (c - 1 - i) * 8), i * 8);"),
    ("the depth of a call that does not go back", "calls", "if code.LIVE { tape.emit(tape.PUT, int(DEPTH), depth, 0); }", ""),
    ("a function that reads the source in place of the new state", "calls", "        if which < 0 { 0 } else { which }", "        0"),
    ("a value in a register across a call of generated code", "x64", "(what(i) == tape.CALL || what(i) == tape.CODE_CALL) { calls = calls + 1; }", "what(i) == tape.CALL { calls = calls + 1; }"),
    ("a filter without its condition", "code", "        if @unsafe { LIVE } { go_true(na(n), e, false, no); }\n    }\n    if when { go(l); put(no); }", "    }\n    if when { go(l); put(no); }"),
    ("a filter without its set", "code", "    go_member(x, known(ld(p + 16)), false, no);\n", ""),
    ("one of a few values where TLC fails", "code", "    if bad > 0 { ask_if(tape.NE, by_table(a_of(y), fails, n), int(0), Q_KINDS); }\n", ""),
    ("the sets of a UNION in the wrong order", "code", "go_through_one(elem(sets, i), rule, env, v, k)", "go_through_one(elem(sets, n - 1 - i), rule, env, v, k)"),
    ("answers that stay behind when the table grows", "tables", "while i < n { st(q + i, ld(p + i)); i = i + 8; }", "while i < n - 8 { st(q + i, ld(p + i)); i = i + 8; }"),
    ("a key found by its first word and its hash", "tables", "while i < k && ld(p + 8 + i * 8) == ld(t + T_KEY + i * 8) { i = i + 1; }", "while i < 1 && ld(p + 8 + i * 8) == ld(t + T_KEY + i * 8) { i = k; }"),
    ("a slot compared by its first word and its hash", "tables", "while i < k { other = two(tape.OR, other, two(tape.XOR, tape.emit(tape.AT, slot, 0, 8 + i * 8), ld(keys + i * 8))); i = i + 1; }", "while i < 1 { other = two(tape.OR, other, two(tape.XOR, tape.emit(tape.AT, slot, 0, 8 + i * 8), ld(keys + i * 8))); i = i + 1; }"),
    ("undecided taken for an answer", "tables", "if code.TESTING { ask_if(tape.EQ, r, int(UNDECIDED), code.Q_KINDS); }\n", ""),
    ("one table for sequences of two lengths", "tables", "if k == shape.SEQ || k == shape.SMALL { let e: i64 = shape_id(shape.b(s)); value.push_word(shape.a(s)); value.push_word(e); }", "if k == shape.SEQ || k == shape.SMALL { let e: i64 = shape_id(shape.b(s)); value.push_word(e); }"),
    ("a number in a key without its lowest value", "tables", "let o: i64 = if shape.kind(s) == shape.NUM { code.plus(ld(l + i * 8), 0 - shape.a(s)) } else { ld(l + i * 8) };", "let o: i64 = ld(l + i * 8);"),
    ("what UNCHANGED reads of the next state", "recall", "if k == N_SQUARE || k == N_ANGLE || k == R_PRIM && na(n) == resolve.P_UNCHANGED { read(if k == R_PRIM { item(nb(n), 0) } else { nb(n) }, true); }", "if k == N_SQUARE || k == N_ANGLE { read(nb(n), true); }"),
    ("more variables than bits", "recall", "if na(n) > 61 { REFUSED = true; }", "if na(n) > 100 { REFUSED = true; }"),
    ("one table for a condition and a value", "recall", "push_word(n); push_word(if condition { 1 } else { 0 });", "push_word(n); push_word(0);"),
    ("an empty function remembered as <<>>", "recall", "if value.lazy(w) || !eval.ALIKE && value.shaped(v) != w { link.leave(); }", "if value.lazy(w) { link.leave(); }"),
    ("a condition that is no boolean", "recall", "if v != value.TRUE && v != value.FALSE { link.leave(); }\n", ""),
    ("a function that gets no entry", "calls", "if ld(f + F_WHICH) == 1 && ACTIVE == 0 { tape.emit(tape.PUT, int(ENTRY), code.ENTRY_AT, 0); }\n", ""),
    ("the first part of a result for all of it", "calls", "while l != 0 && code.LIVE && i < code.leaf_total(ld(f + F_RESULT)) {", "while l != 0 && code.LIVE && i < 1 {"),
    ("a function with too little room in its second argument", "calls", "while j < k { let t: i64 = wider(form(f, j), ld(given + j * 8)); if t == 0 || !same_form(t, form(f, j)) { j = k + 1; } j = j + 1; }", "while j < 1 { let t: i64 = wider(form(f, j), ld(given + j * 8)); if t == 0 || !same_form(t, form(f, j)) { j = k + 1; } j = j + 1; } j = if j == 1 { k } else { j };"),
    ("a held value of another kind", "held", "let o: i64 = operation(H_SAME, seqs.handle_of(x), int(shape.handle(v)), 0);", "let o: i64 = int(0);"),
    ("a filter of 65 members in 64 bits", "held", "code.go_if(tape.GT, seqs.fixed_word(seqs.row_at(x), 0), int(64), many);", "code.go_if(tape.GT, seqs.fixed_word(seqs.row_at(x), 0), int(65), many);"),
    ("all members taken for none", "held", "if tables.third() == ALL { return tables.first(); }", "if tables.third() == ALL { return shape.handle(value.EMPTY_SET); }"),
    ("a member that cannot be compared with a later one", "held", "let c: i64 = sym.fast_compare(e, x);", "let c: i64 = if placed { 1 } else { sym.fast_compare(e, x) };"),
    ("a sequence without arguments", "held", "if kind_of(v) == value.TUP { code.numbers(size(v)) } else { value.arguments(v) }", "if kind_of(v) == value.TUP { value.EMPTY_SET } else { value.arguments(v) }"),
    ("SubSeq from a number below 0", "seqs", "let from: i64 = if b > code.HIGHEST { b - 4294967296 } else { b };", "let from: i64 = b;"),
    ("a filtered set taken for the whole set in \\subseteq", "code", "let v: i64 = if ld(y) == PART || ld(y) == ROWS { opened(y) } else { y };", "let v: i64 = if ld(y) == PART { opened(y) } else if ld(y) == ROWS { a_of(y) } else { y };"),
    ("an ALIAS that tells the empty functions apart", "search", "if eval.ALIKE && NOT_ALIAS == 0 && ALIAS != 0 && uses_except(ALIAS, arr(0)) {", "if false && eval.ALIKE && NOT_ALIAS == 0 && ALIAS != 0 && uses_except(ALIAS, arr(0)) {"),
    ("sets of functions of one size left out of order", "value", "while i < n && card(ld(base + i * 8 - 8)) < card(ld(base + i * 8)) { i = i + 1; }", "while i < n && card(ld(base + i * 8 - 8)) <= card(ld(base + i * 8)) { i = i + 1; }"),
    ("the stack after a call of generated code", "x64", "    memory(137, RCX, tape.B_CTX, ctx.SP);\n", ""),
    ("a name under a prime taken for its value now", "recall", "mem.put(USED_NAMES, i + 1, mem.at(USED_NAMES, i + 1) | (if primed { 2 } else { 1 }));", "mem.put(USED_NAMES, i + 1, 1);"),
    ("a function that failed and stays", "calls", "        if good { st(f + F_ROUND, x64.ROUND); }\n        else {", "        st(f + F_ROUND, x64.ROUND);\n        if !good && false {"),
    ("the names of the text that took the place of this one", "recall", "    let count: i64 = ld(t + 32); let names: i64 = ld(t + 40);\n    if refused", "    let names: i64 = ld(t + 40); let count: i64 = if ld(t + 32) > 1 { 1 } else { ld(t + 32) };\n    if refused"),
    ("the @ of where a LET stands", "code", "    if ld(a + 8) == H_VALUE { bind(0, H_VALUE, ld(a + 16), 0, rest) } else { bind_to(0, ld(a + B_WHAT), rest) }\n", "    rest\n"),
    ("the @ of an operator that was passed on", "recall", "        if a != 0 && !take(j, a, primed || (how & 2) != 0) { return false; }\n", ""),
    ("the sets of a UNION by their lengths", "code", "go_through_one(elem(sets, i), rule, env, v, k)", "go_through_one(ld(by_length + (i + 1) * 8), rule, env, v, k)"),
    ("a set that is gone through in order", "code", "else if same_order(t, s) { 0 } else if lazy(t) { OTHERWISE } else { t }", "else { 0 }"),
    ("a set that depends on the state taken for one in order", "code", "return if turns(n, e, 0) { OTHERWISE } else { 0 };", "return 0;"),
    ("the first side of a choice for both", "code", "        set_cells(cells, y, t, total);\n        go(end);\n        let back", "        go(end);\n        let back"),
    ("what is given to an operator that primes it", "recall", "if NAME_PRIMED { ARGUMENTS_TOO = true; read_afresh(n); }", ""),
    ("what is given to an operator that was passed on and primes it", "recall", "        if b != 0 && ld(b + 8) == H_OPER && ld(b + 16) != 0 && primes_a_name(ld(b + 16)) { return false; }\n", ""),
    ("an instance's variable under a prime taken for the constant in its WITH", "recall", "        if own { }\n        else if code.name_known(b) {", "        if code.name_known(b) {"),
    ("an operator that uses itself and reads an instance's variable", "calls", " || (ld(t + 24) & (if code.PRIMED { 6 } else { 4 })) != 0 && code.may_be_own()", ""),
    ("<<>> that takes any argument in an EXCEPT", "eval", "        if size(f) == 0 && @unsafe { ALIKE } { let unsure: fn() -> i64 = @unsafe { UNSURE }; unsure(); }", "        if size(f) == 0 && @unsafe { ALIKE } { return f; }"),
]

# By spec: how many states the evaluator expands and how many entries it checks. Each is a state where TLC reports an error
# or a violation, where something is printed, or where a string is made that may be new.
RULES = {
    "at_argument": (0, 1),
    "at_lambda": (0, 0),
    "at_let_calls_let": (0, 1),
    "at_let_deep_path": (0, 0),
    "at_let_in_action": (0, 1),
    "at_let_own_except": (0, 1),
    "at_let_passed_on": (0, 0),
    "at_let_used_outside_too": (0, 1),
    "at_let_with_argument": (0, 1),
    "at_let_without_argument": (0, 1),
    "at_operator_bagofall": (0, 0),
    "at_operator_remembered": (0, 0),
    "at_operator_sortseq": (0, 0),
    "at_recursive_let": (0, 1),
    "at_two_excepts_in_let": (1, 1),
    "at_two_updates": (0, 1),
    "bag_field_missing": (1, 0),
    "bag_in_function": (0, 1),
    "bag_of_messages": (0, 1),
    "bag_plus_minus": (0, 1),
    "code_empty_domain_of_state": (4, 0),
    "code_no_boolean": (1, 0),
    "deep_24_inside_each_other": (0, 0),
    "deep_action": (0, 0),
    "deep_action_and_invariant": (0, 1),
    "deep_deadlock": (0, 0),
    "deep_factorial": (1, 0),
    "deep_function": (0, 0),
    "deep_function_of_state": (0, 0),
    "deep_function_outside": (1, 0),
    "deep_gives_few": (0, 0),
    "deep_grows_before_written": (1, 1),
    "deep_grows_when_written": (0, 1),
    "deep_in_let": (0, 0),
    "deep_makes_string": (1, 0),
    "deep_many_calls": (1, 1),
    "deep_never_ends": (1, 0),
    "deep_of_sequence": (0, 0),
    "deep_operator_argument": (0, 1),
    "deep_overflow": (2, 0),
    "deep_pair_result": (0, 1),
    "deep_prints": (2, 0),
    "deep_reachable": (0, 0),
    "deep_reads_next_state": (0, 0),
    "deep_reads_state": (0, 0),
    "deep_second_stays": (0, 0),
    "deep_sum_in_guard": (0, 1),
    "deep_sum_of_few": (0, 0),
    "deep_sum_of_set": (0, 1),
    "deep_two_that_call_each_other": (0, 0),
    "deep_until_nothing_changes": (0, 0),
    "deep_unused_argument": (4, 0),
    "deep_unused_name": (0, 0),
    "deep_used_name_fails": (1, 0),
    "deep_wider_second": (0, 1),
    "deep_with_small_set": (0, 1),
    "deep_wrong_argument": (1, 0),
    "either_number_or_name": (1, 0),
    "either_record_field_of_none": (1, 0),
    "either_record_or_none": (0, 0),
    "grow_domain_function_or_sequence": (0, 0),
    "grow_domain_loop_order": (0, 1),
    "grow_domain_of_no_function": (1, 0),
    "grow_domain_of_sequence": (0, 0),
    "grow_either_empty": (2, 0),
    "grow_either_empty_function_first": (6, 0),
    "grow_empty_in_alias": (4, 2),
    "grow_except_absent": (7, 0),
    "grow_except_on_empty_sequence": (1, 0),
    "grow_filter_domain": (0, 0),
    "grow_merge": (0, 1),
    "grow_merge_other_order": (0, 0),
    "grow_missing_argument": (1, 0),
    "grow_mixed_keys": (1, 0),
    "grow_new_strings_in_order": (1, 4),
    "grow_prints_before_it_starts_again": (8, 1),
    "grow_reads_next_in_let": (0, 0),
    "held_add_to_other_kinds": (1, 0),
    "held_add_typed_model": (1, 0),
    "held_bits_other_member": (0, 1),
    "held_domain_changes": (1, 0),
    "held_domain_of_either": (4, 0),
    "held_domain_of_sequence": (0, 1),
    "held_empty_against_number": (1, 0),
    "held_equal_to_other_kind": (0, 1),
    "held_filter_all": (0, 0),
    "held_filter_cap": (0, 0),
    "held_filter_cap_literal": (0, 0),
    "held_filter_choose": (0, 0),
    "held_filter_choose_highest": (0, 0),
    "held_filter_cup": (0, 0),
    "held_filter_cup_literal": (0, 0),
    "held_filter_equal": (0, 0),
    "held_filter_equal_empty": (0, 0),
    "held_filter_equal_filters": (0, 0),
    "held_filter_equal_literal": (0, 0),
    "held_filter_error_in_last": (1, 0),
    "held_filter_exists": (0, 0),
    "held_filter_exists_two": (0, 0),
    "held_filter_filter": (0, 0),
    "held_filter_filter_by": (0, 0),
    "held_filter_finite": (0, 0),
    "held_filter_if_side": (0, 0),
    "held_filter_in_except": (0, 0),
    "held_filter_in_function": (0, 0),
    "held_filter_in_record": (0, 0),
    "held_filter_in_sequence": (0, 0),
    "held_filter_in_set": (0, 0),
    "held_filter_invariant": (0, 0),
    "held_filter_large_all": (0, 0),
    "held_filter_large_cap": (0, 0),
    "held_filter_large_cap_literal": (0, 0),
    "held_filter_large_choose": (0, 0),
    "held_filter_large_choose_highest": (0, 0),
    "held_filter_large_cup": (0, 0),
    "held_filter_large_cup_literal": (0, 0),
    "held_filter_large_equal": (0, 0),
    "held_filter_large_equal_empty": (0, 0),
    "held_filter_large_equal_filters": (0, 0),
    "held_filter_large_equal_literal": (0, 0),
    "held_filter_large_exists": (0, 0),
    "held_filter_large_filter": (0, 0),
    "held_filter_large_filter_by": (0, 0),
    "held_filter_large_finite": (0, 0),
    "held_filter_large_if_side": (0, 0),
    "held_filter_large_in_except": (0, 0),
    "held_filter_large_in_function": (0, 0),
    "held_filter_large_in_record": (0, 0),
    "held_filter_large_in_sequence": (0, 0),
    "held_filter_large_in_set": (0, 0),
    "held_filter_large_map": (0, 0),
    "held_filter_large_member": (0, 0),
    "held_filter_large_member_exists": (0, 0),
    "held_filter_large_member_let": (0, 0),
    "held_filter_large_member_loop": (0, 0),
    "held_filter_large_minus": (0, 0),
    "held_filter_large_minus_literal": (0, 0),
    "held_filter_large_not_member": (0, 0),
    "held_filter_large_operator": (0, 0),
    "held_filter_large_power": (0, 0),
    "held_filter_large_power_literal": (0, 0),
    "held_filter_large_union": (0, 0),
    "held_filter_large_within": (0, 0),
    "held_filter_large_within_filters": (0, 0),
    "held_filter_large_within_literal": (0, 0),
    "held_filter_large_written": (0, 0),
    "held_filter_map": (0, 0),
    "held_filter_map_of_member": (0, 0),
    "held_filter_member": (0, 0),
    "held_filter_member_exists": (0, 0),
    "held_filter_member_let": (0, 0),
    "held_filter_member_loop": (0, 0),
    "held_filter_minus": (0, 0),
    "held_filter_minus_literal": (0, 0),
    "held_filter_next_member": (0, 0),
    "held_filter_next_of_two": (0, 0),
    "held_filter_next_subset": (0, 0),
    "held_filter_next_value": (0, 0),
    "held_filter_next_within": (320, 0),
    "held_filter_not_member": (0, 0),
    "held_filter_of_65": (0, 1),
    "held_filter_of_many": (0, 1),
    "held_filter_operator": (0, 0),
    "held_filter_power": (0, 0),
    "held_filter_power_literal": (0, 0),
    "held_filter_power_size": (0, 0),
    "held_filter_primed": (0, 0),
    "held_filter_recursive": (0, 0),
    "held_filter_size": (0, 1),
    "held_filter_subsets": (0, 0),
    "held_filter_takes_the_last": (0, 0),
    "held_filter_then_step": (0, 1),
    "held_filter_union": (0, 0),
    "held_filter_view": (0, 0),
    "held_filter_within": (0, 0),
    "held_filter_within_filters": (0, 0),
    "held_filter_within_literal": (0, 0),
    "held_filter_written": (0, 0),
    "held_kinds": (1, 0),
    "held_large_numbers": (0, 1),
    "held_length_of_number": (1, 0),
    "held_part_fails": (1, 0),
    "held_part_from_below_one": (1, 0),
    "held_part_from_minus_one": (1, 0),
    "held_range_to_unknown_end": (2, 0),
    "held_record_of_other_fields": (0, 0),
    "held_set_choose": (0, 0),
    "held_set_error_after_successor": (1, 0),
    "held_set_guard_filter": (0, 1),
    "held_set_in_invariant_fails": (0, 1),
    "held_set_loop_order": (0, 1),
    "held_set_member_kind": (1, 0),
    "held_set_of_messages": (0, 0),
    "held_set_print_in_filter": (2, 0),
    "held_set_subset": (0, 1),
    "held_set_two_added": (0, 1),
    "held_set_unused": (0, 0),
    "held_set_with_new_members": (0, 0),
    "held_set_within": (0, 0),
    "held_size_of_sequence": (1, 0),
    "held_store_grows": (0, 0),
    "held_tuple_pattern": (0, 0),
    "init_filter_fails": (1, 0),
    "init_lengths_choose": (1, 0),
    "init_lengths_mixed_kinds": (0, 1),
    "init_lengths_order": (0, 1),
    "init_lengths_size_and_order": (0, 0),
    "init_many_in_disjunction": (0, 1),
    "init_many_then_condition": (0, 0),
    "init_sorted_sequences": (0, 1),
    "init_union_of_one_size": (0, 0),
    "member_of_few_fails": (1, 0),
    "member_of_filter_fails": (1, 0),
    "member_of_filter_of_endless": (0, 1),
    "member_of_lengths": (0, 1),
    "member_of_many_sets": (0, 1),
    "member_outside_endless": (0, 1),
    "order_choose": (0, 2),
    "order_choose_from_union": (0, 1),
    "order_error_in_union": (0, 1),
    "order_exists_init": (0, 20),
    "order_init_cap_of_cup": (0, 12),
    "order_init_cup_enum_first": (0, 10),
    "order_init_cup_enum_last": (0, 10),
    "order_init_cup_fcns": (0, 14),
    "order_init_cup_overlap": (0, 14),
    "order_init_cup_products": (0, 8),
    "order_init_cup_ranges": (0, 12),
    "order_init_cup_records": (0, 8),
    "order_init_diff_of_cup": (0, 12),
    "order_init_enum_of_cups": (0, 6),
    "order_init_fcns_to_union": (0, 50),
    "order_init_filter_of_cup": (0, 12),
    "order_init_filter_of_union": (0, 12),
    "order_init_map_of_union": (0, 4),
    "order_init_nothing_to_union": (0, 2),
    "order_init_product_of_union": (0, 12),
    "order_init_records_of_union": (0, 12),
    "order_init_seq_filter": (0, 10),
    "order_init_subset_of_union": (0, 16),
    "order_init_union_fcns": (0, 20),
    "order_init_union_nested": (0, 24),
    "order_init_union_of_map": (0, 8),
    "order_init_union_of_subset": (0, 6),
    "order_init_union_overlap": (0, 24),
    "order_init_union_ranges": (0, 12),
    "order_init_union_same_size": (0, 6),
    "order_init_union_subsets": (0, 12),
    "order_named": (0, 20),
    "order_next_cap_of_cup": (0, 6),
    "order_next_cup_enum_first": (0, 5),
    "order_next_cup_enum_last": (0, 5),
    "order_next_cup_fcns": (0, 7),
    "order_next_cup_overlap": (0, 7),
    "order_next_cup_products": (0, 4),
    "order_next_cup_ranges": (0, 6),
    "order_next_cup_records": (0, 4),
    "order_next_diff_of_cup": (0, 6),
    "order_next_enum_of_cups": (0, 3),
    "order_next_fcns_to_union": (0, 25),
    "order_next_filter_of_cup": (0, 6),
    "order_next_filter_of_union": (0, 6),
    "order_next_map_of_union": (0, 2),
    "order_next_nothing_to_union": (0, 1),
    "order_next_product_of_union": (0, 6),
    "order_next_records_of_union": (0, 6),
    "order_next_seq_filter": (0, 5),
    "order_next_subset_of_union": (0, 8),
    "order_next_union_fcns": (2, 10),
    "order_next_union_nested": (0, 12),
    "order_next_union_of_map": (0, 4),
    "order_next_union_of_state": (9, 1),
    "order_next_union_of_subset": (0, 3),
    "order_next_union_overlap": (2, 12),
    "order_next_union_ranges": (0, 6),
    "order_next_union_same_size": (0, 3),
    "order_next_union_subsets": (0, 6),
    "order_operator": (0, 10),
    "order_state_set": (1, 1),
    "order_two_variables": (0, 30),
    "own_constant_in_primed_recursion": (0, 1),
    "own_constant_in_recursive_operator": (0, 0),
    "own_constant_primed_by_name": (2, 2),
    "own_constant_primed_by_operator": (2, 2),
    "prime_by_operator_in_recursion": (0, 1),
    "prime_by_operator_in_recursion_next": (0, 0),
    "prime_by_operator_remembered": (0, 1),
    "prime_by_passed_operator": (0, 1),
    "property_of_search": (0, 0),
    "property_of_search_broken": (0, 1),
    "property_of_search_fails": (1, 4),
    "range_of_state": (0, 0),
    "recall_branches_share": (0, 0),
    "recall_branches_share_miss": (0, 1),
    "recall_call_or_value": (0, 0),
    "recall_condition_and_value": (0, 1),
    "recall_condition_or_value": (0, 1),
    "recall_many_variables": (7, 1),
    "recall_no_boolean": (1, 0),
    "recall_primed_argument": (0, 1),
    "recall_primed_argument_twice": (0, 1),
    "recall_primed_let": (0, 1),
    "recall_same_shape_branches": (0, 0),
    "recall_texts_in_one_place": (0, 0),
    "recall_unchanged_inside": (0, 1),
    "select_by_operator": (0, 1),
    "select_fails": (1, 0),
    "select_from_queue": (0, 0),
    "select_no_boolean": (1, 0),
    "sequences_up_to": (0, 0),
    "sets_unique_choose_moves": (0, 1),
    "sort_no_boolean": (1, 0),
    "sort_queue": (0, 1),
    "table_keys_that_collide": (0, 1),
    "view_error_late": (1, 0),
}


# Specs of which the code does everything without help. A function that is left out, or a variable with a number that is too high
# and taken for another one, gives the same answers through the evaluator.
NO_HELP = ["deep_second_stays", "recall_many_variables"]


def rules(program, more=""):
    wrong = compiled.rules(program, RULES, "ic" + more)
    for name in NO_HELP:
        _, text = driver.run(Path(program).resolve(), driver.REPO / "test/semantics" / name, [f"-engine=ic{more}", "-stats"], 10)
        if not (m := driver.STATS.search(text)) or int(m[5]):
            wrong.append(f"{name}: the code called for help {m and int(m[5])} times")
    return wrong


def faulty(folder):
    """Puts all faults into a copy of the sources at once. Returns those whose text is not there exactly once."""
    return compiled.faulty(folder, FAULTS)


def noticed(program, old, number, folder):
    """What finds the fault with this number, or None. old is the program without it, and folder holds random specs."""
    way = f"z{number}"
    if wrong := rules(program, way):
        return f"{len(wrong)} rules, the first {wrong[0]}"
    for spec in [driver.REPO / "test/semantics" / name for name in RULES] + driver.folders(folder):
        found = driver.compare(program, [spec], ["ic" + way], 1, 10, old)[0]
        # A run that takes too long says nothing about the fault.
        if found := [f for f in found if "exit None" not in f[2]]:
            return f"differs on {' '.join(found[0])}"
    return None


def write(folder, seed, count, step=1, program=None):
    compiled.write_all(lambda i: Maker(i).spec(), folder, "r", range(seed, seed + count, step), program)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=1000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--ways", default="ic,ictp")
    p.add_argument("--jobs", type=int, default=5)
    p.add_argument("--part", default="0/1", help="which part of the specs, as 0/4 for the first of four")
    p.add_argument("--keep", help="write the specs here instead of to a folder that is removed")
    p.add_argument("--only-write", action="store_true")
    args = p.parse_args()
    part, parts = map(int, args.part.split("/"))
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(args.keep or temporary)
        write(folder, args.seed + part, args.count - part, parts, args.program)
        if args.only_write:
            return 0
        large = sequences.drop_slow(folder, args.program, args.jobs)
        found, sums = driver.compare(args.program, driver.folders(folder), args.ways.split(","), args.jobs, 40)
    for name, way, text in found[:40]:
        print(f"{name:10} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    print(f"{len(found)} differences, {large} large specs left out")
    return 1 if found or not sums["compared successors"] else 0


if __name__ == "__main__":
    sys.exit(main())
