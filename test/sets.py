#!/usr/bin/env python3
"""Compare compiled sets with the evaluator on random specs, as compiled.py does for everything else.

    python3 test/sets.py bin/blood-tla [--count 1000] [--seed 1] [--ways ic,ictp,c,rcp,icm] [--jobs 4] [--keep FOLDER]

The specs are those of compiled.py with more that src/sets.blood compiles: filters, maps with one and two names,
CHOOSE, UNION, SUBSET, Cardinality of what is built, quantifiers over all of these in conditions and in actions, sets of
sets, and sets of numbers that are too far apart for one bit each. Some of them fail in TLC for one member only, such
as a CHOOSE that finds nothing or a field that some records lack.
"""
import argparse, re, sys, tempfile
from pathlib import Path

import compiled, driver, sequences

MORE = {
    "G": ("groups", "SUBSET (SUBSET (0..2))"),      # few enough for a bit for each
    "Z": ("pieces", "SUBSET (SUBSET (0..8))"),      # too many: a list of the members that are there
    "W": ("wide", "SUBSET (0..400)"),
    "B": ("cells", "SUBSET ((0..5) \\X (0..5))"),   # a step for each of 36 stands in a loop when it is long
    "L": ("lines", "SUBSET Lists(0..40)"),
}
FIRST = {"groups": "{{}, {1}}", "pieces": "{{0, 1}, {2}, {3, 4, 5}}", "wide": "{7, 300}", "cells": "{<<0, 0>>, <<1, 4>>}", "lines": "{<<>>, <<7>>}"}

