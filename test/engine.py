#!/usr/bin/env python3
"""Build the test program of the code generator and run its checks, one line for each.

    CLANG=clang python3 test/engine.py [--programs 20000] [--jobs 8] [--faults [TEXT]]

operations  every operation and condition on numbers at the edges, with operands known and unknown
programs    random programs of operations as machine code, against an interpreter of their own
sharing     values that may not be used again after a jump into a loop or a move of a base
calls       a million calls into Blood, with values alive across them and a value store that moves
leaving     a Blood function that gives up under generated code, alone and in a run inside a run
closed      parts of a spec that the evaluator works out for the compiler, and that fail, print or meet a string
output      a search that starts again writes nothing twice
shapes      values to bits and back, equal bits for equal values, and shapes that are widened
lookups     the generated lookup against a slow one: both layouts, every exit, pieces that end inside a source,
            initial states, the largest states, and a table that is crowded at its end
full        a table that cannot grow any more ends the run
faults      each planted fault still has its text in the sources exactly once
found       the shapes that are found for each spec of test/engine/infer: those written in its .txt file, large enough
            for every state, and with the output of a run without them
ahead       specs whose constants print, fail or meet new strings: a run in which they were worked out ahead writes the same
            as one without
driver      the search by the engine against the search by the evaluator, on every spec of test/semantics and in
            every way of driver.py
compiled    the rules of order in compiled code, the same comparison with compiled code, and random specs
sequences   the same for sequences and held values, with random specs of their own
recalled    the same for operators that use themselves, functions that grow, bags and stored sets
sets        the same for sets that depend on the state, also with every set stored as a row of its members
keys        the same for the keys of states with a VIEW or SYMMETRY

--faults plants one fault at a time in a copy of the sources. Each must make a check fail. Those of compiled.py, sequences.py,
sets.py, recalled.py and keys.py are in one program each, which takes the one that it is told to.
"""
import argparse, atexit, collections, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import compiled
import driver, repeat
import liveness
import keys
import recalled
import sequences
import sets

REPO = Path(__file__).resolve().parent.parent

