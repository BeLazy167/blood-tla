#!/usr/bin/env python3
"""Compare compiled operations on sequences and held values with the evaluator, on random specs that take many steps.

    python3 test/sequences.py bin/blood-tla [--count 1000] [--seed 1] [--ways ic,iqc] [--jobs 5] [--part 0/1]
    python3 test/sequences.py bin/blood-tla --rules

These are the specs of compiled.py with variables that hold sequences: of numbers, names, model values, records and
sequences, in functions and in records. They use Len, Head, Tail, Append, \\o, SubSeq, an index, EXCEPT, =, DOMAIN,
quantifiers over a sequence and membership. In the way q every sequence is a held value. A few operations in each
hundred are ones on which TLC fails, such as Head(<<>>).

--rules runs the specs of test/semantics that hold the rules for sequences, and compares how many states asked with the
number written here. The specs of one part can run beside those of another.
"""
import argparse, re, shutil, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import compiled, driver

WAYS = ["ic", "iqc", "ictp", "iqctp", "c", "rcp"]

# By spec: how many states the evaluator expands and how many entries it checks, with the shapes that are found and
# with every sequence held. Each is a state where TLC reports an error or finds a violation, where a value has no room in
# its shape, where a string is made that may be new, where an empty function is made or was made before, or where CHOOSE, @@, :> or
# \cup of a held set has no operations yet.
RULES = {
    "except_held_deep_model": ((1, 0), (1, 0)),
    "except_held_either_model": ((1, 0), (1, 0)),
    "except_held_in_invariant_model": ((0, 1), (0, 1)),
    "except_held_other_model": ((1, 0), (1, 0)),
    "except_held_rec_model": ((1, 0), (1, 0)),
    "except_held_tuple_model": ((1, 0), (1, 0)),
    "held_domain_changes": ((1, 0), (1, 0)),
    "held_size_of_sequence": ((1, 0), (1, 0)),
    "held_empty_against_number": ((1, 0), (1, 0)),
    "held_kinds": ((1, 0), (1, 0)),
    "held_large_numbers": ((0, 1), (1, 1)),
    "held_length_of_number": ((1, 0), (1, 0)),
    "held_part_fails": ((1, 0), (1, 0)),
    "held_record_of_other_fields": ((0, 0), (0, 0)),
    "held_store_grows": ((0, 0), (0, 0)),
    "seqs_behind_guards": ((0, 0), (0, 0)),
    "seqs_drop_last": ((0, 0), (0, 0)),
    "seqs_empty_function_in_one": ((4, 0), (5, 0)),
    "seqs_empty_function_or_not": ((3, 0), (4, 0)),
    "seqs_empty_sequence_in_one": ((0, 0), (0, 0)),
    "seqs_except_name": ((1, 0), (1, 0)),
    "seqs_except_outside": ((0, 0), (0, 0)),
    "seqs_field_missing": ((1, 0), (1, 0)),
    "seqs_grows": ((1, 0), (0, 0)),
    "seqs_guard_of_other_choice": ((1, 0), (1, 0)),
    "seqs_head_alone": ((1, 0), (1, 0)),
    "seqs_head_of_empty": ((1, 0), (1, 0)),
    "seqs_in_a_list": ((0, 0), (0, 0)),
    "seqs_index_outside": ((1, 0), (1, 0)),
    "seqs_index_zero": ((1, 0), (1, 0)),
    "seqs_invariant_reads_rest": ((0, 1), (0, 1)),
    "seqs_joined": ((0, 0), (0, 0)),
    "seqs_joined_wide": ((1, 0), (0, 0)),
    "seqs_known_index_outside": ((1, 0), (1, 0)),
    "seqs_lengths_differ": ((0, 0), (0, 0)),
    "seqs_lengths_equal": ((1, 0), (1, 0)),
    "seqs_member": ((0, 0), (0, 0)),
    "seqs_new_string_order": ((1, 1), (2, 1)),
    "seqs_no_room_not_taken": ((0, 0), (0, 0)),
    "seqs_of_records": ((0, 0), (0, 0)),
    "seqs_of_rows": ((1, 0), (0, 0)),
    "seqs_of_rows_tuple": ((1, 0), (1, 0)),
    "seqs_of_sequences": ((0, 0), (0, 0)),
    "seqs_of_sets": ((0, 0), (0, 0)),
    "seqs_of_two_lists": ((0, 0), (0, 0)),
    "seqs_other_domain": ((80, 0), (0, 0)),
    "seqs_outside_type": ((1, 1), (0, 1)),
    "seqs_part_empty": ((0, 0), (0, 0)),
    "seqs_part_outside": ((1, 0), (1, 0)),
    "seqs_table_hides_error": ((1, 0), (1, 0)),
    "seqs_tail_of_empty": ((1, 0), (1, 0)),
    "seqs_violation": ((1, 1), (0, 1)),
    "seqs_wide_equal": ((1, 0), (0, 0)),
    "seqs_wide_except_outside": ((0, 0), (0, 0)),
    "seqs_wide_part": ((0, 0), (0, 0)),
}