# Faults in sets.blood, and in the parts of code.blood that belong to sets: what, the module, the text that is changed, the
# text it becomes. engine.py --faults plants them.
FAULTS = [
    ("a filter that takes members that are not there", "sets", "let x: i64 = masked(w, ld(p + 24));", "let x: i64 = int(ld(p + 24));"),
    ("a filter that forgets which members always pass", "sets", "let mut o: i64 = masked(w, ld(always + j * 8));", "let mut o: i64 = int(0);"),
    ("a condition that is worked out for a member that is not there", "sets", "    unless_member(s, i, no);\n    let env: i64 = bind_bound(b, known(elem(choices_of(s), i)), e);\n", "    let env: i64 = bind_bound(b, known(elem(choices_of(s), i)), e);\n"),
    ("\\A taken for \\E", "sets", "boolean(o, if some { 1 } else { 0 }, 0)", "boolean(o, 1, 0)"),
    ("witnesses that count once", "sets", "tape.one(tape.COUNT, ld(w + j * 8))", "tape.test(tape.NE, ld(w + j * 8), int(0))"),
    ("a CHOOSE that finds nothing", "sets", "        ask_if(tape.EQ, any, int(0), code.Q_NONE);\n", ""),
    ("a CHOOSE that takes the second", "sets", "let x: i64 = plus(tape.one(tape.LOW, o), j * 64);", "let x: i64 = plus(tape.pick(tape.one(tape.REST, o), tape.one(tape.LOW, tape.one(tape.REST, o)), tape.one(tape.LOW, o)), j * 64);"),
    ("a CHOOSE of a worked out member that finds nothing", "sets", "        i = i + 1;\n    }\n    ask(code.Q_NONE);\n    put(end);\n    if !live() { return 0; }\n    settled_cells(", "        i = i + 1;\n    }\n    put(end);\n    if !live() { return 0; }\n    settled_cells("),
    ("a map of members that are not there", "sets", "tape.pick(ld(p + C_THERE), bit_at(at, j, k), int(0))", "bit_at(at, j, k)"),
    ("a map that moves bits the wrong way", "sets", "if by < 0 { two(tape.SHR, x, int(0 - by)) }", "if by < 0 { two(tape.SHL, x, int(0 - by)) }"),
    ("a map of worked out members that are not there", "sets", "    go_if(tape.EQ, is_there(d, i), int(0), no);\n    let y: i64", "    let y: i64"),
    ("a UNION that misses the first member of each set", "sets", "if index_in(elem(from, i), elem(list, t)) >= 0 { o = or(", "if index_in(elem(from, i), elem(list, t)) > 0 { o = or("),
    ("a UNION of worked out sets that takes all of them", "sets", "or(ld(r + j * 8), tape.pick(there, ld(w + j * 8), int(0)))", "or(ld(r + j * 8), ld(w + j * 8))"),
    ("a short test used where it does not hold", "sets", "tape.known(loosely_there(a, i)) && ld(e) == BOOL && b_of(e) == 0", "ld(e) == BOOL"),
    ("SUBSET with every subset", "sets", "(code.bits_of(elem(all, i), left, 0) & (x ^ -1)) == 0", "(code.bits_of(elem(all, i), left, 0) & (x ^ -1)) >= 0"),
    ("sets in the order of their size alone", "sets", "tape.test(tape.LT, p, two(tape.ADD, q, tape.test(tape.NE, two(tape.AND, u, first), int(0))))", "tape.test(tape.LT, p, q)"),
    ("equal members that both count in a row", "sets", "                    st(there + i * 8, two(tape.ANDN, ld(there + i * 8), two(tape.AND, is_there(d, j), e)));\n", ""),
    ("equal members that both count in Cardinality", "sets", "                o = two(tape.ANDN, o, two(tape.AND, is_there(d, j), strict(e)));\n", ""),
    ("a member that is put in twice", "sets", "            go_if(tape.EQ, ld(codes + i * 8), x, ld(copying + i * 8));\n", ""),
    ("more members than the row has room for", "sets", "    let count: i64 = two(tape.SHR, two(tape.SUB, to, int(b)), int(3));\n    if n > most { ask_if(tape.GT, count, int(most), code.Q_FIT); }\n", "    let count: i64 = two(tape.SHR, two(tape.SUB, to, int(b)), int(3));\n"),
    ("an unused element taken for a member", "sets", "if never_blank { e } else {", "if true { e } else {"),
    ("half of an equality", "sets", "if t == 0 { 0 } else { code.both(r, t, true) }", "if t == 0 { 0 } else { r }"),
    ("a difference that leaves everything", "sets", "else { two(tape.ANDN, is_there(a, i), o) }, m, run_of(a, i));", "else { is_there(a, i) }, m, run_of(a, i));"),
    ("a filter of worked out members that asks for one that is not there", "sets", "                go_if(tape.EQ, o, int(0), no);\n                let env2", "                let env2"),
    ("a filter of worked out members that keeps them all", "sets", "o = two(tape.AND, o, strict(c)); }", "o = or(o, int(0)); }"),
    ("a quantifier over worked out members that are not there", "sets", "code.both(boolean(is_there(d, i), if some { 1 } else { 0 }, 0), c, some)", "c"),
    ("an unused element that nobody looks for", "sets", "let useless: bool = blank != 0 && a_of(blank) == FALSE;", "let useless: bool = true;"),
    ("steps in another order than TLC's", "sets", "            unless_before_at(t, total, q, read(best), next);\n", ""),
    ("a member that does not fit the list", "sets", "            if @unsafe { code.MAY_MISS } { ask_if(tape.NE, two(tape.AND, is_there(d, i), tape.test(tape.GEU, at, int(size(list)))), int(0), code.Q_FIT); }\n", ""),
    ("kinds that TLC cannot compare in one set", "sets", "&& !agree(member_at(d, j), member_at(d, i)) { return ask(code.Q_KINDS); }", "&& false { return ask(code.Q_KINDS); }"),
    ("a range that is never empty", "code", "    if b_of(to) + 1 < b_of(from) { up = tape.pick(tape.test(tape.LE, past, int(0)), int(0), up); }\n", ""),
    ("a table that hides an error", "code", "        if bad > 0 { ask_if(tape.NE, by_table(o, fails, all), int(0), Q_CLOSED); }\n", ""),
    ("a member of \\A in an action that has to be there", "code", "        put(absent);\n        go_on(ld(p + 24));\n", "        put(absent);\n"),
    ("a step that is made once for all witnesses", "code", "            tape.emit(tape.SET, left, two(tape.SUB, left, int(1)), 0);\n            tape.branch(tape.NE, left, int(0), again);\n", ""),
    ("a subset that is not looked at", "code", "    if @unsafe { LIVE } { go_member(slot_member(a, i), to, false, no); }\n", ""),
    ('sequences of two shapes taken for comparable', 'sets', 'if ld(a) == RAW || ld(b) == RAW { return ld(a) == ld(b) && code.same_layout(b_of(a), b_of(b)) && shape.kind(b_of(a)) != shape.HELD; }', 'if ld(a) == RAW || ld(b) == RAW { return ld(a) == ld(b) && shape.kind(b_of(a)) != shape.HELD; }'),
    ('records that are compared up to the first field that differs in kind', 'sets', 'while i < c_of(a) { if !agree(part(a, i), part(b, i)) { return false; } i = i + 1; }', 'while i < c_of(a) { if !agree(part(a, i), part(b, i)) { return true; } i = i + 1; }'),
    ('records in the order of any field', 'sets', '            let l: i64 = before(part(a, i), part(b, i));\n            let e: i64 = if l == 0 { 0 } else { same(part(a, i), part(b, i)) };\n            if e == 0 { return 0; }\n            r = or(l, two(tape.AND, strict(e), r));', '            let l: i64 = before(part(a, i), part(b, i));\n            let e: i64 = if l == 0 { 0 } else { same(part(a, i), part(b, i)) };\n            if e == 0 { return 0; }\n            r = or(l, r);'),
    ('a row in order that has no room', 'sets', '    if n > most && (a_of(d) != 0 || n <= 1) { ask_if(tape.GT, count, int(most), code.Q_FIT); }', '    if false && n > most && (a_of(d) != 0 || n <= 1) { ask_if(tape.GT, count, int(most), code.Q_FIT); }'),
    ('a UNION of sets of sets that are not there', 'sets', 'set_slot(r, k, two(tape.AND, is_there(d, i), is_there(x, j)), member_at(x, j), from + run_of(x, j));', 'set_slot(r, k, is_there(x, j), member_at(x, j), from + run_of(x, j));'),
    ('a UNION of short lists that takes all sets', 'sets', 'while j < k { st(r + j * 8, or(ld(r + j * 8), tape.pick(bit_of(s, i), int(code.bits_of(elem(from, i), list, j)), int(0)))); j = j + 1; }', 'while j < k { st(r + j * 8, or(ld(r + j * 8), int(code.bits_of(elem(from, i), list, j)))); j = j + 1; }'),
    ('a range that starts more than 63 later', 'code', '    if c_of(from) - b_of(from) > 63 { down = tape.pick(tape.test(tape.GT, before, int(63)), int(-1), down); }', '    if false && c_of(from) - b_of(from) > 63 { down = tape.pick(tape.test(tape.GT, before, int(63)), int(-1), down); }'),
    ('a member outside that comes before an error', 'code', '        if QUESTIONS != asked && !in_order(a) { undo(m); ask(Q_ROW); }', '        if false && QUESTIONS != asked && !in_order(a) { undo(m); ask(Q_ROW); }'),
    ('a witness that comes before an error', 'code', '        if @unsafe { QUESTIONS } != asked && !in_order(s) { undo(m); ask(Q_ROW); }', '        if false && @unsafe { QUESTIONS } != asked && !in_order(s) { undo(m); ask(Q_ROW); }'),
    ('a condition that holds for an unused element', 'code', '        let useless: bool = blank != 0 && is_known(blank) && a_of(blank) == value.bool_of(!decides);', '        let useless: bool = blank != 0 && is_known(blank) && a_of(blank) == value.bool_of(decides);'),
    ('a loop over a set that runs once', 'code', '            tape.emit(tape.SET, left, tape.one(tape.REST, left), 0);\n            tape.branch(tape.NE, left, int(0), again);', '            tape.emit(tape.SET, left, tape.one(tape.REST, left), 0);'),
    ('a tuple whose elements are counted from 0', 'code', '    while i < n { set_part(f, i, field_of_one(d, value.int(i + 1))); i = i + 1; }', '    while i < n { set_part(f, i, field_of_one(d, value.int(i))); i = i + 1; }'),
    ('a set without members compared with anything', 'sets', '    if !is_few(b) && !is_listed_set(b) { return false; }\n    let mut i: i64 = 0;\n', '    if !is_few(b) && !is_listed_set(b) && c_of(a) > 0 { return false; }\n    let mut i: i64 = 0;\n'),
    ('an unused element taken for an empty set', 'sets', '&& !lazy(a_of(x)) && a_of(x) != shape.blank(shape.b(b_of(a_of(s))));', '&& kind_of(a_of(x)) == value.SET && size(a_of(x)) > 0;'),
    ('a constant set that prints taken for a type', 'code', ' && !prints(item(nb(n), 1), e) {', ' {'),
    ('a label left behind where two rows are compared', 'sets', '            if l == 0 { code.lost(); }\n            else {\n                go_if(tape.EQ, l, int(0), no);\n                go(yes);\n            }', '            if l == 0 { code.lost(); return; }\n            go_if(tape.EQ, l, int(0), no);\n            go(yes);'),
    ('a label left behind where a member is put in', 'sets', 'if l == 0 { code.lost(); } else { go_if(tape.EQ, l, int(0), later); }', 'if l == 0 { return 0; }\n            go_if(tape.EQ, l, int(0), later);'),
    ("\\subseteq that stops looking at a member that decides", "code", "if i < c_of(a) && QUESTIONS == asked && !in_order(a) {", "if false {"),
    ("a quantifier that stops looking at a member that decides", "code", "if j < c_of(s) && @unsafe { QUESTIONS } == asked && !in_order(s) {", "if false {"),
    ("a unique CHOOSE that accepts two witnesses", "sets", "    if first < 0 { return ask(code.Q_NONE); }\n    ask_if(tape.NE, count, int(1), code.Q_NONE);\n", "    if first < 0 { return ask(code.Q_NONE); }\n    ask_if(tape.EQ, count, int(0), code.Q_NONE);\n"),
    ("a unique CHOOSE that ignores whether both predicates agree", "sets", "if a == 0 || c == 0 || !unchanged_since(m) || @unsafe { code.QUESTIONS } != q || !code.is_boolean(a) || !code.is_boolean(c) || !same_bool(a, c) { undo(m); return 0; }\n            let pass: i64", "if a == 0 || c == 0 || !unchanged_since(m) || @unsafe { code.QUESTIONS } != q || !code.is_boolean(a) || !code.is_boolean(c) { undo(m); return 0; }\n            let pass: i64"),
    ("a member that a filter of a stored set leaves out", "code", "let rows: i64 = opened(d);", "let rows: i64 = if ld(d) == ROWS { a_of(d) } else { d };"),
]
# By spec: how many states the evaluator expands, and how many entries it checks, as in compiled.py. In sets_far_grows and
# sets_row_grows the set gets a stored value, for which there are no operations here.
RULES = {
    "sets_all_before_error": (1, 0),
    "sets_choose_lowest": (0, 1),
    "sets_choose_none": (1, 0),
    "sets_constant_filter_fails": (0, 0),
    "sets_constant_filter_prints": (0, 4),
    "sets_constant_filter_prints_in_constraint": (5, 0),
    "sets_constant_filter_prints_through": (0, 4),
    "sets_far_choose_empty": (1, 0),
    "sets_far_equal": (0, 0),
    "sets_far_exists": (0, 0),
    "sets_far_grows": (1, 0),
    "sets_far_kinds": (1, 0),
    "sets_far_repeats": (0, 0),
    "sets_far_sizes": (0, 0),
    "sets_far_subset": (0, 0),
    "sets_far_there_already": (0, 0),
    "sets_far_union": (0, 0),
    "sets_filter_absent": (0, 0),
    "sets_filter_decided_before": (0, 0),
    "sets_filter_present": (1, 0),
    "sets_in_filter_of_growing": (0, 0),
    "sets_in_filter_of_messages": (0, 0),
    "sets_in_filter_of_stored": (0, 0),
    "sets_long_step_in_loop": (0, 0),
    "sets_many_members": (0, 0),
    "sets_map_absent": (1, 0),
    "sets_map_worked_out": (0, 0),
    "sets_member_before_error": (1, 0),
    "sets_names_in_loop": (0, 0),
    "sets_of_sequences_chosen": (10, 0),
    "sets_of_sequences_in_order": (20, 0),
    "sets_of_sequences_one_more": (3, 0),
    "sets_of_sequences_steps": (0, 1),
    "sets_quantifiers": (0, 0),
    "sets_range_empty": (0, 0),
    "sets_range_far_start": (0, 0),
    "sets_records_in_order": (0, 0),
    "sets_records_second_field": (1, 0),
    "sets_row_choose_none": (1, 0),
    "sets_row_empty_member": (0, 0),
    "sets_row_equal": (0, 0),
    "sets_row_error_order": (1, 0),
    "sets_row_first_number": (1, 0),
    "sets_row_first_of_list": (0, 0),
    "sets_row_first_of_records": (0, 0),
    "sets_row_grows": (2, 0),
    "sets_row_into_smaller": (2, 0),
    "sets_row_long": (0, 0),
    "sets_row_next": (0, 0),
    "sets_row_none_and_number": (1, 0),
    "sets_row_none_equal": (4, 0),
    "sets_row_none_in_map": (4, 0),
    "sets_row_none_in_union": (4, 0),
    "sets_row_none_subset": (4, 0),
    "sets_row_order": (0, 1),
    "sets_row_repeats": (0, 1),
    "sets_row_union_of_some": (0, 0),
    "sets_row_unused_no_error": (1, 0),
    "sets_sequences_two_kinds": (1, 0),
    "sets_some_before_error": (1, 0),
    "sets_subsets_of_state": (0, 0),
    "sets_table_of_recursive": (0, 0),
    "sets_table_that_fails": (1, 0),
    "sets_union_first_members": (0, 0),
    "sets_union_kinds": (1, 0),
    "sets_union_of_some_rows": (0, 0),
    "sets_union_sizes": (0, 0),
    "sets_unique_choose": (1, 0),
    "sets_unique_choose_error": (1, 0),
    "sets_unique_choose_moves": (0, 1),
    "sets_unique_choose_shadow": (0, 0),
    "sets_unused_would_decide": (0, 0),
    "sets_witness_absent": (0, 0),
    "sets_witness_before_error": (1, 0),
    "sets_witness_twice": (0, 0),
}
# The same with sets as rows of their members, where that asks no more.
ROW_RULES = {"sets_filter_absent": (0, 0), "sets_choose_lowest": (0, 1)}