# file, what is replaced, what replaces it
FAULTS = [
    ("tape", "if i != 0 { while i < N { st(USABLE + i * 8, SKIPPED); i = i + 1; } }", ""),
    ("tape", "pub fn loop_here(l: i64) { forget(EVERY); here(l); }", "pub fn loop_here(l: i64) { here(l); }"),
    ("tape", "pub fn loop_here(l: i64) { forget(EVERY); here(l); }", "pub fn loop_here(l: i64) { forget(EVERY); emit(LABEL, 0, 0, l); }"),
    ("tape", "if k == CALL || k == SLOW || k == CODE_CALL { forget(B_CTX); }", ""),
    ("tape", "        if k == BUMP { forget(a); }\n", ""),
    ("tape", "if k == ANDN { return x & (y ^ -1); }", "if k == ANDN { return (x ^ -1) & y; }"),
    ("tape", "if cell(a) || cell(b) { return emit(k, a, b, 0); }", ""),
    ("x64", "        st(INSIDE + j * 8, 2);\n", "        st(INSIDE + j * 8, 1);\n"),
    ("x64", "ld(INSIDE + a * 8) == 2 }", "ld(INSIDE + a * 8) != 0 }"),
    ("x64", "if ld(SLOT_END + s * 8) < v {", "if ld(SLOT_END + s * 8) <= v + 8 {"),
    ("x64", "(what(ob(i)) == tape.CONST || place(ob(i)) != d + 1) { d }", "true { d }"),
    ("tape", "forget(B_CTX); forget(B_OUT); here(l); }", "here(l); }"),
    ("tape", "branch(if cond == NE { oc(a) } else { oc(a) ^ 1 }, oa(a), ob(a), l);", "branch(oc(a), oa(a), ob(a), l);"),
    ("x64", "if v < ld(LOOPS + k * 16) { e =", "if false { e ="),
    ("x64", "let across: bool = ", "let across: bool = false && "),
    ("x64", "let t: i64 = if d == rb && d != ra { RAX } else { d };", "let t: i64 = d;"),
    ("x64", "fn near(off: i64) -> bool { off >= -128 && off <= 127 }", "fn near(off: i64) -> bool { off >= -128 && off <= 128 }"),
    ("x64", "FRAME_BYTES = ((FRAME + 6) | 1) * 8;", "FRAME_BYTES = (FRAME + 6) * 8;"),
    ("x64", "if values == 1 {", "if values >= 1 {"),
    ("x64", "if what(oa(j)) == tape.CELL || what(ob(j)) == tape.CELL { return false; }", ""),
    ("link", "        st(c + ctx.SP, sp);\n", ""),
    ("x64", "with_constant(G_SUB, RSP, 8);", ""),
    ("link", "    eval.depth_back(ld(p + 24));\n", ""),
    ("link", "        lex.forget_ranks(ld(saved + SAVED));\n", ""),
    ("link", "    eval.back_to_place(p + 48);\n", ""),
    ("eval", "    if lex.rank(s) == 0 { @unsafe { READ = READ | 2; } }\n", ""),
    ("mem", "        if PLACE > SENT { SENT = PLACE; }\n", "        SENT = PLACE;\n"),
    ("shape", "if first && low >= 0 && high <= 255 { return number(0, 255); }", "if first && low >= 0 { return number(0, 255); }"),
    ("shape", "if USED % WORD + leaf_bits(s, 0) > WORD {", "if false {"),
    ("shape", "if value.argument(v, i) != elem(a(s), i) { refuse(s, v); return; }", ""),
    ("shape", "        if bits(s) == 0 { st(s + S_WORD, 0); st(s + S_SHIFT, 0); return; }\n", ""),
    ("shape", "if REFUSED == 0 { REFUSED = s; REFUSED_VALUE = v; }", "REFUSED = s; REFUSED_VALUE = v;"),
    ("shape", "if lazy(v) || !value.is_fcn(v)", "if !value.is_fcn(v)"),
    ("shape", "    if lazy(x) || lazy(y) { return false; }\n", ""),
    ("shape", "while i >= old && p < top()", "while i < 0 && p < top()"),
    ("shape", "|| kind(element) == HELD ||", "||"),
    ("shape", "        if b(s) == 0 { return value.EMPTY_TUP; }\n", ""),
    ("shape", "if size(list) > LONGEST_LIST { 0 }", "if size(list) > 10 { 0 }"),
    ("shape", "(WORD - shift(s) - length_bits(s)) / n;", "(WORD - length_bits(s)) / n;"),
    ("shape", "bits(element) > WORD || n > WIDEST", "bits(element) > WORD || n > 100000"),
    ("shape", "return handle(value.make1(value.TUP, v)) - value.TUP + LARGE;", "return handle(value.make1(value.TUP, v));"),
    ("visit", "write(ctx.MADE, two(tape.ADD, BEFORE,", "write(ctx.MADE, two(tape.ADD, fetched(ctx.MADE),"),
    ("visit", "if (can & OUTSIDE) != 0 { branch(tape.NE, two(tape.AND, h, int(ctx.OUTSIDE)), int(0), tests); }", ""),
    ("visit", "    if helpers { write_cursor(behind); }\n", ""),
    ("visit", "        branch(tape.EQ, before, int(0), dead);\n", "        tape.jump(dead);\n"),
    ("visit", "branch(tape.EQ, d, int(0), known);", "tape.jump(known);"),
    ("visit", "two(tape.ADD, c(ctx.FIRST), source), 0);", "c(ctx.FIRST), 0);"),
    ("visit", "    emit(tape.SET, before, int(0), 0);\n", ""),
    ("visit", "slot(if layout == STATES { hash(word, 1) } else { s })", "slot(s)"),
    ("visit", "if words == 1 && bits <= 63 && keys == 0 && !edges { STATES } else { NUMBERS }", "STATES"),
    ("visit", "if words == 1 && bits <= 63 &&", "if words == 1 && bits <= 64 &&"),
    ("visit", "const TOP: i64 = -9223372036854775807 - 1;", "const TOP: i64 = 4611686018427387904;"),
    ("visit", "mask), 0);\n    tape.jump(probe);\n    here(make);\n    emit(tape.PUT, at, s, 0);", "int(-1)), 0);\n    tape.jump(probe);\n    here(make);\n    emit(tape.PUT, at, s, 0);"),
    ("visit", "two(tape.XOR, emit(tape.AT, e, 0, from_key + i * 8), emit(tape.AT, p, 0, i * 8))", "if from_key > 0 { int(0) } else { two(tape.XOR, emit(tape.AT, e, 0, from_key + i * 8), emit(tape.AT, p, 0, i * 8)) }"),
    ("visit", "while i < key_length(w) { emit(tape.PUT, to_key,", "while i < key_length(w) - 1 { emit(tape.PUT, to_key,"),
    ("visit", "        if bits == 0 { mem.no_memory(); }\n", ""),
    ("visit", "if bits >= 32 { 0 } else if bits + 2 > 32 { 32 } else { bits + 2 }", "if bits >= 32 { 0 } else { bits + 2 }"),
    ("tape", "if oc(b) == 0 && oc(c) == 1 { return two(XOR, a, int(1)); }", "if oc(b) == 0 && oc(c) == 1 { needs(a); return a; }"),
    ("tape", "k == TEST || (k == AND && known(ob(v)) && oc(ob(v)) == 1) || (k == SHR && known(ob(v)) && oc(ob(v)) == 63)", "k == TEST || k == AND || (k == SHR && known(ob(v)) && oc(ob(v)) == 63)"),
    ("x64", "else if k == tape.JUMP || k == tape.LEAVE { live = false; }", "else if k == tape.JUMP || k == tape.BR || k == tape.LEAVE { live = false; }"),
    ("x64", "if k == tape.LABEL { if ldb(REACHED + oc(i)) != 0 { live = true; } }", "if k == tape.LABEL { }"),
    ("x64", "k == tape.LABEL || k == tape.CONST || (k <= tape.BASE || k == tape.CELL) && ld(LAST + i * 8) == 0", "k == tape.LABEL || k == tape.CONST || k == tape.SET || (k <= tape.BASE || k == tape.CELL) && ld(LAST + i * 8) == 0"),
    ("visit", "if ld(b + ctx.COUNT) > 0 {", "if ld(b + ctx.COUNT) < 0 {"),
]
# Faults in the search for shapes, which the specs of test/engine/infer have to notice.
INFER_FAULTS = [
    ("a range that never becomes a guess", "infer", "grew(r, p) > NUMBER_ROUNDS", "grew(r, p) > 1000000"),
    ("no way down from an endless range", "infer", "while i < 3 && come_down(start)", "while i < 0 && come_down(start)"),
    ("a changed value taken for the old one", "infer", "    if ld(d + ROUND_AT) != MARKED { return d; }\n", "    if MARKED < 0 { return d; }\n"),
    ("an unknown value taken for the old one", "infer", "(d == old && !unsure(d))", "d == old"),
    ("a name that still means what it did before a guard", "infer", " && same_variables(ld(b + B_READ), ld(b + B_CUR))", ""),
    ("a call remembered for other variables", "infer", "if ld(p) != ld(CUR + i * 8) { return false; } p = p + 8;", "p = p + 8;"),
    ("a case that is not looked at again", "infer", "((mask >> (if i > 62 { 62 } else { i })) & 1) == 1 { return true; }", "((mask >> (if i > 62 { 62 } else { i })) & 1) == 1 { return i < 0; }"),
    ("cases that always seem out of date", "infer", "if ld(CHANGED + i * 8) > time &&", "if ld(CHANGED + i * 8) >= 0 &&"),
    ("a primed argument that is lost on the way", "infer", "        else if b != 0 && ld(b + 8) == H_LATER { env = bind(s, H_LATER, ld(b + 16), ld(b + 24), env); }\n", ""),
    ("a built-in operator that is passed and then lost", "infer", "if k == R_PARAM { passed = BODY; }", ""),
    ("an action in an operator that is passed", "infer", "if !described(b) && ld(b + 8) != H_LETDEF && ld(b + 16) != 0", "if ld(b + 8) == H_LATER"),
    ("a type that is taken for a claim", "infer", "meet(d, ld(TYPES + v * 8))", "d"),
    ("a claim that leaves no room for what breaks it", "infer", "            if more != 0 { roomier(", "            if more != 0 && i < 0 { roomier("),
    ("a constraint that forgets the states outside", "infer", "cut_off(good, INSIDE_OF, OUTSIDE, v)", "meet(good, ld(INSIDE_OF + v * 8))"),
    ("an operator that fails on a mixed list", "infer", "    if ld(l) != LIST { return l; }\n    let t: i64 = top();\n", "    if ld(l) != 0 { return l; }\n    let t: i64 = top();\n"),
    ("a domain that is not listed", "infer", "    if !lazy(v) || !value.is_set(v) || count(members(v)) > LONGEST { return know(v); }", "    if LONGEST > 0 { return know(v); }"),
    ("the names of a record in the place of its value", "infer", "let free: bool = (look(n) & (READS | NAMES)) != 0;", "let free: bool = true;"),
    ("a recursion that is not followed to its end", "infer", "while ld(c + 48) == 1 && times < 20 {", "while ld(c + 48) == 1 && times < 1 {"),
    ("a guess that is not given the room there is", "infer", "        ROOMY = 2;\n", ""),
    ("a closed part that takes for ever", "link", "        value.PATIENCE = patience;\n", ""),
    ("no limit for the work", "infer", "if LEFT < 0 { link.leave(); }", ""),
    ("a variable given up that is settled", "infer", "if (open & bit_of(i)) != 0 {", "if open != 0 {"),
    ("a guard on a primed variable that stays", "infer", "            CUR = cur; NXT = nxt;\n            leave_scenes(chain);\n            i = i + 1;\n        }\n        r\n", "            CUR = cur;\n            leave_scenes(chain);\n            i = i + 1;\n        }\n        r\n"),
    ("fields that only Init suggests", "infer", "    if ld(a) == FCN && ld(a + GROWN) == 1 &&", "    if false && ld(a) == FCN &&"),
    ("a guess that forgets a number of more than 8 bits", "infer", "    if wide { return shape.number(LOWEST, HIGHEST); }\n", ""),
    ("a mixture that TLC cannot compare", "shape", "good = comparable(ld(p + 8), v);", "good = good || comparable(ld(p + 8), v);"),
]
# What stays behind when something was worked out ahead, which the specs whose names begin with ahead_ have to notice.
AHEAD_FAULTS = [
    ("kept values that stay", "link", "    value.undo(ld(p + 40));\n", ""),
    ("only one kept value put back", "value", "        let p: i64 = ld(notes) + cnt(notes) * 8;\n", "        let p: i64 = ld(notes) + n * 8;\n"),
    ("a listed set that is not noted", "value", "if !lazy(r) && TRYING != 2 && keep(q, v) { keep(q + 8, r); }", "if !lazy(r) && !loose(v) { st(q, v); st(q + 8, r); }"),
    ("a flag that stays", "eval", "OTHER = ld(p + 96); ", ""),
    ("output that stays", "link", "    if mem.out_len() > ld(p + 16) { mem.out_cut(ld(p + 16)); }\n", ""),
    ("constants that stay after a restart", "drive", "        mem.again(BEGUN);\n    }\n    link.back_to_mark();\n", "        mem.again(BEGUN);\n    }\n"),
]
# Faults in the search, which driver.py has to notice. The first ones stand for faults of a compiler: they change
# what the stand-in for compiled actions in compare.blood writes.
FED = "        let n: i64 = cnt(MADE) / (drive.W + 1);\n"
DRIVER_FAULTS = [
    ("a missing guard", "compare", FED, "        if cnt(MADE) > 0 { let mut z: i64 = 0; while z <= drive.W { add(MADE, at(MADE, z)); z = z + 1; } }\n" + FED),
    ("two choices swapped", "compare", FED, "        if cnt(MADE) > drive.W + 1 { let mut z: i64 = 0; while z <= drive.W { let y: i64 = at(MADE, z); mem.put(MADE, z, at(MADE, z + drive.W + 1)); mem.put(MADE, z + drive.W + 1, y); z = z + 1; } }\n" + FED),
    ("< for <=", "compare", FED, "        let mut n: i64 = cnt(MADE) / (drive.W + 1); if n > 0 { n = n - 1; }\n"),
    ("a write left out", "compare", "st(words + j * 8, tape.emit(tape.AT, e, 0, j * 8));", "st(words + j * 8, if j == w - 1 { tape.load(tape.B_STATE, j * 8) } else { tape.emit(tape.AT, e, 0, j * 8) });"),
    ("a missing write check", "compare", "if drive.pack(search.PLAIN, e) >= 0 { link.leave(); }", "drive.pack(search.PLAIN, e);"),
    ("a flag not set", "compare", "st(e + w * 8, ctx.ALL_CHECKS | step |", "st(e + w * 8, step |"),
    ("a constraint ignored", "compare", "step | same | (if inside { 0 } else { ctx.OUTSIDE })", "step | same"),
    ("no ask before a successor that comes after output or a new string", "compare", "if effects() || !eval.ALIKE && search.is_shaped() {", "if !eval.ALIKE && search.is_shaped() {"),
    ("no ask at output or a new string at the end", "compare", "            if effects() { link.leave(); }\n        } else {\n            eval.EMIT = note;", "        } else {\n            eval.EMIT = note;"),
    ("room for one word for each variable", "compare", "WORDS = grab(drive.W); OTHER = grab(drive.SIZE / 8);", "WORDS = grab(search.VARS + 1); OTHER = grab(1);"),
    ("a successor that is not the same as its source", "compare", "odd && equals_source(e)", "odd"),
    ("a flag not set after an ask", "drive", "ctx.ALL_CHECKS | steps_or_starts(ASKED < 0) |", "steps_or_starts(ASKED < 0) |"),
    ("a wrong parent", "visit", "two(tape.ADD, c(ctx.FIRST), source), 0);", "c(ctx.FIRST), 0);"),
    ("a skip count of 0", "drive", "SKIP = c(ctx.MADE) / SIZE;", "SKIP = 0;"),
    ("a skip count of one drain", "drive", "SKIP = c(ctx.MADE) / SIZE;", "SKIP = if c(ctx.MADE) / SIZE > 3 { 3 } else { c(ctx.MADE) / SIZE };"),
    ("states that move in a drain", "drive", "        empty_buffer();\n        save(EXPANDING);", "        set(ctx.NEXT, c(ctx.BUFFER)); set(ctx.OUT, c(ctx.BUFFER));\n        save(EXPANDING);"),
    ("output that stays held after a drain", "drive", "        mem.release();\n        let bad", "        let bad"),
    ("comparisons that cannot fail any more after an evaluation was left", "eval", " value.TRYING = 0;", ""),
    ("initial states that are not shown as written", "drive", "{ search.initial_as_written(search.PLAIN); }", "{ search.copy(search.PLAIN, search.ROW); }"),
    ("initial states that nobody counts one by one", "drive", "if search.LEVEL == 0 { let mut i", "if false { let mut i"),
    ("an action constraint that is forgotten after an ask", "drive", "let inside: bool = search.accepted();", "let kept: i64 = search.ACTION_CONSTRAINTS; search.ACTION_CONSTRAINTS = arr(0); let inside: bool = search.accepted(); search.ACTION_CONSTRAINTS = kept;"),
    ("an ask that does not look up earlier sources", "drive", "if done || whole > c(ctx.SOURCE) { look(whole, last); }", "if done { look(whole, last); }"),
    ("a source that is not closed after an ask", "drive", "            st(end_of(s), c(ctx.BUFFER));\n", ""),
    ("output of a drain that is lost at an ask", "drive", "        save(EXPANDING);\n", "        mem.hold();\n"),
    ("an error in a drain that leaves expand", "drive", "= value.FAIL_START;\n        value.FAIL_START = REPORT;\n", "= value.FAIL_START;\n"),
    ("strings that stay known after an ask", "drive", "            lex.forget_ranks(ld(p + link.SAVED));\n", ""),
    ("a state that a drain moves", "drive", "    set(ctx.STATE, state(c(ctx.FIRST) + c(ctx.AT)));\n", "    if c(ctx.AT) == 0 { set(ctx.STATE, state(c(ctx.FIRST))); }\n"),
    ("a trace that takes empty functions for <<>>", "drive", "mem.put(search.SHAPES, n, kept(x));", "mem.put(search.SHAPES, n, 0);"),
    ("a source with an empty function that generated code sees", "drive", "let hidden: i64 = hidden_source(first, n);", "let hidden: i64 = n;"),
    ("empty functions kept for a known state", "drive", "if SHAPED && c(ctx.COUNT) > count {", "if SHAPED {"),
    ("no ask at an empty function", "compare", "if effects() || !eval.ALIKE && search.is_shaped() {", "if effects() {"),
    ("output that is repeated after a restart", "drive", "RESTARTS_WRITTEN + 1; }\n        mem.again(BEGUN);\n", "RESTARTS_WRITTEN + 1; }\n"),
    ("a parent that is wrong after a restart", "drive", "if p == 4294967295 { -1 }", "if i == 0 && @unsafe { RESTARTS } > 0 { 42 } else if p == 4294967295 { -1 }"),
    ("counts that survive a restart", "drive", "EDGE = 0;\n        search.GENERATED = 0; search", "EDGE = 0;\n        search"),
    ("outdegrees that survive a restart", "drive", "        while i < 32 { st(c(ctx.DEGREES) + i * 8, 0); i = i + 1; }\n", ""),
    ("entries counted behind a violation", "drive", "let more: i64 = (c(ctx.NEXT) - COUNTED) / SIZE;\n                COUNTED = c(ctx.NEXT);", "let more: i64 = (end - COUNTED) / SIZE;\n                COUNTED = end;"),
    ("a state outside that is taken for a stored one", "drive", "let kept: bool = invariants && (ld(e + W * 8) & ctx.OUTSIDE) == 0;", "let kept: bool = invariants;"),
    ("a level without its depth", "drive", "if head == EDGE { note_depth(); search", "if head == EDGE { search"),
    ("one state too many taken", "drive", "counts(head + 1);", "counts(head + 2);"),
    ("a known state that is checked twice", "drive", "        if invariants {\n            eval.look_at(search.SHAPED", "        if true {\n            eval.look_at(search.SHAPED"),
]