# Faults in seqs.blood, at least one for each operation: what, the text that is changed, the text it becomes.
FAULTS = [
    ("Len one too many", "        return new_row(number(bits_at(part(d, 0), 0, lb), 0, most), most,", "        return new_row(number(code.plus(bits_at(part(d, 0), 0, lb), 1), 0, most + 1), most,"),
    ("Head of <<>>", "    not_empty(r);\n    if live() { coded(element(r), bits_of(r, 0)) } else { 0 }", "    if live() { coded(element(r), bits_of(r, 0)) } else { 0 }"),
    ("Tail of <<>>", "    not_empty(r);\n    if !live() { return 0; }\n    let n: i64 = most_of(r) - 1;", "    let n: i64 = most_of(r) - 1;"),
    ("Tail that keeps the first element", "bits_at(word_of(r), w, n * w) } else { 0 });", "bits_at(word_of(r), 0, n * w) } else { 0 });"),
    ("Append at the wrong place", "two(tape.SHL, c, times(len, shape.bits(s))))));", "two(tape.SHL, c, times(int(0), shape.bits(s))))));"),
    ("Append of a value without a test whether it fits", "    ask_if(tape.NE, @unsafe { UNFIT }, int(0), Q_FIT);\n    if live() { c } else { 0 }", "    c"),
    ("a sequence that has no room in a state", "    if most_of(r) > shape.a(t) { ask_if(tape.GT, op_of(length(r)), int(shape.a(t)), Q_FIT); }\n", ""),
    ("\\o in the wrong order", "return finish_row(new_row(len, all, s, two(tape.OR, row_word(r), two(tape.SHL, row_word(q), times(from, shape.bits(s))))));", "return finish_row(new_row(len, all, s, two(tape.OR, row_word(q), two(tape.SHL, row_word(r), times(op_of(length(q)), shape.bits(s))))));"),
    ("\\o of sequences in several words", "tape.pick(tape.test(tape.EQ, from, int(i - j)), bits_of(q, j), int(0))", "tape.pick(tape.test(tape.LE, from, int(i - j)), bits_of(q, j), int(0))"),
    ("SubSeq outside the sequence", "    ask_if(tape.NE, two(tape.AND, two(tape.OR, before, behind), some), int(0), Q_DOMAIN);\n", ""),
    ("SubSeq that takes too much", "two(tape.AND, moved, code.plus(two(tape.SHL, int(1), times(op_of(count), w)), -1)) };", "moved };"),
    ("SubSeq from the wrong place", "    let at: i64 = code.plus(a_of(a), -1);\n    if word_of(r) != 0 {\n        let moved", "    let at: i64 = a_of(a);\n    if word_of(r) != 0 {\n        let moved"),
    ("an index that is worked out and outside", "    if b_of(i) < 1 || c_of(i) > low_of(length(r)) { ask_if(tape.GEU, at, len, Q_DOMAIN); }\n", ""),
    ("an index that is known and outside", "else if b_of(i) > low_of(length(r)) { need(tape.GE, len, b_of(i), Q_DOMAIN); }", ""),
    ("EXCEPT outside the sequence", "    let inside: i64 = tape.test(tape.LTU, at, op_of(length(r)));", "    let inside: i64 = int(1);"),
    ("EXCEPT that keeps the old bits", "let without: i64 = two(tape.ANDN, word_of(r), two(tape.SHL, int(tape.ones(w)), by));", "let without: i64 = word_of(r);"),
    ("= that only looks at the lengths", "return boolean(two(tape.OR, o, two(tape.XOR, word_of(a), word_of(b))), 0, 0); }", "return boolean(o, 0, 0); }"),
    ("= of elements that TLC cannot compare", "            ask_if(tape.EQ, op_of(len), int(c_of(f)), Q_KINDS);\n", ""),
    ("DOMAIN that ends too early", "        return new(RANGE, one, new(NUM, op_of(n), low_of(n), high_of(n), 0), 0, 0);", "        return new(RANGE, one, new(NUM, code.plus(op_of(n), -1), low_of(n) - 1, high_of(n) - 1, 0), 0, 0);"),
    ("membership that skips the last element", "    while i < n && live() {\n        if i >= low_of(length(r))", "    while i < n - 1 && live() {\n        if i >= low_of(length(r))"),
    ("elements that change their numbers unseen", "        ask_if(tape.NE, tape.pick(there, unfit, int(0)), int(0), Q_FIT);\n", ""),
    ("bits behind the end of a sequence", "if stays && tape.known(unfit) { c } else { tape.pick(there, c, int(0)) });", "c);"),
    ("the length of a sequence from a list", "st(t + i * 8, size(elem(list, i))); i = i + 1; }", "st(t + i * 8, shape.a(s)); i = i + 1; }"),
    ("held: a kind that is not tested", "    ask_if(tape.NE, o, int(k), Q_KINDS);\n    code.note(tape.EQ, o, int(k));", "    code.note(tape.EQ, o, int(k));"),
    ("held: Tail of <<>>", "        if size(v) == 0 { leave(); }\n", "        if size(v) == 0 { return a; }\n"),
    ("held: Append that forgets an element", "        push_row(v, 0, size(v));\n        push_word(shape.from_handle(b));", "        push_row(v, 1, size(v));\n        push_word(shape.from_handle(b));"),
    ("held: \\o in the wrong order", "        push_row(v, 0, size(v));\n        push_row(w, 0, size(w));", "        push_row(w, 0, size(w));\n        push_row(v, 0, size(v));"),
    ("held: SubSeq outside the sequence", "        if from < 1 || c > size(v) { leave(); }\n", "        if from < 1 || c > size(v) { return a; }\n"),
    ("held: an index outside", "    ask_if(tape.GEU, at, fixed_word(p, 0), Q_DOMAIN);\n", ""),
    ("held: a field at the wrong place", "        code.go_if(tape.NE, fixed_word(p, 2 + i), int(name), next);\n", ""),
    ("held: EXCEPT outside the domain", "kind_of(x) == value.MODEL { leave(); } return i + 1; }", "kind_of(x) == value.MODEL { leave(); } return if i < 0 { 1 } else { i + 1 }; }"),
    ("held: a model value that a record refuses", "if i < 0 && kind_of(x) == value.MODEL { leave(); } ", ""),
    ("held: EXCEPT at the wrong place", "{ size(f) / 2 + b - 1 } else { b - 1 };", "{ size(f) / 2 } else { 0 };"),
    ("held: = of what differs", "    if what == H_EQUAL { return if value.same(shape.from_handle(a), shape.from_handle(b)) { 1 } else { 0 }; }", "    if what == H_EQUAL { return 1; }"),
    ("held: a member of any set", "{ return if value.member(shape.from_handle(a), mem.at(@unsafe { SETS }, b)) { 1 } else { 0 }; }", "{ return 1; }"),
    ("held: a number that has no room", "        if b_of(d) < -268435456 || c_of(d) > 268435455 { ask_if(tape.GEU, code.plus(a_of(d), 268435456), int(536870912), Q_FIT); }\n", ""),
    ("held: a number below 0", "code.plus(two(tape.SHR, code.plus(o, 137438953472), int(6)), code.LOWEST)", "two(tape.SHR, o, int(6))"),
    ("held: rows that have moved", "fn rows() -> i64 { flush(); tape.fixed(tape.load(tape.B_CTX, ctx.ROWS), 0) }", "fn rows() -> i64 { flush(); int(ld(value.ROWS)) }"),
    ('SubSeq of several words that keeps what is behind', '        set_bits(q, i, tape.pick(tape.test(tape.GT, op_of(count), int(i)), o, int(0)));', '        set_bits(q, i, o);'),
    ('EXCEPT of several words outside the sequence', '        set_bits(q, k, tape.pick(two(tape.AND, inside, tape.test(tape.EQ, at, int(k))), c, bits_of(r, k)));', '        set_bits(q, k, tape.pick(tape.test(tape.EQ, at, int(k)), c, bits_of(r, k)));'),
    ('= of several words that skips the first element', '    let mut i: i64 = 0;\n    while i < code.most(most_of(a), most_of(b)) { o = two(tape.OR, o, two(tape.XOR, bits_of(a, i), bits_of(b, i))); i = i + 1; }', '    let mut i: i64 = 1;\n    while i < code.most(most_of(a), most_of(b)) { o = two(tape.OR, o, two(tape.XOR, bits_of(a, i), bits_of(b, i))); i = i + 1; }'),
    ('a sequence among functions with another domain', '        if n > 0 && a_of(d) != code.numbers(n) { ask_if(tape.EQ, op_of(len), int(n), Q_KINDS); return if live() { truth(false) } else { 0 }; }', '        if false && n > 0 && a_of(d) != code.numbers(n) { ask_if(tape.EQ, op_of(len), int(n), Q_KINDS); return if live() { truth(false) } else { 0 }; }'),
    ('held: a record with other fields', '        while i < n && !tuple { ask_if(tape.NE, fixed_word(p, 2 + i), int(elem(dom, i)), Q_FIT); flush(); i = i + 1; }', '        while false && i < n && !tuple { ask_if(tape.NE, fixed_word(p, 2 + i), int(elem(dom, i)), Q_FIT); flush(); i = i + 1; }'),
    ('a table of results that hides an error', '    if bad > 0 { ask_if(tape.NE, code.by_table(at, fails, n * m), int(0), Q_KINDS); }', '    if false && bad > 0 { ask_if(tape.NE, code.by_table(at, fails, n * m), int(0), Q_KINDS); }'),
    ('held: <<>> against another kind', '        if v == EMPTY_TUP { ask_if(tape.GTU, code.plus(kind_in(x), 0 - value.FCN), int(1), Q_KINDS); }', '        if v == EMPTY_TUP { }'),
    ('a tuple taken for a set among the elements', '    if k == shape.SMALL { return ld(d) == code.FEW || ld(d) == BITS || is_known(d) && kind_of(a_of(d)) == value.SET && !lazy(a_of(d)); }\n    if k != shape.ONE { return false; }\n', ''),
]