# The ways of driver.py that sets are tested in: with planted asks, without the shapes that are found, with shapes that are
# too small at first, and with every set as a row of its members
WAYS = ["ic", "ictp", "c", "rcp", "icm", "ictpm", "icu", "ictpu"]


class SetMaker(compiled.Maker):
    VARIABLES = compiled.VARIABLES | MORE

    def __init__(self, seed):
        super().__init__(seed)
        chosen = self.r.sample(list(MORE), self.r.choice([1, 1, 2]))
        self.variables = [v for v in self.variables if v not in MORE][:2] + chosen
        self.settle()
        self.scope = [(v, self.VARIABLES[v][0]) for v in self.variables]

    def over(self, t, member, d, body):
        """Something with a new name and a set for it, which does not see the name."""
        s = self.value(t, d - 1)
        return self.with_name(member, lambda n: body(n, s))

    # Sets whose members no variable holds: records, and sets of sets of sets.
    def records(self, d):
        if d < 0: return "{[n |-> 1, s |-> {1}]}"
        s = self.value(self.r.choice(["wide", "ints"]), d - 1)
        return self.pick(lambda: self.with_name("int", lambda n: f"{{[n |-> {n} + {self.value('int', d - 1)}, s |-> {self.value('ints', d - 1)}] : {n} \\in {s}}}"),
                         lambda: self.filtered("records", "entry", d), lambda: f"({self.value('records', d - 1)} \\cup {{{self.value('entry', d - 1)}}})")

    def entry(self, d):
        return f"[n |-> {self.value('int', d - 1)}, s |-> {self.value('ints', d - 1)}]"

    def heaps(self, d):
        if d < 0: return "{{{1}, {2, 3}}, {}}"
        z = self.value("pieces", d - 1)
        return self.pick(lambda: f"{{{z}, {self.value('pieces', d - 1)}}}", lambda: self.with_name("piece", lambda n: f"{{{z} \\ {{{n}}} : {n} \\in {z}}}"),
                         lambda: self.filtered("heaps", "pieces", d))

    def cell(self, d):
        return f"<<({self.value('int', d - 1)}) % 6, ({self.value('int', d - 1)}) % 6>>"

    def cells(self, d):
        if d < 0: return self.r.choice(["{}", "{<<5, 5>>}", "{<<0, 1>>, <<2, 3>>}"])
        v = lambda t: self.value(t, d - 1)
        return self.pick(lambda: f"({v('cells')} \\cup {{{v('cell')}}})", lambda: f"({v('cells')} \\ {{{v('cell')}}})", lambda: self.filtered("cells", "cell", d),
                         lambda: self.over("cells", "cell", d, lambda n, s: f"{{<<{n}[2], ({n}[1] + {self.value('int', d - 1)}) % 6>> : {n} \\in {s}}}"),
                         lambda: self.over("cells", "int", d, lambda n, s: self.with_name("int", lambda m: f"{{<<{m}, {n}>> : <<{n}, {m}>> \\in {s}}}")))

    def line(self, d):
        x = lambda: f"({self.value('int', d - 1)}) % 41"
        return self.pick(lambda: "<<>>", lambda: f"<<{x()}>>", lambda: f"<<{x()}, {x()}>>", lambda: self.chosen("lines", "line", d))

    def lines(self, d):
        if d < 0: return self.r.choice(["{}", "{<<3>>}", "{<<>>, <<1, 2>>}"])
        v = lambda t: self.value(t, d - 1)
        return self.pick(lambda: f"({v('lines')} \\cup {{{v('line')}}})", lambda: f"({v('lines')} \\ {{{v('line')}}})", lambda: self.filtered("lines", "line", d), lambda: f"{{{v('line')}, {v('line')}}}")

    def filtered(self, t, member, d):
        s = self.value(t, d - 1)
        return self.with_name(member, lambda n: f"{{{n} \\in {s} : {self.truth(d - 1)}}}")

    def mapped(self, to, d):
        """A set of values of one type from the members of one or two others."""
        t, member = self.r.choice([("ints", "int"), ("procs", "proc"), ("messages", None), ("groups", "ints")])
        s = self.value(t, d - 1)
        if member is None:      # only some messages have the field
            s = self.with_name("message_", lambda n: f'{{{n} \\in {s} : {n}.k = "vote"}}') if self.r.random() < 0.9 else s
            return self.with_name("message_", lambda n: f"{{{f'{n}.from' if to == 'proc' else self.value(to, d - 1)} : {n} \\in {s}}}")
        if self.r.random() < 0.25:
            s2 = self.value("procs", d - 1)
            return self.with_name(member, lambda n: self.with_name("proc", lambda m: f"{{{self.value(to, d - 1)} : {n} \\in {s}, {m} \\in {s2}}}"))
        return self.with_name(member, lambda n: f"{{{self.value(to, d - 1)} : {n} \\in {s}}}")

    def chosen(self, t, member, d):
        """CHOOSE that mostly finds something."""
        s = self.value(t, d - 1)
        least = self.value(member, 0)
        s = f"({s} \\cup {{{least}}})" if self.r.random() < 0.93 else s
        if self.r.random() < 0.25: return self.with_name(member, lambda n: self.unique(n, s, least, d))
        return self.with_name(member, lambda n: f"(CHOOSE {n} \\in {s} : {self.r.choice(['TRUE', self.truth(d - 1) + ' \\/ TRUE', f'\\A z \\in {s} : ' + (f'z <= {n}' if member == 'int' else f'z = z'), f'{self.truth(d - 1)} \\/ {n} = {least}'])})")

    def unique(self, n, s, least, d):
        """CHOOSE of the only member that passes. Without the guard there may be none or two, which is an error."""
        p = f"({self.r.choice([f'{n} = {least}', self.truth(d - 1), self.truth(d - 1), 'TRUE'])})"
        y = self.fresh()
        q = re.sub(rf"\\b{n}\\b", y, p)
        rest = f"(\\A {y} \\in {s} : {self.r.choice([f'{q} => {y} = {n}', f'{q} => {n} = {y}', f'{y} # {n} => ~{q}', f'~{q} \\/ {y} = {n}'])})"
        found = f"(CHOOSE {n} \\in {s} : {self.r.choice([f'{p} /\\ {rest}', f'{rest} /\\ {p}'])})"
        return found if self.r.random() < 2 * self.errors else f"(IF Cardinality({{{n} \\in {s} : {p}}}) = 1 THEN {found} ELSE {least})"

    def int(self, d):
        if d < 0 or self.r.random() < 0.7: return super().int(d)
        return self.pick(lambda: self.chosen("ints", "int", d), lambda: f"Cardinality({self.value(self.r.choice(['groups', 'pieces', 'wide', 'messages', 'records', 'cells', 'lines', 'heaps']), d)})",
                         lambda: f"{self.value('cell', d)}[{self.r.randint(1, 2)}]", lambda: f"({self.chosen('records', 'entry', d)}).n", lambda: f"Len({self.value('line', d)})",
                         lambda: f"Cardinality({self.filtered('ints', 'int', d)})", lambda: f"(({self.chosen('wide', 'int', d)}) % 5)")

    def proc(self, d):
        return super().proc(d) if d < 0 or self.r.random() < 0.7 else self.chosen("procs", "proc", d)

    def ints(self, d):
        if d < 0 or self.r.random() < 0.45: return super().ints(d)
        return self.pick(lambda: self.filtered("ints", "int", d), lambda: self.mapped("int", d), lambda: f"(UNION {self.value('groups', d)})",
                         lambda: self.chosen("groups", "ints", d), lambda: f"({self.value('int', d - 1)}..{self.value('int', d - 1)})",
                         lambda: f"((UNION {self.value('pieces', d)}) \\cap (0..3))",
                         # Sets of different sizes, a range that starts far away, and a field of records
                         lambda: self.with_name("ints", lambda n: f"(UNION {{{n} \\in {{{{0, 1, 2, 3, 4, 5}}, {{6, 7}}, {{2}}, {{}}}} : {self.truth(d - 1)}}})"),
                         lambda: f"(({self.value('int', d - 1)} * {self.r.randint(17, 40)})..({self.value('int', d - 1)} + {self.r.randint(0, 9)}))",
                         lambda: self.over("records", "entry", d, lambda n, s: f"{{{n}.n : {n} \\in {s}}}"))

    def procs(self, d):
        if d < 0 or self.r.random() < 0.55: return super().procs(d)
        return self.pick(lambda: self.filtered("procs", "proc", d), lambda: self.mapped("proc", d))

    def messages(self, d):
        if d < 0 or self.r.random() < 0.6: return super().messages(d)
        s = self.value("messages", d - 1)
        return self.r.choice([lambda n: f'{{{n} \\in {s} : {n}.k = "vote" /\\ {n}.from \\in {self.value("procs", d - 1)}}}', lambda n: f'{{{n} \\in {s} : {n}.k # "go"}}',
                              lambda n: f'{{[k |-> "vote", from |-> {n}] : {n} \\in {self.value("procs", d - 1)}}}'])(self.fresh())

    def groups(self, d):
        if d < 0: return self.r.choice(["{}", "{{1}}", "{{}, {0, 2}}"])
        return self.pick(lambda: f"{{{self.value('ints', d - 1)}, {self.value('ints', d - 1)}}}", lambda: f"SUBSET ({self.value('ints', d - 1)} \\cap (0..2))",
                         lambda: f"({self.value('groups', d - 1)} \\cup {{{self.value('ints', d - 1)}}})", lambda: f"({self.value('groups', d - 1)} \\ {self.value('groups', d - 1)})",
                         lambda: self.filtered("groups", "ints", d), lambda: self.mapped("ints", d))

    def piece(self, d):
        if d < 0: return self.r.choice(["{3}", "{0, 8}", "{5, 6, 7}", "{}"])
        return self.pick(lambda: f"({self.value('ints', d - 1)} \\cap (0..8))", lambda: self.with_name("int", lambda n: f"{{{n} \\in 0..8 : {self.truth(d - 1)}}}"),
                         lambda: f"{{{self.value('int', d - 1)} % 9, 4}}", lambda: self.with_name("int", lambda n: f"{{({n} + 1) % 9 : {n} \\in {self.value('piece', d - 1)}}}"),
                         lambda: self.chosen("pieces", "piece", d))

    def pieces(self, d):
        if d < 0: return self.r.choice(["{}", "{{8}}", "{{0, 1}, {2}}"])
        v = lambda t: self.value(t, d - 1)
        return self.pick(lambda: f"({v('pieces')} \\cup {{{v('piece')}}})", lambda: f"({v('pieces')} \\ {{{v('piece')}}})", lambda: f"({v('pieces')} \\cap {v('pieces')})",
                         lambda: self.filtered("pieces", "piece", d), lambda: f"{{{v('piece')}, {v('piece')}}}", lambda: f"(UNION {v('heaps')})", lambda: self.with_name("piece", lambda n: f"{{{v('piece')} : {n} \\in {v('pieces')}}}"))

    def wide(self, d):
        if d < 0: return self.r.choice(["{}", "{400}", "{7, 300}"])
        v = lambda t: self.value(t, d - 1)
        return self.pick(lambda: f"({v('wide')} \\cup {{{v('int')} + 200}})", lambda: f"({v('wide')} \\ {{{v('int')} + 200}})", lambda: self.filtered("wide", "int", d),
                         lambda: self.with_name("int", lambda n: f"{{({n} * 3) % 401 : {n} \\in {v('wide')}}}"), lambda: f"({v('wide')} \\cap {v('wide')})")

    def truth(self, d):
        if d <= 0 or self.r.random() < 0.65: return super().truth(d)
        v = lambda t: self.value(t, d - 1)
        t = self.r.choice(["groups", "pieces", "wide", "messages", "records", "cells", "lines", "heaps"])
        if self.r.random() < 0.03 + 5 * self.errors: return self.late_error(d)
        return self.pick(lambda: f"{v('entry')} {self.r.choice(['\\in', '\\notin'])} {v('records')}", lambda: f"{v('line')} {self.r.choice(['\\in', '\\notin'])} {v('lines')}",
                         lambda: f"{v('cell')} {self.r.choice(['\\in', '\\notin'])} {v('cells')}", lambda: f"{v('pieces')} \\in {v('heaps')}", lambda: f"{v(t)} {self.r.choice(['=', '#', '\\subseteq'])} {v(t)}", lambda: f"{v('piece')} {self.r.choice(['\\in', '\\notin'])} {v('pieces')}",
                         lambda: f"{v('ints')} \\in {v('groups')}", lambda: f"{v('int')} \\in {v('wide')}", lambda: f"{v('ints')} \\in SUBSET {v('ints')}",
                         lambda: f"{v(t)} = {{}}", lambda: self.quantified(d, self.r.choice(["\\A", "\\E"]), lambda: self.truth(d - 1)))

    def late_error(self, d):
        """A condition that TLC cannot work out for some members. It is an error only when no member before them decides."""
        q, k = self.r.choice(["\\A", "\\E"]), self.r.randint(0, 6)
        s = self.value("pieces", d - 1)
        if self.r.random() < 0.5: s = f"({s} \\cup {{{self.value('piece', d - 1)}}})"
        compare = self.r.choice(["<", ">", "="])
        if self.r.random() < 0.3:
            # The constant set decides for certain. TLC looks at the smaller one before it, which is empty in some states.
            test, many = self.r.choice([("= 3", "{77, 300}"), ("= 1", "{1, 2, 77, 300}"), ("< 3", "{1, 2, 77, 300}")]) if q == "\\E" else (f"> {self.r.randint(3, 5)}", self.r.choice(["{77, 300}", "{1, 2, 77, 300}"]))
            wide = self.r.choice(self.names_of("wide") or [self.value("wide", d - 1)])
            few = self.with_name("int", lambda m: f"{{{m} \\in {wide} : {m} {self.r.choice(['>', '<', '#'])} {self.r.choice([0, 7, 77, 300])}}}")
            two = f"{{{many}, {few}}}"
            return self.with_name("piece", lambda n: f"({q} {n} \\in {two} : 6 \\div Cardinality({n}) {test})" if q == "\\E" or self.r.random() < 0.5 else f"{two} \\subseteq {{{n} \\in SUBSET (0..400) : 6 \\div Cardinality({n}) {test}}}")
        return self.pick(lambda: self.with_name("piece", lambda n: self.with_name("int", lambda m: f"({q} {n} \\in {s} : (CHOOSE {m} \\in {n} : {m} >= {k}) {compare} {self.r.randint(0, 8)})")),
                         lambda: self.over("wide", "int", d, lambda n, w: f"({q} {n} \\in {w} : 100 \\div ({n} - {self.r.choice([7, 300, 201])}) {compare} {k})"),
                         lambda: f"{s} \\subseteq {{{{{k}}}, {self.value('piece', d - 1)}, {{}}}}", lambda: self.over("lines", "line", d, lambda n, w: f"({q} {n} \\in {w} : {n}[1] {compare} {k})"))

    def quantified(self, d, q, body):
        if self.r.random() < 0.35: return super().quantified(d, q, body)
        t, member = self.r.choice([("pieces", "piece"), ("wide", "int"), ("groups", "ints"), ("ints", "int"), ("procs", "proc"), ("cells", "cell"), ("cells", "cell"), ("lines", "line"), ("records", "entry")])
        if t == "cells" and self.r.random() < 0.4:
            return self.over(t, "int", d, lambda n, s: self.with_name("int", lambda m: f"({q} <<{n}, {m}>> \\in {s} : {body()})"))
        s = f"SUBSET ({self.value('ints', d - 1)} \\cap (0..2))" if t == "groups" and self.r.random() < 0.4 else self.value(t, d - 1)
        return self.with_name(member, lambda n: f"({q} {n} \\in {s} : {body()})")

    def new_value(self, v):
        """The larger sets change by one member, so that they stay small and there are few states."""
        if v not in MORE: return super().new_value(v)
        if self.r.random() < 0.25: return self.value(MORE[v][0], 2)
        if v == "B": return self.r.choice([f"B \\cup {{{self.value('cell', 1)}}}", f"B \\ {{{self.value('cell', 1)}}}", self.value("cells", 1), self.filtered("cells", "cell", 1)])
        if v == "L": return self.r.choice([f"L \\cup {{{self.value('line', 1)}}}", f"L \\ {{{self.value('line', 1)}}}", self.filtered("lines", "line", 1)])
        if v == "G": return self.r.choice([f"{v} \\cup {{{self.value('ints', 1)} \\cap (0..2)}}", self.filtered("groups", "ints", 2)])
        if v == "Z":
            old, new, q = self.fresh(), self.fresh(), self.fresh()
            return self.r.choice([f"(LET {old} == CHOOSE {new} \\in Z \\cup {{{{}}}} : \\A z \\in Z : z = z IN (Z \\ {{{old}}}) \\cup {{{{({q} + 1) % 9 : {q} \\in {old}}}}})",
                                  f"{{{new} \\in Z : Cardinality({new}) < 3}} \\cup {{{self.value('piece', 1)}}}", self.filtered("pieces", "piece", 2)])
        x = self.fresh()
        return self.r.choice([f"{{{x} \\in W : {x} % 3 # {self.value('int', 1)}}} \\cup {{(({self.value('int', 1)} + 1) * 37) % 401}}", f"{{({x} + 100) % 401 : {x} \\in W}}"])

    def first(self):
        return super().first() | FIRST

    def definitions(self):
        return ["Lists(Elements) == UNION {[1..n -> Elements] : n \\in 0..3}"]

    def spec(self):
        """Sets of more than three members are where a search stops, so that there are few states."""
        text, config = super().spec()
        config = self.keep_going(config)
        # A constant set with a rule, which TLC goes by in each test. Some of them write then.
        if self.r.random() < 0.3:
            whole = [v for v in self.variables if self.VARIABLES[v][0] == "int"]
            v = self.r.choice(whole) if whole else f"Cardinality({self.r.choice([v for v in self.variables if v in MORE])})"
            rule = self.r.choice(["n > -40", "(n > -40 \\/ PrintT(n))", "(n < 3 \\/ PrintT(n))", "PrintT(<<n, top>>)", "12 \\div (n - 40) < 9"])
            text = text.replace("FiniteSets", "FiniteSets, TLC", 1).replace("\n====\n", f"\nRule(top) == {{n \\in {self.r.choice(['Int', 'Nat', '-60..60'])} : {rule} /\\ n < top}}\nFixed == Rule(50)\nRuled == {v} \\in {self.r.choice(['Fixed', 'Rule(40)'])}\n====\n")
            config += self.r.choice(["INVARIANT", "INVARIANT", "CONSTRAINT"]) + " Ruled\n"
        large = "".join(f" /\\ Cardinality({v}) <= 3" for v in self.variables if v in ("Z", "W", "B", "L"))
        return re.sub(r"^(Small == .*)$", lambda m: m[1] + large, text, flags=re.M), config