# Faults in the properties, by rule: how they are taken apart, what is worked out when, the graph, and the code for them. Each
# name begins with "property:", so that --faults property: plants these.
PROPERTY_FAULTS = [("property: " + what, *rest) for what, *rest in [
    ("a part that is left out", "live", "if k == parse.N_CONJ { while i < nn(n) { part(", "if k == parse.N_CONJ { i = 1; while i < nn(n) { part("),
    ("a property of steps that is not tested", "live", "{ add(STEPS, name); add(STEPS, w); }", "{ }"),
    ("a property of the start that is not tested", "live", "        add(STARTS, name); add(STARTS, w);\n", ""),
    ("only the first member of a set", "live", "part(na(n), place_name(na(n))); leave(); i = i + 1; }", "part(na(n), place_name(na(n))); leave(); i = i + 1000; }"),
    ("fairness of a part of the state taken for all of it", "live", "if ldb(NAMED + i) == 0 { return false; }", ""),
    ("a fair step that does not change v", "live", "st(list, changed); st(list + 8, a);", "st(list, a); st(list + 8, a);"),
    ("a level that counts what a LET defines", "live", "if lets { new_node(parse.N_LET, n, r, nb(l), 0, nn(l)) } else { r }", "new_node(parse.N_LET, n, r, nb(l), 0, nn(l))"),
    ("a subscript with more than variables that nobody works out", "live", "if kind(n) != parse.N_TUP { return false; }", "if kind(n) != parse.N_TUP { return true; }"),
    ("the second of two bounds that goes with the first", "live", "                left = left / value.size(v);\n", ""),
    ("the constant FALSE as a part", "live", "if ld(d + resolve.F_VALUE) != TRUE { config_error(\"The spec is trivially false because \", name_of(n), \" is false.\"); }", ""),
    ("the literal FALSE as a part", "live", "if is_built_in(n, resolve.P_FALSE) { config_error(", "if false { config_error("),
    ("a variable that must always hold without its name", "live", "if is_name(a) || kind(a) == parse.R_VAR { name_of(a) }", "if is_name(a) { name_of(a) }"),
    ("a property for all members of nothing", "live", "if cnt(list) == 0 { tautology(); }", ""),
    ("a parameter that stands for a formula", "live", "if given != 0 { let r: i64 = step_out(); part(given, name); step_in(r); return; }", ""),
    ("three names without the last comma", "live", "else if n == 2 { \" and \" } else { \", and \" }", "else { \" and \" }"),
    ("a property without a next state", "search", " || live.ON || live.many(live.STEPS) > 0) {", ") {"),
    ("a start that is not tested after an error", "search", "        while i < live.many(live.STARTS) {\n            if check(", "        while i < 0 {\n            if check("),
    ("a property that is an operator with arguments", "live", "if is_application(n) && !is_recursive(n) && !stays_whole(n) {", "if false {"),
    ("a set in a \\A that depends on the \\A around it", "live", "if kind(at(LETS, j)) == parse.N_EX { v = value.elem(value.shaped(v), 0); }", ""),
    ("a formula that prints and is worked out once", "live", "if prints(x) { @unsafe { PRINTING = true; } }", ""),
    ("a predicate that stands twice under one name", "live", "add(PLACES, which); cnt(PLACES) - 1", "add(PLACES, which); cnt(PLACES) - 1 - (cnt(PLACES) - 1) % 2"),
    ("strong fairness taken for weak", "live", "let strong: bool = nc(n) != 0;", "let strong: bool = false;"),
    ("a premise that is not negated", "live", "r = formula.either(formula.negation(x), formula_of(", "r = formula.either(x, formula_of("),
    ("leads to without its first part", "live", "return formula.always(formula.either(formula.negation(x), formula.eventually(formula_of(item(nb(n), 1)))));", "return formula.always(formula.eventually(formula_of(item(nb(n), 1))));"),
    ("the ELSE side under the wrong condition", "live", "formula.both(formula.negation(x), formula_of(nc(n)))", "formula.both(x, formula_of(nc(n)))"),
    ("a condition that is constant and split all the same", "live", "if c >= 0 { return formula_of(if c == 1 { nb(n) } else { nc(n) }); }", ""),
    ("for all taken for there is", "live", "let sort: i64 = if k == parse.N_CONJ || k == parse.N_ALL {", "let sort: i64 = if k == parse.N_CONJ {"),
    ("all of nothing taken for false", "live", "return formula.constant(k == parse.N_ALL);", "return formula.constant(k == parse.N_EX);"),
    ("a temporal formula in a parameter that TLC refuses", "live", "    if l > 2 { cannot(n); }\n    if l <= 0", "    if l > 2 { return formula_of(item(nb(ld(ld(LETS))), 0)); }\n    if l <= 0"),
    ("the fairness of the first condition only", "live", "formula.give_flat(formula.AND, formula_of(at(PARTS, i))); i = i + 3; }", "formula.give_flat(formula.AND, formula_of(at(PARTS, i))); i = i + 300; }"),
    ("cases of one formula without the last one", "live", "put(SOLUTIONS, s * SOLUTION + LAST_CASE, c); }", "}"),
    ("a case without what holds from one step on", "live", "add(CASES, about_steps(ends, true));", "add(CASES, about_steps(ends, false));"),
    ("a tableau taken for its last node", "live", "if ld(next) != 1 || end != -1 && end != ld(next + 8) { end = -2; }", "if ld(next) != 1 { end = -2; }"),
    ("a promise that the short way forgets", "live", "let mut end: i64 = if ld(ld(t + 16)) == 0 { -1 } else { -2 };", "let mut end: i64 = -1;"),
    ("a finite behaviour that is not enough for TLC", "live", "if is_empty_case(c) { put(SOLUTIONS, s * SOLUTION + FINITE, 1); CAN_BE_FINITE = true; }", ""),
    ("a finite behaviour that is taken for enough", "live", "if is_empty_case(c) { put(", "if true { put("),
    ("a test with one word of the label", "live", "while i < WORDS { if (ld(bits + i * 8)", "while i < 1 { if (ld(bits + i * 8)"),
    ("a predicate that must be false and may be true", "live", "    st(look + w, ld(look + w) | bit);\n", "    if !no { st(look + w, ld(look + w) | bit); }\n"),
    ("a disjunction in a node that nobody looks at", "live", "while i <= ld(ld(test)) { if !is_true(ld(ld(test) + i * 8), p) { return false; } i = i + 1; }", ""),
    ("an error in a step that nobody finds", "live", "if ld(FRESH + j % rows * 8) == 1 { steps_now(s, j % rows, true); }", "steps_now(s, 0, true);"),
    ("an error in the state itself that nobody finds", "live", "            states_now(s);\n            let nodes", "            let nodes"),
    ("an error in the next state that comes late", "live", "if ld(FRESH + j * 8) == 1 { node_now(ld(test_at(s, i)), j); }", ""),
    ("an error in an initial state that comes late", "live", "nodes_now(s, first_nodes(s), 0, 1);", ""),
    ("a predicate worked out behind a false one", "live", "while i <= ld(list) && now(ld(list + i * 8), j, j, false) != 0 { i = i + 1; }", "while i <= ld(list) { now(ld(list + i * 8), j, j, false); i = i + 1; }"),
    ("equal successors that count twice", "live", "        if j == 0 || rows > 64 && !PRINTING { return true; }\n", "        if j >= 0 { return true; }\n"),
    ("a step to the state itself taken for one of the action", "live", "if p == q && form != 0 { return form == SQUARE; }", "if p == q && form != 0 { return true; }"),
    ("an action that is possible because the state repeats itself", "live", "if !WITH_KEYS && edge(e) != p { return true; }", "if !WITH_KEYS { return true; }"),
    ("a step that the case does not allow", "live", "link_point(e) }) == 0 { return false; }", "link_point(e) }) == 0 { return true; }"),
    ("a component that is not cut down", "live", "if stays(at(all, a + i)) { set_mark(at(all, a + i), 0); }", "set_mark(at(all, a + i), 0);"),
    ("a component cut by the wrong steps", "live", "if m >= low && m != 0 || !all && !may_go(v, e - 1) { continue; }", "if m >= low && m != 0 { continue; }"),
    ("a way through a state that keeps the property", "live", "if reached_from(t) == 0 && can_go_to(t) { reach(t, s + 1); }", "if reached_from(t) == 0 { reach(t, s + 1); }"),
    ("a start that the property does not speak about", "live", "while i < first { if passes(test_at(SOLVED, i), s) { return true; } i = i + 1; }\n        first == 0", "true"),
    ("a witness outside the component", "live", "if ldb(INSIDE + t) == 1 && true_of(l, p, link_point(e)) == 1 && may_go(n, e) { return t; }", "if true_of(l, p, link_point(e)) == 1 && may_go(n, e) { return t; }"),
    ("a state that repeats itself without looking at fairness", "live", "else if true_of(f, p, p) == 0 { return false; }", ""),
    ("a state that repeats itself against strong fairness", "live", "if is_true(formula.part(f, 0), p) && true_of(formula.part(f, 1), p, p) == 0 { return false; }", ""),
    ("a node that only promises", "live", "if !formula.keeps(node_formulas(n), f) { return false; }", ""),
    ("a component without looking at what it needs", "live", "if at(NEEDS, 2 * k) != TAKES && !found_in(list, p, k) { good = false; }", ""),
    ("a component against strong fairness", "live", "        if out == 0 { return true; }\n", "        if out >= 0 { return true; }\n"),
    ("the rest of a component after strong fairness", "live", "        while i <= n { components(at(list, p + i), list); i = i + 1; }\n        false", "        false"),
    ("a loop without the step of strong fairness", "live", "if at(NEEDS, 2 * k) == TAKES && !found_in(list, p, k) { put(NEEDS, 2 * k, NOTHING); }", "if at(NEEDS, 2 * k) == TAKES { put(NEEDS, 2 * k, NOTHING); }"),
    ("a state without a step that is forgotten", "live", "while e < end && ld4(edges + e * 4) == s { e = e + 1; }", ""),
    ("a name of a property that holds", "live", "while i < cnt(CLAIMED) && !(at(CLAIMED, i) == p && !holds_from(at(CLAIMED, i + 1), 0)) { i = i + 2; }", "while i < cnt(CLAIMED) && at(CLAIMED, i) != p { i = i + 2; }"),
    ("a trace with a state twice", "live", "if cnt(states) == 0 || at(states, cnt(states) - 1) != s { add(states, s); }", "add(states, s);"),
    ("a node that is found late and not gone through", "live", "if s < EXPANDED { add(LATER, n); } else {", "if s < EXPANDED { } else {"),
    ("a VIEW and the first of two steps to one place", "live", "if state_of(point_at(i)) == state_of(point_at(e)) && node_passes(t, point_at(i)) { return false; }", ""),
    ("a VIEW and a step inside one node", "live", "while WITH_KEYS && s < SIZE {", "while WITH_KEYS && s < 0 {"),
    ("a VIEW and the step to itself that comes first", "live", "!(late && to == s && node_passes(t1, p))", "true"),
    ("a VIEW with the actions of another step", "live", "let known: i64 = ld(at(POINTS, q * POINT + 6) + a * 8);", "let known: i64 = ld(at(POINTS, q * POINT + 6));"),
    ("a denied [] that stays []", "formula", "return if negated { eventually(x) } else { always(x) };", "return always(x);"),
    ("a denied <> that stays <>", "formula", "return if negated { always(x) } else { eventually(x) };", "return eventually(x);"),
    ("a denied conjunction that stays one", "formula", "let to: i64 = if negated { other(k) } else { k };", "let to: i64 = k;"),
    ("a denied strong fairness", "formula", "return both(always(eventually(part(l, 0))), eventually(always(negation(part(l, 1)))));", "return eventually(always(negation(part(l, 1))));"),
    ("a constant in a list", "formula", "else if (what(x) == 0) == (k == AND) { taken(from); return x; }", ""),
    ("a list of true parts", "formula", "if ld(list) == 0 { return constant(k == AND); }", "if ld(list) == 0 { return constant(k != AND); }"),
    ("again and again of one of two", "formula", "if ld(often) > 1 { give(always(eventually(joined(OR, often)))); }", "if ld(often) > 1 { give(always(eventually(ld(often + 8)))); }"),
    ("cases that are all the first", "formula", "part(x, (c / each) % count(x))", "part(x, 0)"),
    ("actions where TLC allows none", "formula", "    if acts(l) { mem.message(2214, 1); say(\"Temporal formulas containing actions must be of forms <>[]A or []<>A.\\n\"); quit(255); }\n", "    if acts(l) { return OFTEN_STEP; }\n"),
    ("two formulas that are taken for one", "formula", "    if count(a) != count(b) { return false; }\n    let mut i: i64 = 0;", "    let mut i: i64 = 1;"),
    ("a node without what [] asks of it", "formula", "        if kind(x) == ALL || kind(x) == AND {\n", "        if kind(x) == AND {\n"),
    ("a promise that is only put off", "formula", "                close(added(t, a));\n", ""),
    ("a promise that must hold at once", "formula", "                close(added(t, b));\n", ""),
    ("a next node that forgets", "formula", "if kind(x) == NEXT { give(what(x)); }", ""),
    ("nodes that are the same when they are as large", "formula", "while i <= ld(a) { if !has(b, ld(a + i * 8)) { return false; } i = i + 1; }", ""),
    ("a promise inside a promise", "formula", "find_promises(part(l, 0)); find_promises(part(l, 1)); } else { find_promises(what(l)); }", "find_promises(part(l, 0)); find_promises(part(l, 1)); }"),
    ("an accepting node that asks for something", "formula", "    ld(ld(n)) == 0 && ld(ld(n + NODE_NEXT)) == 1", "    ld(ld(n + NODE_NEXT)) == 1"),
    ("no ask for the properties of a state", "code", "            ask_by_calls(ASKS_OF_STATE);\n", ""),
    ("no ask for a step that stays", "code", "            ask_by_calls(ASKS_OF_STAYING);\n", ""),
    ("a label with the bit of another predicate", "code", "eval_at(live.predicate(i), 0), i % live.IN_A_WORD); }", "eval_at(live.predicate(i), 0), i / 2 % live.IN_A_WORD); }"),
    ("a fact about another step", "code", "if PAIR_A != live.A || PAIR_B != live.B || PAIR_GROUP != group {", "if PAIR_A != live.A || PAIR_GROUP != group {"),
    ("an earlier finite behaviour that an error hides", "search", "live.stops(f(), INITIALS) { report_loop(); }", "false { report_loop(); }"),
    ("an earlier finite behaviour that a failure hides", "search", "live.stops(expanded(), INITIALS) {", "false {"),
    ("the counts of the whole search after a finite behaviour", "search", "if live.STOPPED >= 0 { count_until(live.STOPPED); }", ""),
    ("a loop with a VIEW that comes back to the very state", "search", "        BY_KEY = KEYED;\n", ""),
    ("symmetry and a state that is taken for its key", "live", "WITH_KEYS = config.VIEW != 0 || config.SYMMETRY != 0;", "WITH_KEYS = config.VIEW != 0;"),
    ("the successors of the state that a view stands for", "search", "        copy(live.B, ROW);\n", "        copy(working_row(0), ROW);\n"),
    ("components that are cut in pieces", "live", "if low < ld(q) { st(q, low); }", ""),
    ("components of two states that are lost", "live", "if n > 1 { add(found, n); }\n                while i < cnt(WAY) { set_mark(at(WAY, i), DONE); if n > 1 {", "if n > 2 { add(found, n); }\n                while i < cnt(WAY) { set_mark(at(WAY, i), DONE); if n > 2 {"),
    ("a loop without its witness", "live", "if !has_witness(BACK, k) { go_on(k, 0); }", ""),
    ("a loop that goes back to the wrong state", "live", "BACK = cnt(LASSO) - 1;\n", "BACK = 0;\n"),
    ("an edge to a known state that is lost", "visit", "            write_edge(two(tape.SUB, two(tape.AND, s, int(LOWER)), int(1)));\n", ""),
    ("an edge to a new state that is lost", "visit", "    if edges { write_edge(count); }\n", ""),
    ("an edge to the state before", "visit", "    if edges { write_edge(count); }\n", "    if edges { write_edge(two(tape.SUB, count, int(1))); }\n"),
    ("edges that end one source too late", "visit", "let state: i64 = two(tape.ADD, c(ctx.FIRST), source);", "let state: i64 = two(tape.ADD, two(tape.ADD, c(ctx.FIRST), source), int(1));"),
    ("edges that move and are lost", "drive", "set(ctx.EDGES, ld(live.EDGES) + edges * 4);", "set(ctx.EDGES, ld(live.EDGES));"),
    ("edges of the search before a restart", "drive", "        set(ctx.EDGES, c(ctx.EDGE_BASE));\n", ""),
    ("successors that a drain has looked up", "drive", "while i < edge_count() { load(live.edge(i)", "while i < 0 { load(live.edge(i)"),
    ("a step from the evaluator that is not tested", "drive", "ctx.ALL_CHECKS | steps_or_starts(ASKED < 0) |", "ctx.ALL_CHECKS |"),
    ("a step to a known state that is not tested", "drive", "        search.check_steps(kept);\n", "        if invariants { search.check_steps(kept); }\n"),
    ("an error after the last successor that is lost", "drive", "live.close(search.ROW, LABEL); search.WORK", "search.WORK"),
    ("an error that comes before a deadlock", "drive", "(SEEN > 0 || search.DEADLOCK == 0)", "(SEEN >= 0)"),
    ("a property of steps in the code that is not flagged", "code", "if fails { tape.emit(tape.SET, cell, int(flag), 0); }", ""),
    ("a step outside that is not flagged", "code", "two(tape.OR, step, int(flags_outside | ctx.OUTSIDE |", "two(tape.OR, int(0), int(flags_outside | ctx.OUTSIDE |"),
    ("an entry outside that skips what the constraints have shown", "code", "int(flags_outside | ctx.OUTSIDE |", "int((if flags == ctx.ALL_CHECKS { 0 } else { flags }) | ctx.OUTSIDE |"),
    ("a step that stays and is not tested", "code", "        if !tape.known(step) || tape.oc(step) != 0 { same = false; }\n", ""),
    ("ENABLED that wants every variable", "code", "if POSSIBLE != 0 { go(POSSIBLE); } else { finish(); }", "if POSSIBLE != 0 { let mut z: i64 = 0; while z < search.VARS { if ld(NXT + z * 8) == 0 { ask(Q_UNSET); return; } z = z + 1; } go(POSSIBLE); } else { finish(); }"),
    ("ENABLED in the state before", "code", "            CUR = NXT;\n            STATES = STATES + 1; STATE = STATES;\n", ""),
    ("no ask for the properties of the next state", "code", "if live.ON && INITIALLY { ask_as(ASKS_OF_FIRST); } else if live.ON && !APART { ask_here(ASKS_OF_NEXT); }", ""),
    ("no ask for a fair step", "code", "if live.ON && !INITIALLY && !APART { ask_here(ASKS_OF_STEP); }", ""),
    ("the last round of a loop left out", "code", "int(at(ROUNDS, i + 1)), at(ROUNDS, i + 2));", "int(at(ROUNDS, i + 1) - 1), at(ROUNDS, i + 2));"),
    ("a loop with an error that the evaluator finds first", "code", "            if !good { return false; }\n", ""),
    ("a status that a second error does not change", "search", "else if FAILED == W_STEP { 13 } else if FAILED == W_INVARIANT { 76 } else { 255 }", "else { ERROR_CODE }"),
    ("a violated property of steps that leaves its state in the queue", "search", "        KEPT_BACK = if kept { 1 } else { 0 };\n", ""),
    # the nine that a review found nobody to notice
    ("two halves of which one is compared", "formula", "if part(x, 0) == part(l, 0) && part(x, 1) == part(l, 1) { return x; }", "if part(x, 0) == part(l, 0) { return x; }"),
    ("a node that wants a predicate and its opposite", "formula", "if ld(t) > ld(terms) && !consistent(t) { return; }", ""),
    ("a condition that nobody tries", "live", "if !has_a_value(with_lets(n)) { return -1; }", "if true { return -1; }"),
    ("a condition taken for its opposite", "live", "if GIVEN == TRUE { 1 } else if GIVEN == FALSE { 0 } else { -1 }", "if GIVEN == TRUE { 0 } else if GIVEN == FALSE { 1 } else { -1 }"),
    ("an error in a predicate of a later node that comes late", "live", "            mark_all(ld(ld(ld(t) + 8 + i * 8) + formula.NODE_TESTS), IN_TABLEAU);\n", "            if i == 0 { mark_all(ld(ld(ld(t) + 8 + i * 8) + formula.NODE_TESTS), IN_TABLEAU); }\n"),
    ("a case against a node", "live", "if (ld(look + w) & bit) != 0 && ((ld(values + w) & bit) == 0) != no { return false; }", ""),
    ("the first word of the predicates taken for each", "live", "return (ld(bits_of(p) + i / IN_A_WORD * 8) >> (i % IN_A_WORD)) & 1;", "return (ld(bits_of(p)) >> (i % IN_A_WORD)) & 1;"),
    ("a finite behaviour for the first formula only", "live", "            if of_solution(s, FINITE) == 1 {\n", "            if s == 0 && of_solution(s, FINITE) == 1 {\n"),
    ("the first word of the actions taken for each", "code", "            let a: i64 = group * live.IN_A_WORD + i;\n            if !live.is_whole(a) {", "            let a: i64 = i;\n            if !live.is_whole(a) {"),
    ("a value of two kinds inside a record", "code", "    if shape.kind(s) == shape.FCN { while i < shape.b(s) { if has_held(shape.part(s, i)) { return true; } i = i + 1; } }\n", ""),
    # ENABLED, WF and SF in an instance
    ("an instance without variables of its own", "resolve", "        ANY_OWN = true;\n", ""),
    ("a variable of an instance that is not the one of that name", "resolve", "while i < cnt(VARS) && at(VARS, i) != ld(c) { i = i + 1; }", "while i < cnt(VARS) { i = i + 1; }"),
    ("an instance around another that is forgotten", "resolve", "while r != 0 && r != root { r = ld(r + 56); }", "if r != root { r = 0; }"),
    ("an instance of an instance that puts nothing in", "resolve", "while c != 0 && !is_around(ld(c + 8), mark) { c = ld(c + 16); }", "if c != 0 && !is_around(ld(c + 8), mark) { c = 0; }"),
    ("an argument from outside ENABLED", "code", "if POSSIBLE != 0 && b < MARK_AT { OUTSIDE = true; }", ""),
    ("an argument from outside ENABLED, by the evaluator", "eval", "if SEARCHING == 1 && b < MARK_AT { OUTSIDE = true; }", ""),
    ("a rest that forgets where it stood", "code", "        OUTSIDE = ld(k + 56) == 1;\n", ""),
    ("a constant in the place of a variable under a prime", "code", "if PRIMED && marked() && ((f & infer.NAMES) != 0 || resolve.uses_own(n)) { return NONE; }", ""),
    ("the variable that was put in, under a prime", "code", "if PRIMED && ld(n + parse.OWN) != 0 { let v: i64 = own_place(n); if v >= 0 { return variable(v); } }", ""),
    ("fairness that does not know its instance", "live", "        st(about + parse.MARK, ld(n + parse.MARK));\n", ""),
    ("ENABLED that does not know its instance", "resolve", "if x == P_ENABLED { st(item(list, 0) + parse.MARK, ROOT); }", ""),
    ("a name without its instance", "live", "    if ld(n + parse.WRITTEN) != 0 { return ld(n + parse.WRITTEN); }\n", ""),
    ("an operator with arguments opened in an instance", "live", "PUT_IN && (nc(n) == 1 ||", "false && (nc(n) == 1 ||"),
    ("a constant of an instance taken by its value", "live", "is_cached(d) && (!PUT_IN || resolve.is_worked_out(d))", "is_cached(d)"),
    ("a constant of a module that declares nothing", "resolve", "|| parameter_free(ld(d + F_MODULE)) { return true; }", "{ return true; }"),
    ("a constant that uses what an instance puts in", "resolve", "!listed(INSTANTIATED, ld(d + F_MODULE)) && !takes(ld(d + F_BODY), arr(0))", "!listed(INSTANTIATED, ld(d + F_MODULE))"),
    ("a constant of a module that is instantiated", "resolve", "!listed(INSTANTIATED, ld(d + F_MODULE)) && !takes(ld(d + F_BODY), arr(0))", "!takes(ld(d + F_BODY), arr(0))"),
    ("a predicate that an instance makes constant", "live", "PUT_IN && resolve.ANY_OWN && level(n) <= 0 && resolve.uses_own(n)", "false"),
    ("an instance in an instance that puts something in", "resolve", "while r != 0 && ld(r + 64) == 0 { r = ld(r + 56); }", "if r != 0 && ld(r + 64) == 0 { r = 0; }"),
    # names, LET and operators that are passed on
    ("a name from what the search happened to work out", "live", "            return at(SHOWN, m) == 2;\n", "            if !PRINTING { return true_of(l, p, q) == 1; }\n            return at(SHOWN, m) == 2;\n"),
    ("a call in a LET without the names around it", "live", "new_node(parse.N_LET, n, new_node(parse.R_LETREF, n, d, nb(l), 0, nn(l)), one, 0, 1)", "new_node(parse.R_CALL, n, d, nb(l), 0, nn(l))"),
    ("a set that needs no state and seems to", "live", "if level(s) > 0 && !has_a_value(around(s, true, parse.N_MAP)) { return 0; }", "if level(s) > 0 { return 0; }"),
    ("what a condition printed before it failed", "link", "        if aloud { st(saved + 16, mem.out_len()); }\n", ""),
    ("a name of an operator that means another by now", "live", "if (lambda || na(o) == parse.R_LETREF) && is_caught(d, i) { return 0; }", ""),
    ("an operator that is passed on, without its level", "live", "    if x > l { x } else { l }\n", "    l\n"),
    ("an operator that is passed on and looks like a state", "live", "if l < 3 && (is_recursive(n) || !hides(n)) {", "if l < 3 {"),
    ("an operator that is passed on to the specification", "search", "if (l > 1 || live.hides(n)) &&", "if l > 1 &&"),
    # errors in a property, their class, and what comes after them
    ("an error that keeps a property whole", "live", "if link.class_of_error(try_set) == value.E_SPEC { return 0; }", "if false { return 0; }"),
    ("an error that ends the run and keeps a property whole", "live", "if link.class_of_error(try_set) == value.E_SPEC { return 0; }", "if link.class_of_error(try_set) >= 0 { return 0; }"),
    ("what a set printed before it failed", "link", "if class == value.E_SPEC { st(saved + 16, value.SAID_AT); }", ""),
    ("an error that comes a second time", "search", "&& live.comes_again(expanded(), INITIALS)", "&& false"),
    ("a second time that is enough", "live", "if errors == 2 { return true; }", "if errors == 1 { return true; }"),
    ("an error after a finite behaviour", "live", "if again && ENOUGH < 0 {", "if again {"),
    ("an error out of a value that comes a second time", "search", "if code == 75 && !made_here && (", "if code == 75 && ("),
    ("an EXCEPT without effect that forgets where its value was made", "eval", "if k == N_EXCEPT { return is_idle(n) && sourced(na(n), e); }", "if k == N_EXCEPT { return false; }"),
    ("a UNION of which one set counts", "eval", "if !from_set(s, e) { return false; } some = true;", "if from_set(s, e) { return true; }"),
    ("a mapped set whose values come from nowhere", "eval", "let r: bool = sourced(na(n), e); MAPPED = old; return r;", "MAPPED = old; return false;"),
    ("a long value in a message on one line", "value", "    say(a);\n    show_wide(v);\n    say(b);\n", "    say(a);\n    show(v);\n    say(b);\n"),
]]