SEQUENCES = {
    "sn": ("seqint", "Lists(0..2)"), "sm": ("seqname", "Lists(Names)"), "sp": ("seqproc", "Lists(Procs)"), "sr": ("seqmessage", "Lists(Messages)"),
    "ss": ("seqseq", "Lists(Lists(0..1))"), "sf": ("procseq", "[Procs -> Lists(0..2)]"), "sb": ("box", "[n : 0..3, w : Lists(Names)]"), "sg": ("boxes", "[Procs -> Lists(Messages)]"),
    # Elements of nine bits, so that a sequence takes several words, elements that are sets, and records that only a stored value holds
    "sl": ("seqfar", "Long(0..400)"), "sz": ("seqset", None), "sx": ("seqbox", "Lists([n : 0..3, w : Lists(Names)])"),
}
ELEMENT = {"seqint": "int", "seqname": "name", "seqproc": "proc", "seqmessage": "message", "seqseq": "seqint", "seqfar": "far", "seqset": "farset", "seqbox": "box"}
FIRST = {"seqint": "<<>>", "seqname": '<<"a">>', "seqproc": "<<>>", "seqmessage": "<<>>", "seqseq": "<<>>", "seqfar": "<<5, 300, 17, 400, 8, 12, 0, 9>>", "seqset": "<<{0}, {7, 300}>>", "seqbox": "<<>>", "procseq": "[i \\in Procs |-> <<>>]",
         "box": "[n |-> 0, w |-> <<>>]", "boxes": "[i \\in Procs |-> <<>>]"}