def write(folder, seed, count, program=None):
    compiled.write_all(lambda i: SetMaker(i).spec(), folder, "z", range(seed, seed + count), program)


# Specs whose code has to stay short, with the most operations it may have. A CHOOSE with one witness takes one pass over the
# set. Without that, or with a copy for each member in the place of a loop, the answers are the same and the code is much longer.
MOST_OPERATIONS = {"sets_unique_choose": 450, "sets_unique_choose_moves": 4000}
OPERATIONS = re.compile(rb"^Engine: shapes .* us; (\d+) operations", re.M)


def too_long(program, way):
    wrong = []
    for name, most in MOST_OPERATIONS.items():
        _, text = driver.run(Path(program).resolve(), driver.REPO / "test/semantics" / name, [f"-engine={way}", "-stats"], 10)
        m = OPERATIONS.search(text)
        if not m or int(m[1]) > most:
            wrong.append(f"{name}: the code has {m and int(m[1])} operations, and {most} are enough")
    return wrong


def rules(program, more=""):
    return compiled.rules(program, RULES, "ic" + more) + compiled.rules(program, ROW_RULES, "icm" + more) + too_long(program, "ic" + more)


def faulty(folder):
    return sequences.faulty(folder, FAULTS)


def noticed(program, old, number, folder):
    """What finds the fault with this number, or None. old is the program without it, and folder holds random specs."""
    more = f"z{number}"
    if wrong := rules(program, more):
        return f"{len(wrong)} rules, the first {wrong[0]}"
    # With sets as they are, as rows, and with shapes that are too small at first
    for spec in [driver.REPO / "test/semantics" / name for name in RULES] + driver.folders(folder):
        for way in ("ic", "icm", "rc"):
            found = driver.compare(program, [spec], [way + more], 1, 10, old)[0]
            # A run that takes too long says nothing about the fault.
            if found := [f for f in found if "exit None" not in f[2]]:
                return f"differs on {' '.join(found[0])}"
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=1000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--ways", default=",".join(WAYS))
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--keep", help="write the specs here instead of to a folder that is removed")
    p.add_argument("--only-write", action="store_true")
    p.add_argument("--rules", action="store_true", help="only compare how many states ask with the numbers written here")
    args = p.parse_args()
    if args.rules:
        wrong = rules(args.program)
        print("\n".join(wrong) or f"the rules hold in {len(RULES)} specs, with as many asks as they need")
        return 1 if wrong else 0
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(args.keep or temporary)
        write(folder, args.seed, args.count, args.program)
        if args.only_write:
            return 0
        found, sums = driver.compare(args.program, driver.folders(folder), args.ways.split(","), args.jobs, 3)
    for name, way, text in found[:40]:
        print(f"{name:10} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    print(f"{len(found)} differences")
    return 1 if found or not sums["compared successors"] else 0


if __name__ == "__main__":
    sys.exit(main())