# What fairness and properties ask about each step, in one function for all entries. --faults apart: plants these. Three more would not
# show, because they change no answer: a question written as for a step (what the evaluator cannot work out then leaves the step at once, and
# the same state asks), the code of a try that is not the last (a later one takes its place, or it asks where its text ends), and a late
# label without a look whether its value is stored (that is an ENABLED, which is never remembered).
APART_FAULTS = [("property: apart: " + what, *rest) for what, *rest in [
    ("an entry outside the constraints", "code", "tape.branch(tape.NE, two(tape.AND, tape.emit(tape.AT, ENTRY_AT, 0, drive.W * 8), int(ctx.OUTSIDE)), int(0), past);", "tape.branch(tape.NE, two(tape.AND, tape.emit(tape.AT, ENTRY_AT, 0, drive.W * 8), int(0)), int(0), past);"),
    ("a source without entries", "code", "tape.branch(tape.GTU, tape.emit(tape.AT, two(tape.ADD, tape.load(tape.B_CTX, ctx.ENDS)", "tape.branch(tape.GEU, tape.emit(tape.AT, two(tape.ADD, tape.load(tape.B_CTX, ctx.ENDS)"),
    ("the words of the first source", "code", "        tape.emit(tape.BUMP, tape.B_STATE, 0, drive.W * 8);\n        tape.jump(ahead);", "        tape.jump(ahead);"),
    ("only the first entry", "code", "ENTRY_AT = tape.emit(tape.ADD, entry, int(0), 0);", "ENTRY_AT = tape.emit(tape.LD, tape.B_CTX, 0, ctx.NEXT);"),
    ("the source that is expanded for the one that is looked up", "drive", "set(ctx.STATE, state(c(ctx.FIRST) + c(ctx.SOURCE)));\n            let r", "set(ctx.STATE, state(c(ctx.FIRST) + c(ctx.AT)));\n            let r"),
    ("sources that are not complete", "drive", "else { first }); set(ctx.CLOSED, open);", "else { first }); set(ctx.CLOSED, open + 1);"),
    ("a drain that asks nothing", "drive", "{ first_bad(c(ctx.OUT), c(ctx.AT)) };", "{ work_out_keys(c(ctx.OUT)) };"),
    ("an answer that nobody takes", "drive", "if asks != 0 { asks } else { work_out_keys(end) }", "work_out_keys(end)"),
    ("the last entry left out", "drive", "set(ctx.KEYED, if first == 0 { end } else { first });", "set(ctx.KEYED, (if first == 0 { end } else { first }) - SIZE);"),
    ("the evaluator at the first entry of all", "drive", "if r != ctx.DONE { first = c(ctx.KEYING); }", "if r != ctx.DONE { first = c(ctx.NEXT); }"),
    ("the state behind a step taken for the source", "code", "if of_step { NXT = ENTRY_ROW; } else { CUR = ENTRY_ROW; }", "if of_step { NXT = ENTRY_ROW; }"),
    ("no question about the state behind a step", "code", "while i < cnt(ASKS_OF_NEXT) && good {", "while i < 0 {"),
    ("no question about the step", "code", "while i < cnt(ASKS_OF_STEP) && good {", "while i < 0 {"),
    ("only the first condition", "drive", "while i < cnt(ASKERS) && c(ctx.NEXT) < (if first == 0 { end } else { first }) {", "while i < 1 && i < cnt(ASKERS) && c(ctx.NEXT) < (if first == 0 { end } else { first }) {"),
    ("the last condition that asks in place of the first entry", "drive", "set(ctx.KEYED, if first == 0 { end } else { first }); set(ctx.CLOSED, open);", "set(ctx.KEYED, end); set(ctx.CLOSED, open);"),
    ("an own variable that a table does not know", "recall", "if ld(n + parse.OWN) != 0 { OWNED = OWNED | (if primed { 6 } else { 2 }); }", ""),
    ("an own variable behind a name under a prime", "recall", "(if primed || @unsafe { code.PRIMED } { 6 } else { 4 })", "0"),
    ("a function about the source whose answer nobody takes", "code", "ask_if(tape.NE, tape.emit(tape.CODE_CALL, 0, 0, code), int(0), Q_APART);", "tape.emit(tape.CODE_CALL, 0, 0, code);"),
    ("one function for all questions about the source", "code", "if at(QUESTIONS_WRITTEN, i) == n { return at(QUESTIONS_WRITTEN, i + 1); } i = i + 2; }", "return at(QUESTIONS_WRITTEN, 1); }"),
    ("a question without a function that nobody asks", "code", "if ld(code) == 0 { ask(Q_APART); return; }", "if ld(code) == 0 { return; }"),
    ("a condition without a function that nobody asks", "code", "        if !good {\n", "        if false {\n"),
    ("proofs of invariants in the room of the step", "code", "        LOOKS = 0; LOOKS_ALLOWED = MOST_PROVING - PROVING;\n        let holds: bool = found_to_hold(list, i);\n        PROVING = PROVING + LOOKS;\n        LOOKS = looks; LOOKS_ALLOWED = allowed; PASSED_SIZE = passed;\n", "        let holds: bool = found_to_hold(list, i);\n"),
    ("a stored condition taken for true", "code", "if x != 0 && ld(x) == RAW { opened(hand_row(R_TRUTH, x, 0)) } else { x }", "if x != 0 && ld(x) == RAW { truth(true) } else { x }"),
    ("an own variable that stands under a prime around it", "recall", "(if primed || @unsafe { code.PRIMED } { 6 } else { 4 })) != 0 && code.may_be_own(); let reads", "(if primed { 6 } else { 4 })) != 0 && code.may_be_own(); let reads"),
    ("copies that are never too long", "code", "if ASKING_OPERATIONS > MOST_ASKING { ASKING_LONG = true; }", ""),
    ("no functions apart without the letter", "code", "if may_be_apart() { APART = true; }\n            else { SHARING", "if false { APART = true; }\n            else { SHARING"),
    ("an ENABLED that is tried again and again", "code", "{ add(LARGE_ENABLED, item(list, 0)); }", "{ }"),
    ("no end to the work for functions apart", "code", "fn room_apart() -> bool { @unsafe { APART_OPERATIONS < MOST_APART } }", "fn room_apart() -> bool { true }"),
    ("the evaluator behind the sources that were expanded ahead", "drive", "                if done && end < hidden { continue; }\n", ""),
    ("a function of an operator that uses itself without a limit on room", "calls", "x64.assemble_if_short();", "x64.assemble();"),
    ("the whole area for functions that can be replaced", "x64", "assemble_before(@unsafe { CODE + FOR_SHORT })", "assemble_before(@unsafe { CODE + SPACE })"),
    ("a label without code that is taken for done", "code", "    tape.start();\n    tape.emit(tape.LEAVE, 0, 0, ctx.ASK);\n    x64.assemble()", "    tape.start();\n    tape.emit(tape.LEAVE, 0, 0, ctx.DONE);\n    x64.assemble()"),
]]
PROPERTY_FAULTS += APART_FAULTS