LONGEST = 3


class Maker(compiled.Maker):
    VARIABLES = {**compiled.VARIABLES, **SEQUENCES}

    def __init__(self, seed):
        super().__init__(seed)
        others = self.r.sample(list(compiled.VARIABLES), self.r.choice([1, 1, 2]))
        self.variables = self.r.sample(list(SEQUENCES), self.r.choice([1, 2, 2])) + others
        self.settle()
        self.scope = [(v, self.type_of(v)) for v in self.variables]

    @staticmethod
    def type_of(v):
        return (SEQUENCES.get(v) or compiled.VARIABLES[v])[0]

    # ---- values ----

    def sequence(self, t, d):
        e = ELEMENT[t]
        if d < 0:
            # An empty function equals <<>>, and EXCEPT tells the two apart.
            return "[none \\in {} |-> 0]" if self.r.random() < 0.04 else self.r.choice(["<<>>", f"<<{self.value(e, 0)}>>"])
        q = lambda: self.value(t, d - 1)
        x = lambda: self.value(e, d - 1)
        return self.pick(lambda: "<<>>", lambda: f"<<{x()}>>", lambda: f"<<{x()}, {x()}>>", lambda: f"Append({q()}, {x()})", lambda: f"Append({q()}, {x()})",
                         lambda: self.guarded(t, lambda n: f"Tail({n})", "<<>>", d), lambda: f"({q()} \\o {q()})", lambda: self.part(t, d),
                         lambda: self.changed(t, d), lambda: f"(IF {self.truth(d - 1)} THEN {q()} ELSE {q()})",
                         lambda: self.with_name("int", lambda n: f"[{n} \\in 1..{self.r.randint(1, 3)} |-> {self.value(e, d - 1)}]"))

    seqint = lambda self, d: self.sequence("seqint", d)
    seqname = lambda self, d: self.sequence("seqname", d)
    seqproc = lambda self, d: self.sequence("seqproc", d)
    seqmessage = lambda self, d: self.sequence("seqmessage", d)
    seqseq = lambda self, d: self.sequence("seqseq", d)
    seqfar = lambda self, d: self.sequence("seqfar", d)
    seqset = lambda self, d: self.sequence("seqset", d)
    seqbox = lambda self, d: self.sequence("seqbox", d)

    def far(self, d):
        return self.r.choice(["0", "400", "77"]) if d < 0 else f"(({self.value('int', d - 1)} * 37 + 100) % 401)"

    def farset(self, d):
        if d < 0: return self.r.choice(["{}", "{0}", "{7, 300}"])
        x = lambda: self.value("far", d - 1)
        return self.pick(lambda: f"{{{x()}, {x()}}}", lambda: f"({self.value('farset', d - 1)} \\cup {{{x()}}})", lambda: f"({self.value('farset', d - 1)} \\ {{{x()}}})",
                         lambda s=self.value("farset", d - 1): self.with_name("far", lambda n: f"{{{n} \\in {s} : {self.truth(d - 1)}}}"))

    def guarded(self, t, use, other, d):
        """Something that needs an element, behind a test that there is one, or seldom without the test."""
        q = self.value(t, d - 1)
        if self.r.random() < self.errors * 3:
            return use(q)
        test = self.r.choice([f"{q} # <<>>", f"Len({q}) > 0", f"Len({q}) # 0", f"{q} = <<>>"])
        return f"(IF {test} THEN {other} ELSE {use(q)})" if test.endswith("= <<>>") else f"(IF {test} THEN {use(q)} ELSE {other})"

    def part(self, t, d):
        q = self.value(t, d - 1)
        return self.pick(lambda: f"SubSeq({q}, 1, Len({q}))", lambda: f"SubSeq({q}, 2, Len({q}))", lambda: f"SubSeq({q}, 1, Len({q}) - 1)", lambda: f"SubSeq({q}, 2, 1)",
                         lambda: f"First({q}, {self.value('int', d - 1)})", lambda: f"(IF Len({q}) > 1 THEN SubSeq({q}, 1, 2) ELSE {q})")

    def changed(self, t, d):
        """EXCEPT, also at an index that the sequence does not have."""
        q = self.value(t, d - 1)
        at = self.r.choice(["1", "2", f"Len({q})", self.value("int", d - 1)])
        self.scope.append(("@", ELEMENT[t]))
        new = self.value(ELEMENT[t], d - 1)
        self.scope.pop()
        return f"[{q} EXCEPT ![{at}] = {new}]"

    def procseq(self, d):
        return self.function("procseq", "Procs", "proc", "seqint", d)

    def boxes(self, d):
        return self.function("boxes", "Procs", "proc", "seqmessage", d)

    def box(self, d):
        if d >= 0 and self.r.random() < 0.6:
            field, t = self.r.choice([("n", "int"), ("w", "seqname"), ("w", "seqname")])
            return f"[{self.value('box', d - 1)} EXCEPT !.{field} = {self.value(t, d - 1)}]"
        return f"[n |-> {self.value('int', d - 1)}, w |-> {self.value('seqname', d - 1)}]"

    def element(self, t, d):
        """An element of a sequence of this type, or something else when there is none."""
        s = next(k for k, e in ELEMENT.items() if e == t)
        other = {"int": "0", "name": '"b"', "proc": "m2", "message": '[k |-> "go"]', "seqint": "<<>>", "far": "77", "farset": "{}", "box": "[n |-> 0, w |-> <<>>]"}[t]
        if self.r.random() < 0.3:
            q, i = self.value(s, d - 1), self.value("int", d - 1)
            inside = self.r.choice([f"{i} \\in DOMAIN {q}", f"{i} \\in 1..Len({q})", f"{i} >= 1 /\\ {i} <= Len({q})"])
            return f"(IF {inside} THEN {q}[{i}] ELSE {other})"
        return self.guarded(s, self.r.choice([lambda n: f"Head({n})", lambda n: f"{n}[1]", lambda n: f"{n}[Len({n})]"]), other, d)

    def value(self, t, d):
        """Now and then a value that comes out of a sequence, or a string made of two."""
        if d > 0 and t == "name" and self.r.random() < 0.02:
            return f"({self.value(t, d - 1)} \\o {self.value(t, d - 1)})"
        if d > 0 and t in ("int", "name", "proc", "message") and self.r.random() < 0.25:
            return f"Len({self.value(self.r.choice(list(ELEMENT)), d - 1)})" if t == "int" and self.r.random() < 0.5 else self.element(t, d)
        if d > 0 and t in ("far", "farset", "box") and self.r.random() < 0.35:
            return self.element(t, d)
        if d > 0 and t == "int" and self.r.random() < 0.08:
            return self.pick(lambda: f"Cardinality({self.value('farset', d - 1)})", lambda: f"({self.value('far', d - 1)} % 4)", lambda: f"{self.value('box', d - 1)}.n")
        if d > 0 and t in ("seqint", "seqname", "seqmessage") and self.r.random() < 0.25:
            if t == "seqname": return f"{self.value('box', d - 1)}.w"
            return f"{self.value('procseq' if t == 'seqint' else 'boxes', d - 1)}[{self.value('proc', d - 1)}]"
        return super().value(t, d)

    def truth(self, d):
        if d <= 0 or self.r.random() < 0.5:
            return super().truth(d)
        t = self.r.choice(list(ELEMENT))
        q = lambda: self.value(t, d - 1)
        s = q()
        return self.pick(lambda: f"{q()} {self.r.choice(['=', '#'])} {q()}", lambda: f"{q()} {self.r.choice(['=', '#'])} <<>>", lambda: f"Len({q()}) {self.r.choice(['<', '>', '=', '<='])} {self.r.randint(0, 3)}",
                         lambda: self.with_name("int", lambda n: f"({self.r.choice(['A', 'E'])} {n} \\in 1..Len({s}) : {s}[{n}] = {self.value(ELEMENT[t], d - 1)})".replace("(A ", "(\\A ").replace("(E ", "(\\E ")),
                         lambda: self.with_name("int", lambda n: f"(\\E {n} \\in DOMAIN {s} : {s}[{n}] = {self.value(ELEMENT[t], d - 1)})"),
                         lambda: f"{q()} \\in {self.r.choice(['Seq', 'Lists'])}({self.r.choice(self.sets_for(t))})", lambda: f"{q()} \\in {{<<>>, {q() if d > 1 else '<<>>'}}}",
                         lambda: f"{q()} \\in [{self.r.choice(['1..2', '1..3', '0..1', '{2, 3}', '{1}', '{}'])} -> {self.r.choice(self.sets_for(t))}]",
                         lambda: f"{self.value('far', d - 1)} \\in {self.value('farset', d - 1)}", lambda: f"{self.value('farset', d - 1)} {self.r.choice(['=', '\\subseteq'])} {self.value('farset', d - 1)}",
                         lambda: f"{self.value('procseq', d - 1)} = {self.value('procseq', d - 1)}", lambda: f"DOMAIN {s} = 1..{self.r.randint(0, 2)}",
                         lambda: f"{self.value('box', d - 1)} = {self.value('box', d - 1)}", lambda: f"{self.r.randint(0, 3)} \\in DOMAIN {s}",
                         lambda: f"{self.element('message', d)}.k {self.r.choice(['=', '#'])} {self.r.choice(['\"go\"', '\"vote\"'])}")

    @staticmethod
    def sets_for(t):
        return {"seqint": ["0..2", "Nat", "Int", "{1, 2}"], "seqname": ["Names", '{"a"}'], "seqproc": ["Procs", "{m1, m2}"], "seqmessage": ["Messages", '[k : {"go"}]'],
                "seqseq": ["Seq(0..1)", "Lists(Nat \\cap (0..3))"],
                "seqfar": ["0..400", "Nat", "0..76"], "seqset": ["SUBSET (0..400)", "SUBSET Nat"], "seqbox": ["[n : 0..3, w : Lists(Names)]"]}[t]

    # ---- actions ----

    def new_value(self, v):
        t = self.type_of(v)
        if v not in SEQUENCES:
            return super().new_value(v)
        short = lambda x: f"Shorter({x})" if t == "seqfar" else f"Short({x})"
        if t in ELEMENT:
            x = self.value(ELEMENT[t], 1)
            return self.pick(lambda: short(f"Append({v}, {x})"), lambda: short(f"Append({v}, {x})"), lambda: f"(IF {v} = <<>> THEN {v} ELSE Tail({v}))", lambda: short(self.value(t, 2)))
        if t in ("procseq", "boxes"):
            p, e = self.value("proc", 1), self.value("int" if t == "procseq" else "message", 1)
            return self.pick(lambda: f"[{v} EXCEPT ![{p}] = Short(Append(@, {e}))]", lambda: f"[{v} EXCEPT ![{p}] = IF @ = <<>> THEN @ ELSE Tail(@)]",
                             lambda: f"[i \\in Procs |-> Short({self.value(t, 1)}[i])]")
        return self.pick(lambda: f"[{v} EXCEPT !.w = Short(Append(@, {self.value('name', 1)}))]", lambda: f"[{v} EXCEPT !.w = IF @ = <<>> THEN @ ELSE Tail(@), !.n = (@ + 1) % 3]")

    def first(self):
        return {**super().first(), **FIRST}

    def spec(self):
        text, config = super().spec()
        return text, self.keep_going(config)

    def definitions(self):
        return ["Lists(Elements) == UNION {[1..n -> Elements] : n \\in 0..3}", f"Short(q) == IF Len(q) > {LONGEST} THEN SubSeq(q, 1, {LONGEST - 1}) ELSE q",
                "Long(Elements) == UNION {[1..n -> Elements] : n \\in 0..10}", "Shorter(q) == IF Len(q) > 9 THEN SubSeq(q, 3, 9) ELSE q",
                "First(qq, nn) == IF nn \\in 0..Len(qq) THEN SubSeq(qq, 1, nn) ELSE qq"]


