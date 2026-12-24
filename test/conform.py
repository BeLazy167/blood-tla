#!/usr/bin/env python3
"""Tests of `blood-tla conform`, which docs/conform.md defines.

    python3 test/conform.py bin/blood-tla [--only written,damaged,random,long,faults] [--cases 1500] [--seed 1] [--jobs 3]
                            [--everystate PROGRAM] [--tlc 40] [--out test/out/conform]

written  cases by hand, each with the status that the definition gives.
damaged  the logs of those cases with random bytes changed: always a verdict, and always JSON with -json.
random   small random specs, with logs of their own behaviours: parts left out, steps not logged, one thing changed. The status comes
         from the definition, worked out here in Python on the whole graph of states. With --everystate that program
         answers too. Java TLC checks a trace spec for each case where the two programs differ, and for --tlc others.
long     valid runs with 600 and 5,000 actors or observations, and the same with one mistake.
faults   builds the program with mistakes planted in it, one for each number of -fault, and expects a check to notice each.
"""
import argparse, collections, itertools, json, os, random, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common

REPO = Path(__file__).resolve().parent.parent
MARK = ".made-by-blood-tla-tests"


def run(command, folder, timeout=60):
    try:
        p = subprocess.run([str(c) for c in command], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        return p.returncode, p.stdout.decode(errors="replace")
    except subprocess.TimeoutExpired:
        return None, ""


# ---------------------------------------------------------------- cases by hand

P = r"""---- MODULE T ----
EXTENDS Integers, Sequences
CONSTANTS m, a, c
ASSUME c = 1
VARIABLES x, y, z
v == <<x, y, z>>
Values == 1
Init == x = 0 /\ y = 0 /\ (
  \/ z = [i \in 1..2 |-> i]
  \/ z = [t \in {<<1, 2>>, <<2, 1>>} |-> 5]
  \/ z = [b \in BOOLEAN |-> b]
  \/ z = [k \in {"a", a} |-> k]
  \/ z = [k \in {m} |-> 0]
  \/ z = {}
  \/ z = {"a", a}
  \/ z = {{1}, {2}}
  \/ z = "q\"r"
  \/ z = -3
  \/ z = [i \in {3} |-> 1]
  \/ z = [i \in {-1} |-> 1]
  \/ z = {[k |-> 1, l |-> 1], [k |-> 1, l |-> 2]}
  \/ z = "none" )
Rest == UNCHANGED <<y, z>>
Add(n) == x < 6 /\ x' = x + n /\ Rest
Pair(p, q) == x' = 10 * p + q /\ Rest
Settle(i, o) == x' = i + o /\ Rest
Report(i) == \E o \in 1..2 : Settle(i, o)
Low(k) == y' = k /\ UNCHANGED <<x, z>>
Guarded(k) == y' = k /\ z' = z
Idle == UNCHANGED v
Twice(k) == y' = 100 + k /\ UNCHANGED <<x, z>>
Wrong == x = 5 /\ x' = Head(<<>>) /\ Rest
Half == x = 4 /\ x' = 5
Next == \/ \E n \in 1..3 : Add(n)
        \/ \E q \in 1..2, p \in 1..3 : Pair(p, q)
        \/ \E i \in {20} : Report(i)
        \/ \E k \in 0..x : Low(k)
        \/ (x = 0 /\ (\E k \in {9} : Guarded(k)) /\ x' = 7)
        \/ (IF y = 0 THEN Twice(1) ELSE Twice(2))
        \/ Wrong
        \/ Half
        \/ (y = 55 /\ Idle)
Spec == Init /\ [][Next]_v
Small == x < 3
Up == x' < 3
N1 == x # 1
N2 == x # 2
N3 == x # 3
Low1 == x <= 1
BadInv == Head(<<>>) = x
====
"""
BASE = "SPECIFICATION Spec\nCONSTANTS m = m a = a\nCHECK_DEADLOCK FALSE\n"
O = '{"state":{"x":0,"z":"none"}}'


def written():
    """(name, status, options, config, lines or text)"""
    def add(name, status, lines, options="", config="", text=None):
        out.append((name, status, options.split(), BASE + config, text if text is not None else "".join(l + "\n" for l in lines)))
    out = []
    act = lambda name, params=None, **state: json.dumps({"action": name, **({} if params is None else {"params": params}), **({"state": state} if state else {})})
    see = lambda **state: json.dumps({"state": state})
    # section 2
    for i, (good, text) in enumerate([
            (1, '{"1":1,"2":2}'), (1, "[1,2]"), (0, "[2,1]"), (1, '{"<<1,2>>":5,"<<2,1>>":5}'), (1, '{"<<1, 2>>":5,"<<2, 1>>":5}'),
            (0, '{"1,2":5,"2,1":5}'), (1, '{"TRUE":true,"FALSE":false}'), (0, '{"true":true,"false":false}'), (1, '{"a":"a","...":0}'),
            (0, '{"a":"a"}'), (1, '{"a":"a","\\u0061":"a"}'), (1, '{"m":0}'), (0, '{"m":1}'), (0, "{}"), (1, "[]"), (1, '{"...":0}'), (1, '["a","a"]'), (0, '["a"]'),
            (0, '["a","a","a"]'), (1, "[[1],[2]]"), (1, "[[2],[1]]"), (0, "[[1],[1]]"), (1, '"q\\"r"'), (1, '"q\\u0022r"'), (0, '"q"'), (1, "-3"),
            (1, "-3.0"), (1, "-30e-1"), (1, "-0.03E+2"), (0, "-3.5"), (0, "3"), (0, '"-3"'), (1, '{"3":1}'), (0, '{"03":1}'), (1, '{"-1":1}'),
            (1, '[{"k":1,"...":0},{"k":1,"...":0}]'), (1, '[{"k":1,"...":0},{"k":1,"l":1}]'), (1, '[{"k":1,"l":2},{"k":1,"...":0}]'),
            (0, '[{"k":1,"l":2},{"k":1,"l":2}]'), (0, '[{"k":1,"...":0}]'), (0, "null"), (0, "true"), (0, '{"1":1,"1":1,"2":2}'), (0, "99999999999999999999")]):
        add(f"value_{i:02}", 0 if good else 20, [f'{{"state":{{"z":{text}}}}}'])
    # the first observation, and what an entry may be
    add("first_state", 0, [see(x=0)])
    add("first_state_wrong", 20, [see(x=1)])
    add("first_action", 0, [act("Add", [2], x=2)])
    add("first_action_wrong", 20, [act("Add", [2], x=0)])
    add("empty_file", 21, [], text="")
    add("blank_file", 21, [], text=" \n\n")
    add("no_observations", 21, ['{"time":1}'])
    add("ignored_entries", 0, [see(x=0), '{"time":1}', "{}", act("Add", [1], x=1)])
    add("null_parts", 0, ['{"action":null,"state":{"x":0}}', '{"action":"Add","params":null,"state":null}'])
    add("array_file", 0, [], text='[ {"state":\n {"x":0}},\n {"action":"Add","params":[1]} ]')
    add("array_file_open", 21, [], text='[ {"state":{"x":0}},')
    add("windows_lines", 0, [], text='\ufeff{"state":{"x":0}}\r\n\r\n{"action":"Add"}\r\n')
    add("no_last_newline", 0, [], text='{"state":{"x":0}}\n{"action":"Add"}')
    for i, bad in enumerate(['{"state":', "5", "[1", '{"state":[1]}', '{"action":5}', '{"action":"Add","params":"1"}', '{"params":[1],"state":{"x":0}}',
                             '{"state":{"x":0}} x', '{"state":{"x":01}}', '{"state":{"x":0,"x":0}}', '{"state":{"nope":1}}', '{"action":"Nope"}',
                             '{"action":"Add","params":{"zz":1}}', '{"state":{"x":0},"state":{"x":0}}', '{"state":{"x":"\\q"}}', '{"state":{"x":0,}}',
                             '{"action":"Rest"}', '{"action":"Small"}']):
        # Rest has a prime and is met on the way, so it is an action.
        add(f"bad_{i:02}", 0 if "Rest" in bad else 21, [O, bad])
    add("bad_control", 21, [O, '{"state":{"z":"no\x00ne"}}'])
    add("bad_utf8", 21, [O, '{"state":{"z":"none\udcff"}}'])
    add("good_utf8", 20, [O, '{"state":{"z":"\u00e9\u20ac\U0001f600"}}'])
    # params
    add("by_place", 0, [O, act("Pair", [3, 1], x=31)])
    add("by_place_swapped", 20, [O, act("Pair", [1, 3])])
    add("by_name", 0, [O, act("Pair", {"q": 1, "p": 3}, x=31)])
    add("by_name_wrong", 20, [O, act("Pair", {"q": 3})])
    add("by_name_some", 0, [O, act("Pair", {"q": 2}, x=32)])
    add("too_few", 20, [O, act("Pair", [3])])
    add("too_many", 20, [O, act("Pair", [3, 1, 1])])
    add("none_given", 0, [O, act("Pair", x=22)])
    add("empty_params", 0, [O, act("Next", [])])
    # which step has which name
    add("inner_name", 0, [O, act("Settle", [20, 2], x=22)])
    add("outer_name", 0, [O, act("Report", [20], x=22)])
    add("outer_name_wrong", 20, [O, act("Report", [20], x=23)])
    add("next_name", 0, [O, act("Next", x=1)])
    add("bound_by_state", 0, [O, act("Add", [2]), act("Low", [2], y=2)])
    add("bound_by_state_out", 20, [O, act("Add", [2]), act("Low", [3])])
    add("joined", 0, [O, act("Guarded", [9], x=7, y=9)])
    add("joined_rest", 20, [O, act("Guarded", [9], x=0)])
    add("joined_guard", 20, [O, act("Add", [1]), act("Guarded", [9])])
    add("if_branch", 0, [O, act("Twice", [1]), act("Twice", [2])])
    add("if_branch_wrong", 20, [O, act("Twice", [2])])
    add("other_action", 20, [O, act("Low", [0], x=1)])
    # hidden steps and second looks
    add("hidden_none", 20, [O, see(x=6, y=0)])
    add("hidden_one", 0, [O, see(x=6, y=0)], "-hidden 1")
    add("hidden_two", 20, [O, see(x=9)], "-hidden 1")
    add("hidden_two_two", 0, [O, act("Add", [3], x=8)], "-hidden 2")
    add("hidden_first", 0, [see(x=3)], "-hidden 1")
    add("hidden_first_none", 20, [see(x=3)])
    add("hidden_first_far", 20, [see(x=6)], "-hidden 1")
    add("hidden_first_action", 0, [act("Add", [3], x=6)], "-hidden 1")
    add("hidden_first_action_far", 20, [act("Add", [3], x=9)], "-hidden 1")
    add("look_not_asked", 20, [O, act("Twice", [1]), see(x=0, y=101)])
    add("look", 0, [O, act("Twice", [1]), see(x=0, y=101)], "-stutter")
    add("look_with_action", 20, [O, act("Twice", [1]), act("Low", x=0, y=101)], "-stutter")
    add("look_after_hidden", 0, [O, see(x=3), see(x=3)], "-stutter")
    # constraints
    add("bound_state", 20, [O, act("Add", [2]), act("Add", [1])], config="CONSTRAINT Small\n")
    add("bound_step", 20, [O, act("Add", [2]), act("Add", [1])], config="ACTION_CONSTRAINT Up\n")
    add("bound_off", 0, [O, act("Add", [2]), act("Add", [1])], "-noconstraints", "CONSTRAINT Small\nACTION_CONSTRAINT Up\n")
    add("bound_hidden", 20, [O, act("Low", [3], y=3)], "-hidden 1", "CONSTRAINT Small\n")
    # invariants
    add("broken", 12, [O, act("Add", [2])], config="INVARIANT N2\n")
    add("broken_at_start", 12, [see(x=0)], config="INVARIANT Never\n")
    add("broken_before_mismatch", 12, [O, act("Add", [2]), see(x=77)], config="INVARIANT N2\n")
    add("broken_in_some", 0, [O, act("Add")], config="INVARIANT N2\n")
    add("broken_in_each", 12, [O, act("Add")], config="INVARIANTS N1 N2 N3\n")
    add("broken_hidden", 12, [O, act("Low", [1], y=1)], "-hidden 1", "INVARIANT Never1\n")
    add("broken_on_the_way", 12, [O, act("Add"), act("Add", [3], x=5)], config="INVARIANT N2\n")
    add("clean_way", 0, [O, act("Add"), act("Add", x=5)], config="INVARIANT N2\n")
    add("clean_way_hidden", 0, [O, act("Add", x=4)], "-hidden 1", "INVARIANT N2\n")
    # the limit
    add("limit_over", 22, [O, act("Add")], "-limit 2")
    add("limit_reached", 0, [O, act("Add")], "-limit 3")
    # errors
    add("error_in_other", 0, [O, act("Add", [2]), act("Add", [3]), act("Twice", [1])])
    add("error_in_next", 255, [O, act("Add", [2]), act("Add", [3]), see(y=1)])
    add("error_in_named", 255, [O, act("Add", [2]), act("Add", [3]), act("Wrong")])
    add("error_half", 255, [O, act("Add", [1]), act("Add", [3]), act("Half")])
    add("error_invariant", 255, [O], config="INVARIANT BadInv\n")
    add("config_name", 151, [O], config="INVARIANT Nope\n")
    add("config_property", 151, [O], config="PROPERTY Nope\n")
    add("assumption", 10, [O], config="CONSTANT c = 2\n")
    add("parse_error", 150, [O])
    return out


WRITTEN_SPEC = P.replace("BadInv ==", "Never == x > 0\nNever1 == x # 1 /\\ x # 2 /\\ x # 3 /\\ x # 21 /\\ x # 22 /\\ y # 1\nBadInv ==")


# ---------------------------------------------------------------- random specs
# Values: int, ("s", text) a string, ("m", text) a model value, frozenset, ("q", values) a sequence, ("f", ((key, value), ...)).

A, M, MODEL = ("s", "a"), ("s", "m"), ("m", "m")
NAMES = [A, M, MODEL]
DOMAINS = {"int": [0, 1, 2], "name": NAMES}
TEXTS = {"int": "0..2", "name": '{"a", "m", m}'}


def tla(v):
    if isinstance(v, int): return str(v)
    if isinstance(v, frozenset): return "{" + ", ".join(sorted(map(tla, v))) + "}"
    if v[0] == "s": return f'"{v[1]}"'
    if v[0] == "m": return v[1]
    if v[0] == "q": return "<<" + ", ".join(map(tla, v[1])) + ">>"
    return "(" + " @@ ".join(f"{tla(k)} :> {tla(x)}" for k, x in v[1]) + ")"


put = lambda f, k, x: ("f", tuple((q, x if q == k else w) for q, w in f[1]))
got = lambda f, k: dict(f[1])[k]
K, L = ("s", "k"), ("s", "l")
# type: (initial values, updates, guards); an update or guard is (text, parameter type or None, function of value and argument).
KINDS = {
    "int": ([0, 1], [("{v} + 1", None, lambda v, p: [v + 1]), ("{p}", "int", lambda v, p: [p]), ("0", None, lambda v, p: [0]), ("{v} + {p}", "int", lambda v, p: [v + p]),
                     (r"\in 0..1", None, lambda v, p: [0, 1])],
            [("{v} < 3", None, lambda v, p: v < 3), ("{v} # {p}", "int", lambda v, p: v != p), ("{v} >= {p}", "int", lambda v, p: v >= p)], [("{v} < 3", lambda v: v < 3), ("{v} # 2", lambda v: v != 2)]),
    "set": ([frozenset(), frozenset([M])], [(r"{v} \cup {{{p}}}", "name", lambda v, p: [v | {p}]), (r"{v} \ {{{p}}}", "name", lambda v, p: [v - {p}]), ("{{}}", None, lambda v, p: [frozenset()]),
                                            (r'\in {{{{}}, {{"m"}}, {{"m", m}}}}', None, lambda v, p: [frozenset(), frozenset([M]), frozenset([M, MODEL])])],
            [(r"{p} \notin {v}", "name", lambda v, p: p not in v), (r"{p} \in {v}", "name", lambda v, p: p in v)], [("{v} # {{m}}", lambda v: v != frozenset([MODEL])), (r'"a" \notin {v}', lambda v: A not in v)]),
    "seq": ([("q", ()), ("q", (1,))], [("Append({v}, {p})", "int", lambda v, p: [("q", v[1] + (p,))] if len(v[1]) < 4 else [v]), ("<<>>", None, lambda v, p: [("q", ())]), ("<<{p}, {p}>>", "int", lambda v, p: [("q", (p, p))]),
                                       (r"\in {{<<1>>, <<2, 1>>}}", None, lambda v, p: [("q", (1,)), ("q", (2, 1))])],
            [("Len({v}) < 3", None, lambda v, p: len(v[1]) < 3), ("Len({v}) # {p}", "int", lambda v, p: len(v[1]) != p)], [("Len({v}) < 3", lambda v: len(v[1]) < 3), ("{v} # <<2>>", lambda v: v != ("q", (2,)))]),
    "rec": ([("f", ((K, 0), (L, A))), ("f", ((K, 0), (L, MODEL)))], [("[{v} EXCEPT !.k = {p}]", "int", lambda v, p: [put(v, K, p)]), ("[{v} EXCEPT !.l = {p}]", "name", lambda v, p: [put(v, L, p)]), ("[k |-> 2, l |-> {p}]", "name", lambda v, p: [("f", ((K, 2), (L, p)))])],
            [("{v}.k # {p}", "int", lambda v, p: got(v, K) != p), ("{v}.l # {p}", "name", lambda v, p: got(v, L) != p)], [("{v}.k # 1", lambda v: got(v, K) != 1), ('{v}.l # "m"', lambda v: got(v, L) != M)]),
    "fun": ([("f", ((A, 0), (MODEL, 0)))], [('[{v} EXCEPT ![m] = {p}]', "int", lambda v, p: [put(v, MODEL, p)]), ('[{v} EXCEPT !["a"] = {p}]', "int", lambda v, p: [put(v, A, p)]), (r'[k \in {{"a", m}} |-> 0]', None, lambda v, p: [("f", ((A, 0), (MODEL, 0)))])],
            [("{v}[m] # {p}", "int", lambda v, p: got(v, MODEL) != p), ('{v}["a"] < 2', None, lambda v, p: got(v, A) < 2)], [("{v}[m] # 1", lambda v: got(v, MODEL) != 1), ('{v}["a"] # 2', lambda v: got(v, A) != 2)]),
}


class Spec:
    """A random spec: its text, and for each state its steps with all the names they have."""

    def __init__(self, r):
        self.r = r
        self.vars = list(zip("uvw", r.sample(list(KINDS), r.choice([2, 2, 3]))))
        self.actions, self.lines, self.uses = {}, [], []
        for name in ["Aa", "Bb", "Cc"][:r.choice([2, 3])]:
            self.action(name)
        for name in list(self.actions):
            self.use(name)
        self.use(r.choice([n for n, (_, parts) in self.actions.items() if parts]))
        bound = [self.vars[0]] if r.random() < 0.3 else []
        limits = {"int": "{v} <= 4", "seq": "Len({v}) <= 3"}
        self.constraint = [(v, limits[t], (lambda x: x <= 4) if t == "int" else (lambda x: len(x[1]) <= 3)) for v, t in self.vars if t in limits]
        for v, t in bound:
            text, f = r.choice(KINDS[t][3])
            self.constraint.append((v, text, f))
        self.step_constraint = None
        if r.random() < 0.2:
            v, t = r.choice(self.vars)
            self.step_constraint = v
        self.invariants = [(v, *r.choice(KINDS[t][3])) for v, t in r.sample(self.vars, r.choice([0, 1, 1, 2]))]
        self.known = {}

    def action(self, name):
        r = self.r
        params = [("p", r.choice(["int", "name"])), ("q", r.choice(["int", "name"]))][:r.choice([0, 1, 2, 2])]
        parts, texts = [], []
        def fill(option, v):        # an option with one of the parameters, or None
            text, t, f = option
            place = [i for i, (_, k) in enumerate(params) if k == t]
            if t and not place: return None
            i = r.choice(place) if t else None
            return text.format(v=v, p=params[i][0] if t else ""), i, f
        for v, t in self.vars:
            if r.random() < 0.35:
                g = fill(r.choice(KINDS[t][2]), v)
                if g: texts.append(g[0]); parts.append((v, "guard", g[1], g[2]))
        for v, t in self.vars:
            u = fill(r.choice(KINDS[t][1]), v) if r.random() < 0.6 else None
            if u is None: texts.append(f"UNCHANGED {v}"); parts.append((v, "set", None, lambda x, p: [x]))
            else: texts.append(f"{v}' {u[0]}" if u[0].startswith("\\in") else f"{v}' = {u[0]}"); parts.append((v, "set", u[1], u[2]))
        self.actions[name] = (params, parts)
        head = name + ("(" + ", ".join(p for p, _ in params) + ")" if params else "")
        self.lines.append(f"{head} == " + " /\\ ".join(texts))

    def use(self, name):
        """One disjunct of Next: (text with {fits} where the arguments are known, bindings, names of a binding, a guard)."""
        r = self.r
        params, _ = self.actions[name]
        form = r.choice(["plain", "plain", "plain", "swapped", "nested", "wrapped", "guarded", "fixed"])
        ps = [p for p, _ in params]
        call = name + (f"({', '.join(ps)})" if ps else "")
        bounds = [f"{p} \\in {TEXTS[t]}" for p, t in params]
        values = list(itertools.product(*[DOMAINS[t] for _, t in params]))
        names = lambda args: [(name, args)]
        guard = lambda s: True
        text = "{fits}" + call
        if form == "fixed" and params:
            args = r.choice(values)
            values = [args]
            text = "{fits}" + f"{name}({', '.join(map(tla, args))})"
        elif form == "wrapped" and len(params) == 2:
            w = "W" + name + str(len(self.uses))
            self.lines.append(f"{w}(p) == \\E {bounds[1]} : {call}")
            self.actions.setdefault(w, ([params[0]], None))
            names = lambda args: [(name, args), (w, args[:1])]
            text = f"\\E {bounds[0]} : \\E {bounds[1]} : {{fits}}{call}"
            self.uses.append((f"\\E {bounds[0]} : {w}(p)", text, values, name, names, guard))
            return
        elif params:
            if form == "swapped": bounds = bounds[::-1]
            text = (" : ".join(f"\\E {b}" for b in bounds) if form == "nested" else "\\E " + ", ".join(bounds)) + " : " + text
        if form == "guarded":
            v, t = r.choice(self.vars)
            g, f = r.choice(KINDS[t][3])
            i = [n for n, _ in self.vars].index(v)
            guard = lambda s: f(s[i])
            text = f"({g.format(v=v)} /\\ ({text}))"
        self.uses.append((text.replace("{fits}", ""), text, values, name, names, guard))

    def module(self, name="T"):
        vs = [v for v, _ in self.vars]
        first = " /\\ ".join(f"{v} \\in {{{', '.join(map(tla, KINDS[t][0]))}}}" for v, t in self.vars)
        out = [f"---- MODULE {name} ----", "EXTENDS Integers, Sequences, FiniteSets, TLC", "CONSTANT m", "VARIABLES " + ", ".join(vs), f"vars == <<{', '.join(vs)}>>",
               f"Init == {first}", *self.lines, "Next ==\n" + "\n".join(f"  \\/ {u[0]}" for u in self.uses), "Spec == Init /\\ [][Next]_vars",
               "Bound == TRUE" + "".join(" /\\ " + c[1].format(v=c[0]) for c in self.constraint),
               f"Moves == {self.step_constraint}' # {self.step_constraint}" if self.step_constraint else "Moves == TRUE",
               *(f"Inv{i} == " + t.format(v=v) for i, (v, t, _) in enumerate(self.invariants)), "===="]
        return "\n".join(out) + "\n"

    def config(self):
        return ("SPECIFICATION Spec\nCONSTANT m = m\nCHECK_DEADLOCK FALSE\nCONSTRAINT Bound\n" + ("ACTION_CONSTRAINT Moves\n" if self.step_constraint else "")
                + "".join(f"INVARIANT Inv{i}\n" for i in range(len(self.invariants))))

    def place(self, v): return [n for n, _ in self.vars].index(v)
    def inside(self, s): return all(f(s[self.place(v)]) for v, _, f in self.constraint)
    def clean(self, s): return all(f(s[self.place(v)]) for v, _, f in self.invariants)
    def first(self): return [s for s in itertools.product(*[KINDS[t][0] for _, t in self.vars]) if self.inside(s)]

    def steps(self, s):
        """[(the next state, the names and arguments that this step has)]"""
        if s not in self.known:
            out = collections.defaultdict(set)
            for _, _, values, name, names, guard in self.uses:
                if not guard(s): continue
                params, parts = self.actions[name]
                for args in values:
                    ways = [()]
                    for v, what, i, f in parts:
                        x = s[self.place(v)]
                        p = args[i] if i is not None else None
                        if what == "guard": ways = ways if f(x, p) else []
                        else: ways = [w + (n,) for w in ways for n in f(x, p)]
                    for t in ways:
                        if self.inside(t) and (not self.step_constraint or s[self.place(self.step_constraint)] != t[self.place(self.step_constraint)]):
                            out[t] |= set(names(args)) | {("Next", ())}
            self.known[s] = list(out.items())
        return self.known[s]


def logged(r, v, partial=True):
    """A JSON value for v, in one of its forms."""
    if isinstance(v, int): return v if r.random() < 0.95 else float(v)
    if isinstance(v, frozenset):
        l = [logged(r, x) for x in v]
        r.shuffle(l)
        return l
    if v[0] in "sm": return v[1]
    if v[0] == "q":
        l = [logged(r, x) for x in v[1]]
        return l if r.random() < 0.7 else {str(i + 1): x for i, x in enumerate(l)}
    items = [(k[1], logged(r, x)) for k, x in v[1]]
    if partial and r.random() < 0.4: return {**dict(r.sample(items, r.choice([0, 1]))), "...": r.choice([0, None, "x"])}
    r.shuffle(items)
    return dict(items)


def fits(j, v):
    """Section 2 of docs/conform.md, by trying every pairing."""
    if isinstance(j, bool) or j is None: return False
    if isinstance(j, (int, float)): return isinstance(v, int) and j == v
    if isinstance(v, int): return False
    if isinstance(j, str): return not isinstance(v, frozenset) and v[0] in "sm" and v[1] == j
    if isinstance(j, list):
        if isinstance(v, frozenset): return len(j) == len(v) and any(all(map(fits, j, p)) for p in itertools.permutations(v))
        return v[0] == "q" and len(j) == len(v[1]) and all(map(fits, j, v[1]))
    if isinstance(v, frozenset) or v[0] in "sm": return False
    pairs = [(str(i + 1), x) for i, x in enumerate(v[1])] if v[0] == "q" else [(k[1], x) for k, x in v[1]]
    keys = [k for k in j if k != "..."]
    if len(keys) > len(pairs) or "..." not in j and len(keys) != len(pairs): return False
    return any(all(k == p[0] and fits(j[k], p[1]) for k, p in zip(keys, ps)) for ps in itertools.permutations(pairs, len(keys)))


class Case:
    make = Spec

    def __init__(self, r):
        self.spec = spec = self.make(r)
        self.hidden = r.choice([0, 0, 0, 1, 1, 2])
        self.stutter = r.random() < 0.25
        self.limit = r.choice([1, 2, 4, 8]) if r.random() < 0.08 else None
        state = r.choice(spec.first() or [None])
        self.trace = []
        if state is None: self.trace = [{"state": {}}]; return
        fast = r.random() < 0.15        # some runs never log a name
        if r.random() < 0.8: self.trace.append(self.see(r, state, None, 0.9))
        left_out = 0
        for _ in range(r.choice([1, 2, 3, 4, 6])):
            steps = spec.steps(state)
            if not steps: break
            state, names = r.choice(steps)
            if left_out < self.hidden + (r.random() < 0.05) and r.random() < 0.4: left_out += 1; continue
            left_out = 0
            self.trace.append(self.see(r, state, None if fast or r.random() < 0.25 else self.pick_name(r, names), r.choice([0.2, 0.6, 1])))
            if r.random() < (0.3 if self.stutter else 0.04): self.trace.append(self.see(r, state, None, 1))
        if not self.trace: self.trace.append({"state": {}})
        if r.random() < 0.6:
            before = json.dumps(self.trace)
            for _ in range(6):
                if json.dumps(self.trace) == before: self.change(r)

    def pick_name(self, r, names):
        """A name for a step in the log: (the action, arguments, the names of their parameters, whether these are all of them)."""
        name, given = r.choice(sorted(names, key=str))
        return name, given, [p for p, _ in self.spec.actions[name][0]] if given else [], True

    def see(self, r, state, name, share):
        o = {}
        if name:
            o["action"], given, ps, every = name
            if given and r.random() < 0.7:
                js = [logged(r, x) for x in given]
                o["params"] = js if r.random() < 0.6 and every else {p: j for p, j in zip(ps, js) if r.random() < 0.8}
        if not name or r.random() < 0.8:
            o["state"] = {v: logged(r, x) for (v, _), x in zip(self.spec.vars, state) if r.random() < share}
        return o

    def change(self, r):
        """One changed value or step."""
        spec, o = self.spec, r.choice(self.trace)
        what = r.choice(["value", "value", "param", "action", "drop", "swap", "twice"])
        if what == "value" and o.get("state"):
            v = r.choice(list(o["state"]))
            t = dict(spec.vars)[v]
            somewhere = r.choice(spec.first())
            for _ in range(3): somewhere = r.choice([t for t, _ in spec.steps(somewhere)] or [somewhere])
            o["state"][v] = logged(r, somewhere[spec.place(v)])
        elif what == "param" and o.get("params"):
            i = r.choice(range(len(o["params"])) if isinstance(o["params"], list) else list(o["params"]))
            o["params"][i] = r.choice([0, 1, 2, "a", "m"])
            if isinstance(o["params"], list) and r.random() < 0.15: o["params"].append(0)
        elif what == "action" and "action" in o: o["action"] = r.choice(list(spec.actions)); o.pop("params", None)
        elif what == "drop" and len(self.trace) > 1: self.trace.remove(o)
        elif what == "swap" and len(self.trace) > 2: i = r.randrange(1, len(self.trace) - 1); self.trace[i:i + 2] = self.trace[i:i + 2][::-1]
        elif what == "twice": self.trace.insert(self.trace.index(o), json.loads(json.dumps(o)))

    def options(self):
        return ["-hidden", str(self.hidden)] * (self.hidden > 0) + ["-stutter"] * self.stutter + (["-limit", str(self.limit)] if self.limit else [])

    def sees(self, o, s): return all(fits(j, s[self.spec.place(v)]) for v, j in o.get("state", {}).items())
    def step_fits(self, o, t, names):
        if not self.sees(o, t): return False
        if "action" not in o: return True
        ps = o.get("params")
        for name, args in names:
            if name != o["action"]: continue
            if ps is None: return True
            if isinstance(ps, list): good = len(ps) == len(args) and all(map(fits, ps, args))
            else:
                place = [p for p, _ in self.spec.actions[name][0]]
                good = all(fits(j, args[place.index(p)]) for p, j in ps.items())
            if good: return True
        return False

    def status(self, record=None):
        """Section 1 of docs/conform.md. Places are (state, whether all states so far keep the invariants)."""
        spec = self.spec
        mark = lambda s, c: (s, c and spec.clean(s))
        now = {mark(s, True) for s in spec.first()}
        over = lambda places: self.limit and len({s for s, _ in places}) > self.limit
        for i, o in enumerate(self.trace):
            looks = i == 0 and "action" not in o
            if not (looks and not self.hidden) and over(now): return 22
            for _ in range(self.hidden):
                now = now | {mark(t, c) for s, c in now for t, _ in spec.steps(s)}
            if self.hidden and over(now): return 22
            after = set()
            if not looks: after |= {mark(t, c) for s, c in now for t, names in spec.steps(s) if self.step_fits(o, t, names)}
            if looks or self.stutter and "action" not in o: after |= {(s, c) for s, c in now if self.sees(o, s)}
            now = after
            if over(now): return 22
            if record is not None: record.append((i, bool(now), any(c for _, c in now)))
            if not now: return 20
            if not any(c for _, c in now): return 12
        return 0

    def write(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "T.tla").write_text(self.spec.module())
        (folder / "T.cfg").write_text(self.spec.config())
        (folder / "t.jsonl").write_text("".join(json.dumps(o) + "\n" for o in self.trace))
        (folder / "options").write_text(" ".join(self.options()))

    # -------------------------------------------- the same question for TLC, as a spec that goes along the trace

    def predicate(self, j, e, t):
        """The text of `j matches e` for a value e of type t."""
        if t == "int": return f"{e} = {int(j)}" if isinstance(j, (int, float)) and not isinstance(j, bool) and j == int(j) else "FALSE"
        if t == "name": return f'({e} = "{j}"' + (f" \\/ {e} = m" if j == "m" else "") + ")" if isinstance(j, str) else "FALSE"
        if t == "set":
            if not isinstance(j, list): return "FALSE"
            each = "".join(f" /\\ {self.predicate(x, f'g[{i + 1}]', 'name')}" for i, x in enumerate(j))
            return f"(Cardinality({e}) = {len(j)} /\\ \\E g \\in [1..{len(j)} -> {e}] : (\\A i1, i2 \\in 1..{len(j)} : i1 # i2 => g[i1] # g[i2]){each})"
        if t == "seq":
            if isinstance(j, list): j = {str(i + 1): x for i, x in enumerate(j)}
            fields = {str(i): "int" for i in range(1, 6)}
            index = lambda k: k
            size = f"Len({e})"
        else:
            if not isinstance(j, dict): return "FALSE"
            fields = {"k": "int", "l": "name"} if t == "rec" else {"a": "int", "m": "int"}
            index = lambda k: "m" if t == "fun" and k == "m" else f'"{k}"'
            size = "2"
        if not isinstance(j, dict): return "FALSE"
        keys = [k for k in j if k != "..."]
        if any(k not in fields for k in keys): return "FALSE"
        parts = [f"{size} {'>=' if '...' in j else '='} {len(keys)}"]
        for k in keys: parts.append((f"{k} <= {size} /\\ " if t == "seq" else "") + self.predicate(j[k], f"{e}[{index(k)}]", fields[k]))
        return "(" + " /\\ ".join(parts) + ")"

    def trace_spec(self):
        """Prints <<number of observations matched, whether some way there keeps the invariants>> for every state it reaches."""
        spec, kinds = self.spec, dict(self.spec.vars)
        good = " /\\ ".join(["TRUE"] + [f"Inv{i}" for i in range(len(spec.invariants))])
        sees = lambda o, prime: " /\\ ".join(["TRUE"] + [self.predicate(j, v + prime, kinds[v]) for v, j in o.get("state", {}).items()])
        steps = []
        looks_first = "action" not in self.trace[0]
        for i, o in enumerate(self.trace):
            if i > 0 or not looks_first:
                if "action" not in o or o["action"] == "Next": step = "Next" if not o.get("params") else "FALSE"
                else:
                    step = []
                    for _, text, values, name, names, guard in spec.uses:
                        for which, args in names(values[0]):
                            if which != o["action"]: continue
                            params = spec.actions[name][0][:len(args)]
                            # With a fixed call the arguments are written in it, so they are compared here.
                            fixed = len(values) == 1 and params
                            e = [tla(x) for x in values[0]] if fixed else [p for p, _ in params]
                            ps = o.get("params")
                            if ps is None: need = "TRUE"
                            elif isinstance(ps, list): need = "FALSE" if len(ps) != len(args) else " /\\ ".join(["TRUE"] + [self.predicate(j, x, t) for j, x, (_, t) in zip(ps, e, params)])
                            else: need = " /\\ ".join(["TRUE"] + [self.predicate(ps[p], x, t) for x, (p, t) in zip(e, params) if p in ps])
                            step.append("(" + text.replace("{fits}", f"{need} /\\ ") + ")")
                    step = "(" + " \\/ ".join(step or ["FALSE"]) + ")"
                steps.append(f"at = {i} /\\ {step} /\\ ({sees(o, chr(39))}) /\\ at' = {i + 1} /\\ late' = 0")
            if i == 0 and looks_first or self.stutter and "action" not in o:
                steps.append(f"at = {i} /\\ UNCHANGED vars /\\ ({sees(o, '')}) /\\ at' = {i + 1} /\\ late' = 0")
        steps.append(f"at < {len(self.trace)} /\\ late < {self.hidden} /\\ Next /\\ late' = late + 1 /\\ at' = at")
        # Not as an ACTION_CONSTRAINT: TLC tests the state first, and that prints.
        moves = f"({spec.step_constraint}' # {spec.step_constraint} \\/ (at' = at + 1 /\\ UNCHANGED vars /\\ looked'))" if spec.step_constraint else "TRUE"
        body = "\n".join(f"  \\/ {s} /\\ looked' = {'TRUE' if 'UNCHANGED vars /' in s else 'FALSE'}" for s in steps)
        return (f"---- MODULE Along ----\nEXTENDS T\nVARIABLES at, late, good, looked\nKeeps == {good}\nStart == Init /\\ at = 0 /\\ late = 0 /\\ good = Keeps /\\ looked = FALSE\n"
                f"Go == (\n{body}) /\\ {moves} /\\ good' = (good /\\ Keeps')\nShown == Bound => PrintT(<<\"at\", at, good>>)\n====\n")

    def ask_tlc(self, folder):
        (folder / "Along.tla").write_text(self.trace_spec())
        (folder / "Along.cfg").write_text("INIT Start\nNEXT Go\nCONSTANT m = m\nCHECK_DEADLOCK FALSE\nCONSTRAINTS Bound Shown\n")
        code, text = run([c.replace("{dir}", str(folder.resolve())) for c in common.tlc_command(500)] + ["-workers", "1", "-config", "Along.cfg", "Along.tla"], folder, 120)
        shutil.rmtree(folder / "tlc-states", ignore_errors=True)
        if code != 0: return f"TLC ended with {code}: {text[-600:]}"
        reached = collections.defaultdict(set)
        for i, g in re.findall(r'<<"at", (\d+), (TRUE|FALSE)>>', text): reached[int(i)].add(g == "TRUE")
        for i in range(1, len(self.trace) + 1):
            if not reached[i]: return 20
            if True not in reached[i]: return 12
        return 0

    # -------------------------------------------- is the behaviour that was printed a real one?

    def wrong_behaviour(self, answer, status):
        """What is wrong with the behaviour in a -json answer, or None. Lines are numbers of observations here."""
        spec = self.spec
        try: rows = [(b["line"], b["action"], tuple(read(b["state"][v]) for v, _ in spec.vars)) for b in answer["behavior"]]
        except (KeyError, ValueError) as e: return f"cannot be read: {e!r}"
        if rows[0][2] not in spec.first(): return "does not begin in an initial state"
        last, seen, before = None, 0, None
        for i, (line, action, s) in enumerate(rows):
            if line is None:
                last = last + 1 if last is not None else 1
                if i > 0 and s not in dict(spec.steps(before)): return f"state {i + 1} is not reached by a step"
                if i > 0 and last - (seen == 0 and rows[0][0] is None) > self.hidden: return "has too many steps that were not logged"
            else:
                last = 0
                if line != seen + 1: return "leaves an observation out"
                o = self.trace[line - 1]
                if action != o.get("action"): return "names another action"
                names = dict(spec.steps(before)).get(s) if i > 0 else None
                stays = "action" not in o and self.sees(o, s) and (i == 0 or before == s and (self.stutter or line == 1))
                if not stays and (names is None or not self.step_fits(o, s, names)): return f"state {i + 1} does not fit line {line}"
                seen = line
            before = s
        if status == 0 and seen != len(self.trace): return "ends early"
        if status == 0 and not all(spec.clean(s) for *_, s in rows): return "breaks an invariant"
        if status == 12 and all(spec.clean(s) for *_, s in rows): return "keeps the invariants"


def read(text):
    """A value as TLC writes it."""
    toks = re.findall(r'"[^"]*"|<<|>>|\|->|:>|@@|-?\d+|\w+|[][{}(),]', text)
    def value():
        t = toks.pop(0)
        if t == "{" or t == "<<":
            close, out = {"{": "}", "<<": ">>"}[t], []
            while toks[0] != close:
                out.append(value())
                if toks[0] == ",": toks.pop(0)
            toks.pop(0)
            return frozenset(out) if t == "{" else ("q", tuple(out))
        if t in "[(":
            pairs = []
            while True:
                k = ("s", toks.pop(0)) if t == "[" else value()
                toks.pop(0)
                pairs.append((k, value()))
                if toks.pop(0) in "])": return ("f", tuple(sorted(pairs, key=lambda p: (NAMES + [K, L]).index(p[0]))))
        if t[0] == '"': return ("s", t[1:-1])
        return int(t) if re.fullmatch(r"-?\d+", t) else ("m", t)
    return value()


# ---------------------------------------------------------------- long runs

def long_runs(folder):
    """(name, status, files, options)"""
    # Letters leave a box once each, on time or not. What grows is the set of those that have left.
    letters = """---- MODULE T ----
EXTENDS Naturals
CONSTANTS Letters, Late
VARIABLES sent
Init == sent = {}
Send(l, how, days) == /\\ l \\notin sent
                      /\\ IF how = "slow" THEN days <= Late ELSE days = 0
                      /\\ sent' = sent \\cup {l}
Wait(l) == l \\notin sent /\\ UNCHANGED sent
Next == \\E l \\in Letters : Wait(l) \\/ \\E how \\in {"slow", "fast"}, days \\in 0..(Late + 50) : Send(l, how, days)
Spec == Init /\\ [][Next]_sent
====
"""
    counter = """---- MODULE T ----
EXTENDS Naturals, Sequences
VARIABLES n, queue
Init == n = 0 /\\ queue = <<>>
Put(k) == Len(queue) < 3 /\\ queue' = Append(queue, k) /\\ n' = n + 1
Get == queue # <<>> /\\ queue' = Tail(queue) /\\ UNCHANGED n
Next == (\\E k \\in 0..9 : Put(k)) \\/ Get
Spec == Init /\\ [][Next]_<<n, queue>>
====
"""
    out = []
    def add(name, status, spec, config, lines, options=()):
        d = folder / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "T.tla").write_text(spec); (d / "T.cfg").write_text("SPECIFICATION Spec\nCHECK_DEADLOCK FALSE\n" + config); (d / "t.jsonl").write_text("".join(json.dumps(l) + "\n" for l in lines))
        out.append((name, status, d, list(options)))
    for n in (600, 5000):
        config = "CONSTANTS Late = 5 Letters = {" + ", ".join(f'"l{i}"' for i in range(n)) + "}\n"
        sends = [{"state": {"sent": []}}] + [{"action": "Send", "params": [f"l{i}", "fast", 0]} for i in range(n)]
        add(f"letters_{n}", 0, letters, config, sends)
        add(f"letters_{n}_twice", 20, letters, config, sends + [sends[n // 2]])
        add(f"letters_{n}_late", 20, letters, config, sends[:n] + [{"action": "Send", "params": [f"l{n - 1}", "slow", 6]}])
    r = random.Random(7)
    lines, queue, n = [{"state": {"n": 0}}], [], 0
    while len(lines) < 5000:
        if len(queue) < 3 and (not queue or r.random() < 0.5): k = r.randrange(10); queue.append(k); n += 1; lines.append({"action": "Put", "params": [k], "state": {"n": n}})
        else: queue.pop(0); lines.append({"action": "Get", "state": {"queue": list(queue)}})
    add("observations_5000", 0, counter, "", lines)
    add("observations_5000_unnamed", 0, counter, "", [{"state": o.get("state", {})} for o in lines])
    wrong = [dict(o) for o in lines]
    wrong[4500] = {"state": {"n": 1}}
    add("observations_5000_wrong", 20, counter, "", wrong)
    return out


# ---------------------------------------------------------------- mistakes to plant: (file, old text, new text, how often it is there)

FAULTS = [
    ("conform", "while round < HIDDEN &&", "while round <= HIDDEN &&"),
    ("conform", "while round < HIDDEN &&", "while round + 1 < HIDDEN &&"),
    ("conform", "if (!step || STUTTER && action_of(NOW) == 0) &&", "if (!step || action_of(NOW) == 0) &&"),
    ("conform", "if (!step || STUTTER && action_of(NOW) == 0) &&", "if (!step || STUTTER) &&"),
    ("conform", "let good: bool = (from < 0 || clean(from)) &&", "let good: bool ="),
    ("conform", "if CLEAN_NOW == 0 { violated(); }", "if CLEAN_NOW < cnt(NEW) { violated(); }"),
    ("conform", "if STATES_NOW > MOST {", "if STATES_NOW >= MOST {"),
    ("conform", "= search.accepted() && (INTO != TO_FITTING", "= (search.accepted() || true) && (INTO != TO_FITTING"),
    ("conform", "if json.count(params) == eval.FIT_VALUE { 1 }", "if json.count(params) <= eval.FIT_VALUE { 1 }"),
    ("conform", "return if i < json.count(params) { json.item(params, i) }", "return if i < json.count(params) { json.item(params, json.count(params) - 1 - i) }"),
    ("conform", "if met && !good { return; }", "if met { return; }"),
    ("eval", "else if !suits(d, i, v) { return 0; }", "else if !suits(d, i, v) && i == nn(n) - 1 { return 0; }"),
    ("eval", "while j > 0 { c = after(if j == i { BY_NAME } else { 0 }, item(nb(n), j), e, c); st(c + 40, up); j = j - 1; }", "if i > 0 { c = after(BY_NAME, item(nb(n), i), e, c); st(c + 40, up); }"),
    ("eval", "if fit != 1 && STOP == 0 { step_by(b, env, k, inside); }", ""),
    ("json", "|| !rest && n != value.length(v)", ""),
    ("json", "good = moved(j, v, i, base, m);", "good = false;"),
    ("json", "return (t == value.STR || t == value.MODEL) &&", "return t == value.STR &&"),
    ("json", "|| size(v) != count(j) {", "|| size(v) < count(j) {"),
    ("json", "if at(OWNER, base + p) == 0 && part_matches", "if part_matches"),
    # Those that the review of 2026-12-23 planted, F01 to F18 in its order
    ("eval", "if nc(n) != 0 { step_by(nc(n), e, k, up); } else { holds(n, e); }", "if nc(n) == 0 { holds(n, e); }"),
    ("eval", "if q == N_LET { step_by(na(n), let_env(n, e, false), k, up); return; }", "if q == N_LET { return; }"),
    ("eval", "if q == N_SQUARE { step_by(na(n), e, k, up); return; }", "if q == N_SQUARE { return; }"),
    ("eval", "step_by(na(n), e, after(1, nb(n), e, k), up); return;", "step_by(na(n), e, k, up); return;"),
    ("eval", "            step_by(ld(b + 16), ld(b + 24), k, ld(entry(up, na(n)) + 16));\n", ""),
    ("eval", "if d != 0 && resolve.own_name(d) == TARGET && bits(b, inside)", "if d != 0 && q != R_PARAM && resolve.own_name(d) == TARGET && bits(b, inside)"),
    ("eval", "(p != place || STANDS_IN != d) { return -1; }", "p != place { return -1; }"),
    ("eval", "if more { return -1; }", ""),
    ("eval", "if ld(b) == 0 { stands_at(na(n), ld(b + 24), up) } else { -1 };", "stands_at(na(n), ld(b + 24), up);"),
    ("eval", "if ld(c) == BY_NAME { step_by(", "if false && ld(c) == BY_NAME { step_by("),
    ("conform", "config.VIEW = 0; config.SYMMETRY = 0; config.ALIAS", "config.ALIAS"),
    ("conform", "if written(d, j) == s { return -1; }", ""),
    ("conform", "while i < k { if json.key(params, i) == p {", "while i < 0 { if json.key(params, i) == p {"),
    ("conform", "if v != TRUE && v != FALSE && strict {", "if false {"),
    ("conform", "if at(MARKED, 2 * s) != ROUND { STATES_NOW = STATES_NOW + 1; put", "if at(MARKED, 2 * s) != ROUND { put"),
    ("json", "if x == 0 { power = 0; }", ""),
    ("json", "if c >= 55296 && c < 56320 && ldb", "if false && ldb"),
    ("json", "if t != value.TUP && t != value.FCN { return false; }", "if t != value.TUP && t != value.FCN && !(t == value.SET && size(v) == 0 && count(j) == 0) { return false; }"),
    # Others in what that review changed
    ("eval", "if k == N_IF { return if i == 0 { LOOSE } else { FOLLOWED }; }", "if k == N_IF { return FOLLOWED; }"),
    ("eval", "b & MOVES | (b & MAKES) << 1 | (b & DENIES) >> 1", "b"),
    ("eval", "if !GREW { break; }", "break;"),
    ("eval", "let around: i64 = if q == R_LETREF { up } else", "let around: i64 = if q == R_LETREF { 0 } else"),
    ("eval", "if strays(n, up) { with_question(0, 0, n, n, e, k); return; }", ""),
    ("eval", "if bits(n, 0) & 3 == DENIES {", "if false {"),
    ("eval", "else { holds(n, e); }\n", "\n"),
    ("eval", "                c = ld(c + 24);\n            }\n            return;", "                c = k;\n            }\n            return;"),
    ("eval", "if fit == 1 { step(b, env, k); }", "if fit > 0 { step(b, env, k); }"),
    ("resolve", "if ld(d + F_SWAP) == 3 && is_def(ld(d + F_PLAIN)) {", "if false {"),
    ("conform", "if !has_parameter(eval.FIT_DEF, json.key(params, k)) { return 0; }", ""),
    ("conform", "if failed >= 0 { eval.asked_value(failed); }", ""),
    ("conform", "if d == 0 { eval.refuse_question(); }", "if d == 0 { return true; }"),
    ("conform", "let strict: bool = words == 0 && !LENIENT;", "let strict: bool = words == 0;"),
    ("conform", "(ld(words + v / BITS * 8) >>", "(ld(words) >>"),
    ("conform", "if action == 0 && state == 0 && params == 0 {", "if action == 0 && state == 0 {"),
    ("json", "if t != value.TUP && t != value.SET || size(v)", "if size(v)"),
    ("json", "else if c == 34 { in_string = !in_string; }", ""),
    ("json", "&& !(t > from && in_word(last) && in_word(c))", ""),
    ("json", "if e < LARGEST { e =", "if e < 100000 { e ="),
    ("json", "c == 237 && second >= 160 ||", ""),
]


# ---------------------------------------------------------------- the checks

class Report:
    def __init__(self, out, jobs):
        self.out, self.jobs, self.wrong, self.counts, self.notes = out, jobs, [], collections.Counter(), []

    def check(self, name, want, got, text=""):
        self.counts[name.split("/")[0]] += 1
        if want != got: self.wrong.append(f"{name}: status {got}, expected {want}" + (f"\n    {text.strip()[:500]}" if text else ""))

    def all(self, f, things):
        with ThreadPoolExecutor(self.jobs) as pool: return list(pool.map(f, things))


# Actions of a module that is opened with a value of its own for each p.
OPENED = {"M": r"""---- MODULE M ----
EXTENDS Naturals
VARIABLES w, x
Add(a) == a <= w[2] /\ x' = x + a * w[1]
Both(a, b) == LET S(q) == q + b IN x' = x + S(a) * w[1]
Own(p) == x' = x + 100 * w[1] + p
Next == (\E a \in 1..3 : Add(a)) \/ (\E a, b \in 1..2 : Both(a, b)) \/ (\E p \in 5..6 : Own(p))
====
""", "T": r"""---- MODULE T ----
EXTENDS Naturals
VARIABLES x, n
F(p) == INSTANCE M WITH w <- <<p, 2 + p>>
Init == x = 0 /\ n = 0
Reset(r) == x > 5 /\ x' = r
Next == n < 6 /\ n' = n + 1 /\ ((\E p \in 1..2 : F(p)!Next) \/ (\E r \in {0, 1} : Reset(r)))
Spec == Init /\ [][Next]_<<x, n>>
Small == x < 25
====
""", "cfg": "SPECIFICATION Spec\nINVARIANT Small\nCHECK_DEADLOCK FALSE\n"}


def opened():
    """(name, status, options, observations after the initial state)"""
    a = lambda name, params=None, **state: {"action": name, **({} if params is None else {"params": params}), "state": state}
    x = lambda v: {"state": {"x": v}}
    return [
        ("steps", 0, "", [x(3), x(9)]), ("names", 0, "", [a("Add", x=6), a("Reset", [1]), x(2)]), ("no_step", 20, "", [a("Add", x=7)]),
        ("guard", 20, "", [a("Reset", [1])]), ("set", 20, "", [a("Add", x=6), a("Reset", [2])]),
        ("by_place", 0, "", [a("Both", [2, 2, 1], x=6)]), ("by_place_wrong", 20, "", [a("Both", [2, 2, 2], x=6)]),
        ("by_place_without_p", 20, "", [a("Both", [2, 1], x=6)]), ("by_place_long", 20, "", [a("Add", [1, 3, 9], x=3)]),
        ("by_name", 0, "", [a("Both", {"a": 2, "b": 1}, x=6)]), ("by_name_wrong", 20, "", [a("Both", {"a": 1, "b": 1}, x=6)]),
        ("p_by_name", 0, "", [a("Both", {"p": 2, "a": 2}, x=6)]), ("p_by_name_wrong", 20, "", [a("Both", {"p": 1, "a": 2, "b": 1}, x=6)]),
        ("own_p", 12, "", [a("Own", {"p": 6}, x=206)]), ("own_p_hides", 20, "", [a("Own", {"p": 2}, x=205)]), ("own_p_by_place", 12, "", [a("Own", [2, 6], x=206)]),
        ("unknown", 21, "", [a("Add", {"zz": 3})]), ("hidden", 0, "-hidden 1", [x(12)]), ("not_hidden", 20, "", [x(12)]),
        ("broken", 12, "", [x(8), x(16), x(24), x(25)]), ("kept", 0, "", [x(8), x(16), x(24)]),
        ("all_steps", 0, "", [{"state": {"n": i}} for i in range(1, 7)]), ("one_more", 20, "", [{"state": {"n": i}} for i in range(1, 8)]),
    ]


def check_opened(program, rep):
    d = rep.out / "opened"; d.mkdir()
    (d / "M.tla").write_text(OPENED["M"]); (d / "T.tla").write_text(OPENED["T"]); (d / "T.cfg").write_text(OPENED["cfg"])
    for name, status, options, trace in opened():
        (d / f"{name}.jsonl").write_text("".join(json.dumps(o) + "\n" for o in [{"state": {"x": 0}}] + trace))
        code, text = run([*program, "conform", "-trace", f"{name}.jsonl", *options.split(), "-config", "T.cfg", "T.tla"], d)
        rep.counts["opened"] += 1
        if code != status: rep.wrong.append(f"opened/{name}: status {code}, not {status}: {text[-300:]}")


def check_forms(program, rep):
    """The cases of conform_forms.py, plain and with -json, and what some of them have to say."""
    import conform_forms
    root, texts, jobs = rep.out / "forms", {}, []
    for name, modules, config, logs in conform_forms.specs():
        d = root / name
        d.mkdir(parents=True)
        for m, text in modules.items(): (d / f"{m}.tla").write_text(text)
        (d / "T.cfg").write_text(config)
        for log, status, options, content in logs:
            if not isinstance(content, (str, bytes)): content = "".join(json.dumps(o) + "\n" for o in content)
            (d / f"{log}.jsonl").write_bytes(content if isinstance(content, bytes) else content.encode())
            jobs.append((name, log, status, options.split()))
    def one(job):
        name, log, status, options = job
        command = [*program, "conform", "-trace", f"{log}.jsonl", *options]
        return *job, run([*command, "T.tla"], root / name), run([*command, "-json", "-behavior", "T.tla"], root / name)
    words = {0: "conforms", 20: "mismatch", 12: "invariant", 21: "trace-error", 22: "limit", 255: "error", 75: "error", 151: "setup-error"}
    for name, log, status, _, (code, text), (jcode, jtext) in rep.all(one, jobs):
        rep.check(f"forms/{name}/{log}", status, code, text)
        try: answer = json.loads(jtext)
        except ValueError: answer = {"status": f"no JSON: {jtext[:300]}"}
        rep.check(f"forms/{name}/{log} -json", (status, words[status]), (jcode, answer["status"]), jtext)
        texts[name, log] = text, answer
    for name, log, said, fields in conform_forms.outputs():
        text, answer = texts[name, log]
        rep.check(f"forms/{name}/{log} text", True, said in text, f"{said!r} is not in: {text}")
        rep.check(f"forms/{name}/{log} fields", fields, {k: answer.get(k) for k in fields})


def check_written(program, rep):
    def one(case):
        name, status, options, config, text = case
        d = rep.out / "written" / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "T.tla").write_text(WRITTEN_SPEC.replace("Rest ==", "Rest = =") if name == "parse_error" else WRITTEN_SPEC); (d / "T.cfg").write_text(config if "CONSTANT c" in config else config + "CONSTANT c = 1\n"); (d / "t.jsonl").write_bytes(text.encode(errors="surrogateescape"))
        plain = run([*program, "conform", *options, "-trace", "t.jsonl", "-config", "T.cfg", "T.tla"], d)
        return name, status, plain, run([*program, "conform", "-json", "-behavior", *options, "-trace", "t.jsonl", "T.tla"], d)
    words = {0: "conforms", 20: "mismatch", 12: "invariant", 21: "trace-error", 22: "limit", 255: "error", 151: "setup-error", 150: "setup-error", 10: "assumption"}
    for name, status, (code, text), (jcode, jtext) in rep.all(one, written()):
        rep.check("written/" + name, status, code, text)
        try: word = json.loads(jtext)["status"]
        except (ValueError, KeyError): word = f"no JSON: {jtext[:300]}"
        rep.check("written/" + name + " -json", (status, words[status]), (jcode, word))


def check_damaged(program, rep, count, seed):
    """The logs of the written cases with random bytes changed. Every run ends with a verdict, and -json always gives JSON."""
    r, d = random.Random(seed), rep.out / "damaged"
    d.mkdir()
    (d / "T.tla").write_text(WRITTEN_SPEC); (d / "T.cfg").write_text(BASE + "CONSTANT c = 1\n")
    logs = [text.encode(errors="surrogateescape") for *_, text in written() if text]
    pieces = [b'"', b"\\", b"{", b"}", b"[", b"]", b",", b":", b"\n", b"1", b"\\u12", b"\xff", b"\x00", b"-", b"e9", b"..."]
    def one(i):
        with (d / f"{i}.jsonl").open("wb") as f: f.write(damaged[i])
        code, text = run([*program, "conform", "-json", "-trace", f"{i}.jsonl", "T.tla"], d, 20)
        try: json.loads(text)
        except ValueError: return i, code, "no JSON: " + text[:200]
        return i, code, ""
    damaged = []
    for _ in range(count):
        b = bytearray(r.choice(logs))
        for _ in range(r.choice([1, 1, 2, 5])):
            k = r.randrange(len(b) + 1)
            what = r.randrange(3)
            if what == 0: b[k:k] = r.choice(pieces)
            elif what == 1: del b[k:k + 1]
            else: del b[k:]
        damaged.append(bytes(b))
    seen = collections.Counter()
    for i, code, text in rep.all(one, range(count)):
        seen[code] += 1
        rep.check(f"damaged/{i}", (True, ""), (code in (0, 12, 20, 21, 255), text), f"status {code}")
    print("  statuses:", dict(sorted(seen.items(), key=str)))


def random_case(seed, i):
    """Every other one is a tree of forms, from conform_trees.py. They have a set of right statuses."""
    import conform_trees
    return (conform_trees.Case if i % 2 else Case)(random.Random(f"{seed}/{i}"))


def right(want, code): return code in want if isinstance(want, set) else code == want


def check_random(program, rep, cases, seed, everystate=None, tlc=0):
    def one(i):
        case = random_case(seed, i)
        d = rep.out / "random" / f"{i:05}"
        case.write(d)
        want = case.status()
        code, text = run([*program, "conform", *case.options(), "-trace", "t.jsonl", "T.tla"], d)
        jcode, jtext = run([*program, "conform", "-json", "-behavior", *case.options(), "-trace", "t.jsonl", "T.tla"], d)
        real = None
        if jcode in (0, 12):
            try: real = case.wrong_behaviour(json.loads(jtext), jcode)
            except ValueError: real = "no JSON"
        other = run([everystate, "conform", *case.options(), "-trace", "t.jsonl", "-config", "T.cfg", "T.tla"], d) if everystate and not case.limit else None
        asked = None
        if i % 2:
            if i < 2 * tlc: asked = case.ask_tlc(d) or "agrees"
        elif tlc and not case.limit and (other and other[0] != code or i < 2 * tlc or want != code): asked = case.ask_tlc(d)
        return i, want, code, text, jcode, real, other, asked
    kinds, spread, same = collections.Counter(), collections.Counter(), 0
    for i, want, code, text, jcode, real, other, asked in rep.all(one, range(cases)):
        spread["trees " * (i % 2) + "/".join(map(str, sorted(want))) if i % 2 else str(want)] += 1
        rep.check(f"random/{i:05}", code if right(want, code) else want, code, text)
        rep.check(f"random/{i:05} -json", code, jcode)
        if real: rep.wrong.append(f"random/{i:05}: the behaviour {real}")
        if asked is not None:
            rep.counts["random by TLC"] += 1
            if i % 2:
                if asked != "agrees": rep.wrong.append(f"random/{i:05}: {asked}")
            elif asked != code: rep.wrong.append(f"random/{i:05}: TLC says {asked}, we say {code}")
        if other:
            if other[0] == code: same += 1
            elif i % 2: kinds["trees: everystate gives another status"] += 1
            else:
                first = next((l for l in other[1].splitlines() if l.strip()), "")
                why = "everystate does not know the action" if "is not an action of" in first else f"everystate {other[0]}, we and TLC {code}" if asked == code else f"everystate {other[0]}, we {code}, TLC {asked}"
                kinds[why] += 1
                rep.notes.append(f"random/{i:05}: {why}: {first[:160]}")
    print("  statuses by the definition:", dict(sorted(spread.items())))
    if everystate: print(f"  the same status as everystate: {same}; others: {dict(kinds)}")
    rep.parity = {"same": same, "different": dict(kinds)}


def check_long(program, rep, everystate=None):
    rep.times = {}
    def one(run_):
        name, status, d, options = run_
        t = time.time()
        code, text = run([*program, "conform", *options, "-trace", "t.jsonl", "T.tla"], d, 120)
        return name, status, code, text, time.time() - t
    with ThreadPoolExecutor(1) as pool:      # one at a time, for the times
        for name, status, code, text, seconds in pool.map(one, long_runs(rep.out / "long")):
            rep.check("long/" + name, status, code, text)
            rep.times[name] = round(seconds, 2)
    print("  seconds:", rep.times)


def check_faults(program, rep, cases, seed):
    """Every mistake goes into one program, which makes the one that -fault names. A check has to notice each."""
    import compiled
    folder = rep.out / "faults"
    shutil.rmtree(folder, ignore_errors=True)
    for part in ("src", "tools", "modules"): shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    if (REPO / ".cache").exists(): (folder / ".cache").symlink_to(REPO / ".cache")
    if missing := compiled.faulty(folder, [(f"{m}: {old}", m, old, new) for m, old, new in FAULTS]):
        rep.wrong += ["faults: " + m for m in missing]
        return
    source, option = folder / "src/options.blood", '            else if same(a, "-stats")'
    text = source.read_text()
    assert text.count(option) == 1
    source.write_text(text.replace(option, """            else if same(a, "-fault") {
                let v: &str = next("a fault number is missing.");
                let p: i64 = keep(v);
                let mut j: i64 = 0;
                @unsafe { mem.FAULT = 0; while j < str_len(v) { mem.FAULT = mem.FAULT * 10 + ldb(p + j) - 48; j = j + 1; } }
            }
""" + option))
    # BLOOD_SLOT is a command that waits for its turn to build, where several builds share a computer.
    code, log = run([*os.environ.get("BLOOD_SLOT", "").split(), "bash", "build.sh", folder / "blood-tla"], folder, 1800)
    if code != 0:
        rep.wrong.append(f"faults: the program does not build: {log[-400:]}")
        return

    def one(i):
        # The first case by hand and the first random one that gives another status than the definition.
        import conform_forms
        faulty = [folder / "blood-tla", "conform", "-fault", str(i)]
        def by_hand():
            for name, status, options, _, _ in written():
                yield f"written/{name}", status, rep.out / "written" / name, [*options, "-trace", "t.jsonl", "-config", "T.cfg"]
            for name, status, options, _ in opened():
                yield f"opened/{name}", status, rep.out / "opened", [*options.split(), "-trace", f"{name}.jsonl"]
            for name, _, _, logs in conform_forms.specs():
                for log, status, options, _ in logs: yield f"forms/{name}/{log}", status, rep.out / "forms" / name, [*options.split(), "-trace", f"{log}.jsonl"]
        def by_chance():
            for k in range(cases):
                case = random_case(seed, k)
                yield f"random/{k:05}", case.status(), rep.out / "random" / f"{k:05}", [*case.options(), "-trace", "t.jsonl"]
        def first(some):
            for name, want, d, options in some:
                code, _ = run([*faulty, *options, "T.tla"], d, 10)
                if not right(want, code): return f"{name} ({code}, not {'/'.join(map(str, want)) if isinstance(want, set) else want})"
        return [x for x in (first(by_hand()), first(by_chance())) if x]
    for (module, old, new), found in zip(FAULTS, rep.all(one, range(len(FAULTS)))):
        rep.counts["faults"] += 1
        print(f"  {module}: {old[:60]!r} -> {new[:50]!r}: {', '.join(found) or 'NOT NOTICED'}")
        if not found: rep.wrong.append(f"faults: not noticed: {module}: {old} -> {new}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--only", default="written,damaged,random,long")
    p.add_argument("--cases", type=int, default=1500)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--everystate")
    p.add_argument("--tlc", type=int, default=0)
    p.add_argument("--out", type=Path, default=REPO / "test/out/conform")
    o = p.parse_args()
    parts = o.only.split(",")
    if o.out.exists():
        if not (o.out / MARK).exists(): sys.exit(f"{o.out} exists and was not made by these tests; choose another --out")
        shutil.rmtree(o.out)
    o.out.mkdir(parents=True)
    (o.out / MARK).touch()
    o.out = o.out.resolve()
    rep = Report(o.out, o.jobs)
    program = [Path(o.program).resolve()]
    if "faults" in parts:       # they use the cases of the first two
        parts = [x for x in ("written", "random") if x not in parts] + parts
    for part in dict.fromkeys(parts):
        print(part, flush=True)
        t = time.time()
        if part == "written": check_written(program, rep); check_opened(program, rep); check_forms(program, rep)
        elif part == "damaged": check_damaged(program, rep, 1000, o.seed)
        elif part == "random": check_random(program, rep, o.cases, o.seed, o.everystate, o.tlc)
        elif part == "long": check_long(program, rep)
        elif part == "faults": check_faults(program, rep, o.cases, o.seed)
        print(f"  {time.time() - t:.0f} s", flush=True)
    print("checks:", dict(rep.counts))
    for line in rep.wrong[:40]: print("WRONG", line)
    if len(rep.wrong) > 40: print(f"... and {len(rep.wrong) - 40} more")
    (o.out / "report.json").write_text(json.dumps({"checks": rep.counts, "wrong": rep.wrong, "notes": rep.notes, "seconds": getattr(rep, "times", {}), "everystate": getattr(rep, "parity", {})}, indent=1))
    print("no difference" if not rep.wrong else f"{len(rep.wrong)} differences", "-", o.out / "report.json")
    sys.exit(1 if rep.wrong else 0)


if __name__ == "__main__":
    main()