def property_specs():
    """The specs of test/semantics with a property, with ENABLED, with an instance's own variables, with a large set of initial states or
    with entries outside, and those of test/engine/apart, which are refused or which TLC answers in another way: there only the two searches must agree."""
    return driver.folders(REPO / "test/engine/apart") + [d for d in driver.folders(REPO / "test/semantics") if d.name.startswith(("enabled_", "init_", "outside_", "own_")) or re.search(r"^\s*PROPERT", (d / "T.cfg").read_text(), re.M)]


# How many states the evaluator expands and how many entries it checks with the questions in functions of their own (the way ica).
# More than here is no wrong answer, but a question that is asked where it need not be.
APART_RULES = {
    "apart_both_states_read": (1, 0), "apart_error_in_first_successor": (1, 0), "apart_error_in_third_successor": (1, 0), "apart_first_of_two_errors": (1, 0),
    "apart_last_of_two_errors": (1, 0), "apart_many_choices": (0, 0), "apart_outside_is_not_asked": (0, 0), "apart_second_condition": (1, 0),
    "apart_step_that_stays_holds": (0, 0), "apart_too_long_before": (0, 0), "own_beside_plain_operator": (0, 0), "label_of_stored_condition": (0, 0),
    # Every state with a successor goes to the evaluator, because the condition has no function.
    "apart_too_large_and_fails": (7, 0), "apart_two_enabled_at_the_end": (1, 0),
}