def rules(program, more=""):
    """Returns the specs whose numbers are not those of RULES, as lines."""
    wrong = []
    for name, wanted in RULES.items():
        for way, numbers in zip(("ic", "iqc"), wanted):
            _, text = driver.run(Path(program).resolve(), driver.REPO / "test/semantics" / name, [f"-engine={way}{more}", "-stats"], 10)
            m = compiled.SAID.search(text)
            found = m and (int(m[1]), int(m[2]))
            if found != numbers:
                wrong.append(f"{name}: with {way} the evaluator did {found} states and entries, not {numbers}")
    return wrong


def write(folder, seed, count, step=1, program=None):
    compiled.write_all(lambda i: Maker(i).spec(), folder, "q", range(seed, seed + count, step), program)


def faulty(folder, faults=None):
    """Puts all faults into a copy of the sources at once. Returns those whose text is not there exactly once."""
    return compiled.faulty(folder, faults or [(what, "seqs", old, new) for what, old, new in FAULTS])


def noticed(program, old, number, folder):
    """What finds the fault with this number, or None. old is the program without it, and folder holds random specs."""
    way = f"z{number}"
    if wrong := rules(program, way):
        return f"{len(wrong)} rules, the first {wrong[0]}"
    # The ask is there and the answer is another one: the specs of the rules come first, because they have few states.
    for spec in [driver.REPO / "test/semantics" / name for name in RULES] + driver.folders(folder):
        for w in ("ic", "iqc", "rc"):
            found = driver.compare(program, [spec], [w + way], 1, 10, old)[0]
            # A run that takes too long says nothing about the fault.
            if found := [f for f in found if "exit None" not in f[2]]:
                return f"differs on {' '.join(found[0])}"
    return None


def drop_slow(folder, program, jobs=1, seconds=2):
    """Leaves out the specs that take the evaluator longer, and returns how many. -compare takes many times as long, and
    a time limit would then say something about the size of a spec and not about the engine."""
    def slow(spec):
        return driver.run(Path(program).resolve(), spec, (), seconds)[0] is None
    specs = driver.folders(folder)
    with ThreadPoolExecutor(jobs) as pool:
        large = [spec for spec, is_slow in zip(specs, pool.map(slow, specs)) if is_slow]
    for spec in large:
        shutil.rmtree(spec)
    return len(large)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=1000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--ways", default="ic,iqc")
    p.add_argument("--jobs", type=int, default=5)
    p.add_argument("--part", default="0/1", help="which part of the specs, as 0/4 for the first of four")
    p.add_argument("--keep", help="write the specs here instead of to a folder that is removed")
    p.add_argument("--only-write", action="store_true")
    p.add_argument("--all", action="store_true", help="also the specs that take the evaluator more than two seconds")
    p.add_argument("--rules", action="store_true")
    args = p.parse_args()
    if args.rules:
        wrong = rules(args.program)
        print("\n".join(wrong) or f"the rules hold in {len(RULES)} specs, with as many asks as they need")
        return 1 if wrong else 0
    part, parts = map(int, args.part.split("/"))
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(args.keep or temporary)
        write(folder, args.seed + part, args.count - part, parts, args.program)
        if args.only_write:
            return 0
        large = 0 if args.all else drop_slow(folder, args.program, args.jobs)
        found, sums = driver.compare(args.program, driver.folders(folder), args.ways.split(","), args.jobs, 40)
    for name, way, text in found[:40]:
        print(f"{name:10} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    print(f"{len(found)} differences" + (f", {large} large specs left out" if large else ""))
    return 1 if found or not sums["compared successors"] else 0


if __name__ == "__main__":
    sys.exit(main())