# What a spec shows of the work that the compiler does, in the way beside it: [number that -stats prints, the least, the most]. A mistake
# there gives no wrong answer, only more work or less code that runs. Each run gives the same numbers, see repeat.py. The bounds leave
# room for changes in the compiler, and a comment says what crosses them.
WORK_RULES = {
    "apart_too_long_before": ("ic", ("asks", 0, 0), ("looks", 1, 90000)),                 # 29 without functions apart, 120,587 when the first try goes on to its end
    "apart_by_itself_and_fails": ("ic", ("asks", 1, 1)),                                 # 12 without functions apart
    "apart_goes_on_behind_an_ask": ("ica", ("asks", 4, 4)),                              # 6 when the evaluator also does a source behind those that were expanded
    "apart_too_much_together": ("ic", ("looks", 1, 4000000)),                            # 9.5 million without an end to the work
    "apart_many_choices": ("icab", ("asks", 219, 219)),                                  # 0 when functions take the room of the others
    "deep_many_calls": ("icb", ("helpers", 6, 6)),                                       # 0 when an operator that uses itself has a function all the same
    "enabled_too_large": ("ic", ("asks", 0, 0), ("looks", 1, 600000)),                   # 807,570 when it is tried again
    "invariant_large_for_each_entry": ("ic", ("asks", 0, 0)),                            # 40 when looking whether it holds counts against the step
}
NUMBERS = {"asks": rb"^Engine: (\d+) states expanded", "looks": rb"(\d+) looks", "operations": rb"; (\d+) operations", "bytes": rb"(\d+) bytes", "helpers": rb"(\d+) helper calls,"}


def work(program, more=""):
    """The rules of WORK_RULES that do not hold, as lines."""
    wrong = []
    for name, (way, *bounds) in WORK_RULES.items():
        _, text = driver.run(Path(program).resolve(), REPO / "test/semantics" / name, [f"-engine={way}{more}", "-stats"], 20)
        for number, least, most in bounds:
            m = re.search(NUMBERS[number], text, re.M)
            if not m or not least <= int(m[1]) <= most:
                wrong.append(f"{name}: {m and int(m[1])} {number}, not {least} to {most}")
    return wrong


def property_noticed(program, more=""):
    """What finds a fault in a program, or None. more goes behind each way, for a program that holds several faults."""
    old = REPO / "bin/blood-tla"
    if wrong := compiled.rules(program, way="ic" + more):
        return f"{len(wrong)} rules, the first {wrong[0]}"
    if wrong := compiled.rules(program, APART_RULES, "ica" + more):
        return f"{len(wrong)} rules for questions apart, the first {wrong[0]}"
    if wrong := work(program, more):
        return f"{len(wrong)} rules for the work, the first {wrong[0]}"
    for way in ("ic", "ictp", "f1tp", "ica", "icat", "1ica", "icab"):
        if different := driver.compare(program, property_specs(), [way + more], 1, 10, old, first=True)[0]:
            return " ".join(different[0])
    with tempfile.TemporaryDirectory() as folder:
        compiled.write(folder, 1, 150, True, program=old)
        different = driver.compare(program, driver.folders(folder), ["ic" + more], 1, 10, old, first=True)[0]
    if different:
        return "random specs, " + " ".join(different[0])
    for seed in LIVENESS_SEEDS:
        if out := liveness.check(str(program), ["ic" + more, "icg" + more], seed, LIVENESS)[1]:
            return f"liveness.py, seed {seed}: {out[0]}"
    return None


LIVENESS = tempfile.mkdtemp(prefix="liveness-")     # the specs of liveness.py with TLC's answers, which are the same for each fault
atexit.register(shutil.rmtree, LIVENESS, ignore_errors=True)
LIVENESS_SEEDS = range(1, 121)


def build(folder, out, program=("test/engine/engine.blood",)):
    p = subprocess.run(["bash", "build.sh", str(out), *program], cwd=folder, capture_output=True, text=True)
    return p.returncode == 0, p.stdout + p.stderr


def checks(programs, parts):
    each = -(-programs // parts)
    yield from ((name, [name]) for name in ("operations", "sharing", "calls", "leaving", "closed", "output", "full"))
    yield from (("programs", ["programs", str(1 + i * each), str(each)]) for i in range(parts))
    yield from (("shapes", ["shapes", str(1 + i * 5000), "5000"]) for i in range(2))
    yield from (("lookups", ["lookups", str(1 + i * 192), "192"]) for i in range(2))


def expected_output():
    return "before\n" + "".join(f"line {i}\n" for i in range(20001)) + "after\n"


def run(program, args):
    """Returns whether the check holds, and its line."""
    # The full table must be refused before memory for a larger one is asked for, so memory has no limit there.
    limit = "" if args[0] == "full" else "ulimit -v 8000000; "
    try:
        p = subprocess.run(["bash", "-c", limit + 'exec "$0" "$@"', str(program), *args], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False, "no end after 120 s"
    if args[0] == "output":
        same = p.returncode == 0 and p.stdout == expected_output()
        return same, "a search started again three times, each line seen once" if same else "the output is not that of one search"
    if args[0] == "full":
        same = p.returncode == 1 and p.stdout == "the largest table has 2^32 slots\nroom for the last state\nError: out of memory.\n"
        return same, "tables grow up to 2^32 slots and no further" if same else f"ended with {p.returncode}: {p.stdout[-200:]}"
    return p.returncode == 0, p.stdout.strip()[-300:] or f"ended with {p.returncode}"


def found(program):
    """Compares what is found for each spec of test/engine/infer. Returns whether all of it is right, and a line."""
    folder = REPO / "test/engine/infer"
    names = sorted(f.stem for f in folder.glob("*.tla"))
    for name in names:
        def answer(*flags):
            p = subprocess.run(["bash", "-c", 'ulimit -v 8000000; exec "$0" "$@"', str(program), *flags, "-config", f"{name}.cfg", f"{name}.tla"],
                               cwd=folder, capture_output=True, text=True, timeout=10)
            return p.returncode, p.stdout
        try:
            printed = answer("-shapes", "print")[1]
            if "\n100 rounds, " in printed:
                return False, f"{name}: the search for shapes ran into its limit"
            shapes = "".join(l for l in printed.splitlines(True) if not re.match(r"Parsing |\d+ rounds, ", l))
            states = re.sub(r"^SHAPES: .* words, ", "", "".join(l for l in answer("-shapes", "check")[1].splitlines(True) if l.startswith("SHAPES")))
            if shapes + states != (folder / f"{name}.txt").read_text():
                new = [l for l in (shapes + states).splitlines() if l not in (folder / f"{name}.txt").read_text().splitlines()]
                return False, f"{name}: {new[0] if new else 'a line is missing'}"
            if answer("-engine=off") != answer("-shapes", "find"):
                return False, f"{name}: other output than without the search for shapes"
        except subprocess.TimeoutExpired:
            return False, f"{name}: no end after 10 s"
    return bool(names), f"the shapes of {len(names)} specs"


def ahead(program):
    """Runs the specs whose constants have an effect with and without working them out ahead. Returns whether nothing differs."""
    folders = [d for d in driver.folders(REPO / "test/semantics") if d.name.startswith("ahead_")] + driver.folders(REPO / "test/engine/ahead")
    different, sums = driver.compare(program, folders, ["i", "f", "fi"], 2, 20)
    for d in folders:
        want, got = driver.run(program, d, (), 20), driver.run(program, d, ("-shapes", "find"), 20)
        if want != got or want[0] is None:
            different.append((d.name, "-shapes find", f"exit {got[0]} and {want[0]}, output {len(got[1])} and {len(want[1])} bytes"))
    line = f"{len(folders)} specs whose constants print, fail or meet new strings"
    return bool(folders) and not different, " ".join(different[0]) if different else line


def drive(ways):
    """Runs driver.py in some of its ways. Returns whether nothing differs, and its line."""
    different, sums = driver.compare(REPO / "bin/blood-tla", driver.folders(REPO / "test/semantics"), ways, 1)
    line = f"{', '.join('-engine=' + w for w in ways)} and -compare: {sums['runs']} runs, {sums['compared successors']} successors compared"
    if different:
        line = f"{len(different)} differences, the first in {' '.join(different[0])}"
    return not different and sums["compared successors"] > 0, line, sums


def with_properties(folder, seed, count, program=None):
    compiled.write(folder, seed, count, True, program=program)


def drive_compiled(ways, seed=None, write=compiled.write):
    """The same for compiled code, on 200 random specs from a seed on when there is one."""
    if seed is None:
        return drive(ways)
    with tempfile.TemporaryDirectory() as folder:
        write(folder, seed, 200, program=REPO / "bin/blood-tla")
        if write in (sequences.write, sets.write, recalled.write, keys.write):
            sequences.drop_slow(folder, REPO / "bin/blood-tla")
        different, sums = driver.compare(REPO / "bin/blood-tla", driver.folders(folder), ways, 1, 30)
    line = f"random specs {'with properties ' if write is with_properties else ''}from {seed} on, {', '.join(ways)}: {sums['compared successors']} successors of {sums['expanded states']} states compared"
    if different:
        line = f"{len(different)} differences on random specs, the first in {' '.join(different[0])}"
    return not different and sums["compared successors"] > 0, line, sums


def plant_together(maker, name, text, base, pool):
    """Plants the faults of compiled.py, sequences.py or sets.py that contain a text. Returns a result for each."""
    chosen = [i for i, fault in enumerate(maker.FAULTS) if any(text in part for part in (name, *fault))]
    if not chosen:
        return []
    folder, specs = Path(base) / name, Path(base) / f"{name}_specs"
    for part in ("src", "tools", "modules"):
        shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    if missing := maker.faulty(folder):
        return [(False, line) for line in missing]
    good, log = build(folder, folder / "blood-tla", ())
    if not good:
        return [(False, f"the faults of {name}.py do not build: {log[-200:]}")]
    # A rule that is broken without a fault would say that every fault is noticed.
    if wrong := maker.rules(folder / "blood-tla"):
        return [(False, f"without a fault: {line}") for line in wrong]
    maker.write(specs, 1, 300, program=REPO / "bin/blood-tla")
    sequences.drop_slow(specs, REPO / "bin/blood-tla", 2, 0.5)

    def one(i):
        line = maker.noticed(folder / "blood-tla", REPO / "bin/blood-tla", i, specs)
        return bool(line), f"{maker.FAULTS[i][0]}: {line or 'NOT NOTICED'}"[:200]

    return pool.map(one, chosen)


def plant_properties(text, base, pool):
    """The same for PROPERTY_FAULTS, also in one program."""
    chosen = [i for i, fault in enumerate(PROPERTY_FAULTS) if any(text in part for part in fault)]
    if not chosen:
        return []
    folder = Path(base) / "properties"
    for part in ("src", "tools", "modules"):
        shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    if missing := compiled.faulty(folder, PROPERTY_FAULTS):
        return [(False, line) for line in missing]
    good, log = build(folder, folder / "blood-tla", ())
    if not good:
        return [(False, f"the faults in the properties do not build: {log[-300:]}")]
    if line := property_noticed(folder / "blood-tla"):
        return [(False, f"without a fault: {line}")]

    def one(i):
        line = property_noticed(folder / "blood-tla", f"z{i}")
        return bool(line), f"{PROPERTY_FAULTS[i][0]}: {line or 'NOT NOTICED'}"[:200]

    return pool.map(one, chosen)


def plant_search(text, base, pool):
    """Those of INFER_FAULTS, AHEAD_FAULTS and DRIVER_FAULTS in one program, which has the option -fault for the number of one.
    Returns a result for each, and the faults that are not inside one function and need a program of their own."""
    every = INFER_FAULTS + AHEAD_FAULTS + DRIVER_FAULTS
    if not any(text in part for fault in every for part in fault):
        return [], []
    folder = Path(base) / "search"
    for part in ("src", "tools", "modules"):
        shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    missing = compiled.faulty(folder, every)
    alone = [fault for fault in every if any(line.startswith(fault[0] + ": ") for line in missing)]
    source, option = folder / "src/options.blood", '            else if same(a, "-stats")'
    whole = source.read_text()
    assert whole.count(option) == 1
    source.write_text(whole.replace(option, """            else if same(a, "-fault") {
                let v: &str = next("a fault number is missing.");
                let p: i64 = keep(v);
                let mut j: i64 = 0;
                @unsafe { mem.FAULT = 0; while j < str_len(v) { mem.FAULT = mem.FAULT * 10 + ldb(p + j) - 48; j = j + 1; } }
            }
""" + option))
    good, log = build(folder, folder / "blood-tla", ())
    if not good:
        return [(False, f"the faults in the search do not build: {log[-300:]}")], []

    def one(i):
        program = folder / f"fault{i}"
        program.write_text(f'#!/bin/sh\nexec {folder}/blood-tla -fault {i} "$@"\n')
        program.chmod(0o755)
        return noticed_in_search(program, every[i])

    chosen = [i for i, fault in enumerate(every) if fault not in alone and any(text in part for part in fault)]
    return pool.map(one, chosen), [fault for fault in alone if any(text in part for part in fault)]


def plant_parts(text, base, pool, programs):
    """The same for FAULTS in the test program, which takes the number of a fault as its fourth argument."""
    every = [(old.strip()[:50], module, old, new) for module, old, new in FAULTS]
    chosen = [i for i, fault in enumerate(FAULTS) if any(text in part for part in fault)]
    if not chosen:
        return [], []
    folder = Path(base) / "parts"
    for part in ("src", "test/engine", "tools", "modules"):
        shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    missing = compiled.faulty(folder, every)
    alone = [i for i in chosen if any(line.startswith(every[i][0] + ": ") for line in missing)]
    source, count = folder / "test/engine/engine.blood", "    let count: i64 = argument(3, 1000);\n"
    whole = source.read_text()
    assert whole.count(count) == 1
    source.write_text(whole.replace(count, count + "    @unsafe { mem.FAULT = argument(4, -1); }\n"))
    good, log = build(folder, folder / "engine")
    if not good:
        return [(False, f"the faults in the parts do not build: {log[-300:]}")], []
    for name, args in checks(programs, 1):
        if not (told := run(folder / "engine", args))[0]:
            return [(False, f"without a fault: {name}: {told[1]}")], []

    def one(i):
        program = folder / f"fault{i}"
        program.write_text(f'#!/bin/sh\nexec {folder}/engine "$1" "${{2:-1}}" "${{3:-1000}}" {i}\n')
        program.chmod(0o755)
        return noticed_in_part(program, FAULTS[i], programs)

    return pool.map(one, [i for i in chosen if i not in alone]), [FAULTS[i] for i in alone]


def noticed_in_part(program, fault, programs):
    """Whether a check of the test program notices this fault, and a line."""
    name, old, _ = fault
    for check, args in checks(programs, 1):
        holds, line = run(program, args)
        if not holds:
            return True, f"{name}: {check} notices {old.strip()[:50]!r}: {(line.splitlines() or [''])[-1][:80]}"
    return False, f"{name}: NOT NOTICED: {old.strip()[:80]}"


def outdated():
    """The planted faults whose text is not in the sources exactly once, as lines. Such a fault is not planted at all, so
    nobody would see that no check looks for it any more."""
    wrong = []
    groups = {"parts": FAULTS, "shapes": INFER_FAULTS, "ahead": AHEAD_FAULTS, "driver": DRIVER_FAULTS, "properties": PROPERTY_FAULTS, "compiled": [(f[0], "code", *f[1:]) for f in compiled.FAULTS],
              "sequences": [(f[0], "seqs", *f[1:]) if len(f) == 3 else f for f in sequences.FAULTS], "sets": sets.FAULTS, "recalled": recalled.FAULTS, "keys": keys.FAULTS}
    for group, faults in groups.items():
        for fault in faults:
            what, module, old = fault[:3] if len(fault) == 4 else (fault[1].strip()[:50], *fault[:2])
            if (times := (REPO / f"src/{module}.blood").read_text().count(old)) != 1:
                wrong.append(f"{group}, {what}: its text is in {module}.blood {times} times")
    return wrong, sum(map(len, groups.values()))


def noticed_in_search(program, fault):
    """Whether the checks notice this fault of the search in a program that has it, and a line."""
    what = fault[0]
    if fault in INFER_FAULTS + AHEAD_FAULTS:
        right, line = found(program) if fault in INFER_FAULTS else ahead(program)
        return not right, f"{what}: NOT NOTICED" if right else f"{what}: {line[:110]}"
    for way in ("ftp", "", "f1htpnrs", "f"):
        different, _ = driver.compare(program, driver.folders(REPO / "test/semantics"), [way], 1, 10, REPO / "bin/blood-tla", first=True)
        if different:
            return True, f"{what}: {' '.join(different[0])[:150]}"
    return False, f"{what}: NOT NOTICED"


def plant(number, fault, base, programs):
    what, name, old, new = fault if len(fault) == 4 else (None, *fault)
    folder = Path(base) / f"fault{number}"
    for part in ("src", "test/engine", "tools", "modules"):
        shutil.copytree(REPO / part, folder / part)
    shutil.copy(REPO / "build.sh", folder)
    source = folder / "src" / f"{name}.blood"
    text = source.read_text()
    if text.count(old) != 1:
        return False, f"{name}: the text to change is there {text.count(old)} times: {old[:60]}"
    source.write_text(text.replace(old, new))
    if what:
        good, log = build(folder, folder / "blood-tla", ())
        if not good:
            return False, f"{what}: does not build: {log[-200:]}"
        return noticed_in_search(folder / "blood-tla", fault)
    good, log = build(folder, folder / "engine")
    if not good:
        return False, f"{name}: does not build: {log[-200:]}"
    return noticed_in_part(folder / "engine", fault, programs)


def shown(results):
    """Prints each result as soon as it is there."""
    kept = []
    for ok, line in results:
        print("ok  " if ok else "FAIL", line, flush=True)
        kept.append(ok)
    return kept


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--programs", type=int, default=20000, help="how many random programs")
    p.add_argument("--jobs", type=int, default=os.cpu_count() // 2 or 1)
    p.add_argument("--faults", nargs="?", const="", help="plant faults: all of them, or those whose text contains this")
    p.add_argument("--temporary", help="folder for the copies with faults; each takes 5 MB")
    args = p.parse_args()
    os.environ.setdefault("BLOOD", str(next((REPO / ".cache").glob("blood-*"), REPO / ".cache/blood")))
    with ThreadPoolExecutor(args.jobs) as pool:
        builds = list(pool.map(lambda b: build(REPO, *b), [("bin/engine",), ("bin/blood-tla", ())]))
        for good, log in builds:
            if not good:
                sys.exit("a program does not build:\n" + log)
        if args.faults is not None:
            with tempfile.TemporaryDirectory(dir=args.temporary) as base:
                together, alone = plant_search(args.faults, base, pool)
                results = shown(together)
                together, more = plant_parts(args.faults, base, pool, 4000)
                results += shown(together)
                results += shown(pool.map(lambda f: plant(f[0], f[1], base, 4000), enumerate(alone + more)))
                results += shown(plant_together(compiled, "compiled", args.faults, base, pool))
                results += shown(plant_together(sequences, "sequences", args.faults, base, pool))
                results += shown(plant_together(sets, "sets", args.faults, base, pool))
                results += shown(plant_together(recalled, "recalled", args.faults, base, pool))
                results += shown(plant_together(keys, "keys", args.faults, base, pool))
                results += shown(plant_properties(args.faults, base, pool))
        else:
            wrong, number = outdated()
            results = shown([(False, f"faults     {line}") for line in wrong] or [(True, f"faults     each of the {number} that --faults plants still has its text in the sources")])
            todo = list(checks(args.programs, max(1, args.jobs - 4)))
            shapes_found = pool.submit(found, REPO / "bin/blood-tla")
            worked_ahead = pool.submit(ahead, REPO / "bin/blood-tla")
            driven = [pool.submit(drive, [way]) for way in driver.WAYS]
            apart = pool.submit(driver.compare, REPO / "bin/blood-tla", driver.folders(REPO / "test/engine/apart"), ["", "f1tp", "ic", "ictp", "iqc"], 1)
            compared = [pool.submit(drive_compiled, [way]) for way in compiled.WAYS]
            compared += [pool.submit(drive_compiled, [compiled.WAYS[i % len(compiled.WAYS)]], 1 + i * 200) for i in range(5)]
            compared += [pool.submit(drive_compiled, [compiled.WAYS[i % len(compiled.WAYS)]], 5001 + i * 200, with_properties) for i in range(5)]
            compared += [pool.submit(drive_compiled, [way], 7001 + i * 200, with_properties) for i, way in enumerate(("ica", "icatp", "1ica", "icab"))]
            compared += [pool.submit(drive_compiled, [way], 1 + i * 200, sequences.write) for i, way in enumerate(sequences.WAYS)]
            compared += [pool.submit(drive_compiled, [way], 1 + i * 200, sets.write) for i, way in enumerate(sets.WAYS)]
            compared += [pool.submit(drive_compiled, [way], 1 + i * 200, recalled.write) for i, way in enumerate(recalled.WAYS)]
            compared += [pool.submit(drive_compiled, [way], 1 + i * 200, keys.write) for i, way in enumerate(keys.WAYS)]
            compared += [pool.submit(drive_compiled, [way]) for way in ("iqc", "icu")]
            results += shown((ok, f"{name:10s} {line}") for (name, _), (ok, line) in zip(todo, pool.map(lambda c: run(REPO / "bin/engine", c[1]), todo)))
            results += shown([(shapes_found.result()[0], f"{'found':10s} {shapes_found.result()[1]}"), (worked_ahead.result()[0], f"{'ahead':10s} {worked_ahead.result()[1]}")])
            sums = sum((d.result()[2] for d in driven), collections.Counter())
            results += shown((d.result()[0], f"{'driver':10s} {d.result()[1]}") for d in driven)
            results += shown([(all(sums[k] for k in driver.CASES), "driver     met " + ", ".join(f"{sums[k]} {k}" for k in driver.CASES))])
            different, _ = apart.result()
            results += shown([(not different, "apart      " + (" ".join(different[0]) if different else "the specs that are refused or that TLC answers in another way"))])
            wrong = compiled.rules(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'compiled':10s} " + (wrong[0] if wrong else f"the rules of order in {len(compiled.RULES)} specs"))])
            wrong, counted = repeat.compare(REPO / "bin/blood-tla", repeat.specs(), max(1, args.jobs - 1))
            results += shown([(not wrong and counted > 0, f"{'repeat':10s} " + (wrong[0] if wrong else f"two runs do the same work in {counted} specs"))])
            wrong = compiled.rules(REPO / "bin/blood-tla", APART_RULES, "ica")
            results += shown([(not wrong, f"{'apart':10s} " + (wrong[0] if wrong else f"the number of asks in {len(APART_RULES)} specs"))])
            wrong = work(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'work':10s} " + (wrong[0] if wrong else f"what the compiler does in {len(WORK_RULES)} specs"))])
            wrong = sequences.rules(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'sequences':10s} " + (wrong[0] if wrong else f"the rules in {len(sequences.RULES)} specs, with sequences packed and held"))])
            wrong = sets.rules(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'sets':10s} " + (wrong[0] if wrong else f"the rules in {len(sets.RULES)} specs"))])
            wrong = recalled.rules(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'recalled':10s} " + (wrong[0] if wrong else f"the rules in {len(recalled.RULES)} specs"))])
            wrong = keys.rules(REPO / "bin/blood-tla")
            results += shown([(not wrong, f"{'keys':10s} " + (wrong[0] if wrong else f"the rules in {len(keys.RULES)} specs"))])
            results += shown((d.result()[0], f"{'compiled':10s} {d.result()[1]}") for d in compared)
    bad = results.count(False)
    print(f"{len(results) - bad} of {len(results)} hold")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
