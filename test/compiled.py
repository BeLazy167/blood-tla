#!/usr/bin/env python3
"""Compare compiled actions and invariants with the evaluator on random specs that take many steps.

    python3 test/compiled.py bin/blood-tla [--count 1000] [--seed 1] [--ways ic,ictp] [--jobs 6] [--keep FOLDER]
    python3 test/compiled.py bin/blood-tla --properties [--count 1000] ...
    python3 test/compiled.py bin/blood-tla --keys [--count 1000] ...
    python3 test/compiled.py bin/blood-tla --rules

The specs of FuzzTLA mostly end in their first state. These have a few hundred states each and use what code.blood
compiles: numbers, booleans, strings, model values, sets, functions, records, tuples, quantifiers, IF, CASE, LET, operators
with parameters, EXCEPT, UNCHANGED, constraints and invariants. A few operations in each hundred are ones on which TLC
fails, such as a comparison of a number with a string. Each spec runs as driver.py runs it, in each way.

--keys gives each spec a VIEW, SYMMETRY or both. The specs name model values, so most of them are not symmetric, and TLC goes
on all the same. semantics.py --cases compares them with TLC.

--rules runs the specs of test/semantics that hold the rules of order, and compares how many states the evaluator
expanded with the number written here. A rule that only holds because the code always asks proves nothing.
"""
import argparse, random, re, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import driver

# By spec: how many states the evaluator expands, and how many entries it checks. Each is a state where TLC reports
# an error, meets an empty function or finds a violation, and in code_range_* also the state that starts the search again.
RULES = {
    "action_constraint_other_variable": (0, 0),
    "action_constraint_unwritten": (0, 1),
    "changed_disjunct_count": (0, 0),
    "code_case_without_guard": (1, 0),
    "code_constraint_fails": (1, 0),
    "code_constraints_in_order": (1, 0),
    "code_constraints_print": (3, 0),
    "code_decided_early": (0, 0),
    "code_empty_domain_of_state": (4, 0),
    "code_empty_function_chosen": (5, 0),
    "code_empty_function_compared": (0, 0),
    "code_empty_function_made": (4, 0),
    "code_empty_sequence_changed": (1, 0),
    "code_error_before_guard": (1, 0),
    "code_error_between_guards": (1, 0),
    "code_functions_compared": (0, 0),
    "code_functions_not_comparable": (1, 0),
    "code_guard_before_error": (0, 0),
    "code_index_always_inside": (0, 1),
    "code_kinds_behind_guard": (0, 0),
    "code_kinds_compared": (1, 0),
    "code_member_order": (0, 0),
    "code_no_boolean": (1, 0),
    "code_no_room_not_taken": (0, 0),
    "code_outside_is_checked": (0, 1),
    "code_primed_guard": (0, 0),
    "code_range_behind_guard": (1, 0),
    "code_range_in_guard": (2, 0),
    "code_rest_is_one_condition": (0, 0),
    "code_side_not_taken": (0, 0),
    "code_state_constraint_first": (0, 0),
    "code_unset_not_taken": (0, 0),
    "code_unused_name": (0, 0),
    "code_unused_part": (1, 0),
    "code_unwritten_part_is_kept": (0, 1),
    "code_witness_first": (0, 0),
    "code_case_as_action": (1, 0),
    "code_field_behind_guard": (0, 0),
    "code_field_missing": (1, 0),
    "code_kinds_of_a_list": (1, 0),
    "code_member_does_not_fit": (0, 0),
    "code_range_one_side": (1, 0),
    "code_sets_of_two_lists": (0, 0),
    "code_unchanged_after_value": (0, 0),
    "code_all_in_invariant_each": (0, 1),
    "code_both_sides_no_boolean": (1, 0),
    "code_call_of_call_with_disjunction": (0, 0),
    "code_call_with_disjunction": (0, 0),
    "code_call_with_exists": (0, 0),
    "code_constant_in_action": (0, 0),
    "code_division_of_all_numbers": (2, 0),
    "code_either_no_boolean": (1, 0),
    "code_equivalent_no_boolean": (1, 0),
    "code_function_of_two_arguments": (1, 0),
    "code_function_of_two_arguments_guarded": (0, 0),
    "code_held_differ_in_call": (0, 1),
    "code_held_equal_in_choice": (0, 1),
    "code_held_equal_in_constraint": (0, 0),
    "code_held_equal_in_invariant": (0, 1),
    "code_held_equal_in_step": (0, 0),
    "code_implied_call_with_disjunction": (0, 0),
    "code_implied_no_boolean": (1, 0),
    "code_joined_with_other_kind": (1, 0),
    "code_lazy_part_compared": (0, 0),
    "code_lazy_part_in_constraint": (0, 0),
    "code_lazy_part_in_invariant": (1, 1),
    "code_lazy_part_of_tuple": (1, 1),
    "code_member_of_difference": (0, 0),
    "code_member_of_other_kind": (1, 0),
    "code_member_of_other_kind_invariant": (0, 1),
    "code_member_of_other_records": (0, 0),
    "code_member_of_product_no_tuple": (0, 0),
    "code_member_of_product_record": (1, 0),
    "code_member_of_range_of_other_kind": (1, 0),
    "code_no_boolean_behind_false": (0, 0),
    "code_no_member_of_other_kind": (1, 0),
    "code_one_side_no_boolean": (1, 0),
    "code_operator_argument_reads": (0, 1),
    "code_operator_argument_reads_in_map": (0, 2),
    "code_order_of_all_in_action": (0, 0),
    "code_range_at_the_lower_end": (1, 0),
    "code_range_of_negative_quotient": (0, 0),
    "code_rest_of_all_numbers": (0, 0),
    "code_set_member_of_other_kind": (1, 0),
    "code_set_moved_to_another_list": (0, 0),
    "code_set_of_two_words": (0, 0),
    "code_size_of_large_set": (0, 0),
    "code_subset_of_other_kind": (1, 0),
    "code_sum_near_the_end": (0, 0),
    "code_table_of_all_numbers": (0, 0),
    "code_table_of_two_operands": (0, 0),
    "code_tuple_changed_at_model_value": (1, 0),
    "code_two_values_for_one_part": (0, 0),
    "code_equivalent_numbers": (1, 0),
    "code_long_sequence_in_constraint": (0, 0),
    "code_long_sequence_in_invariant": (0, 1),
    "code_long_sequence_in_map": (0, 2),
    "outside_size_of_number": (0, 1),
    "deadlock_before_violation": (0, 0),
    "guard_overflows": (1, 0),
    "init_predicate_after_assign": (0, 0),
    "invariant_reads_index": (0, 1),
    "negative_modulus": (1, 0),
    "order_error_first": (1, 0),
    "power_zero_zero": (1, 0),
    "print_in_invariant": (0, 3),
    "unchanged_outside_prints": (0, 2),
    "unreached_error": (0, 0),
    "unused_field_error": (1, 0),
    "violation_before_error": (1, 1),
    "enabled_choice_and_guard": (0, 0),
    "enabled_in_action": (0, 0),
    "enabled_in_constraint": (0, 0),
    "enabled_unset_variable": (0, 0),
    "enabled_error": (0, 1),
    "live_eventually_enabled": (0, 0),
    "live_error_in_eventually": (1, 0),
    "live_error_in_infinitely": (1, 0),
    "live_error_in_fair_guard": (1, 0),
    "live_error_in_fair_step": (1, 0),
    "live_error_initial": (1, 0),
    "live_error_only_outside": (0, 0),
    "live_fair_for_all": (0, 0),
    "live_fair_part_of_state": (0, 0),
    "live_fair_sometimes_enabled": (0, 0),
    "live_grid_true": (0, 0),
    "live_self_step_and_exit": (0, 0),
    "live_sets": (0, 0),
    "step_true": (0, 0),
    "step_stays_is_allowed": (0, 0),
    "step_error_on_step_that_stays": (0, 1),
    "step_prints": (0, 5),
    "start_true": (0, 0),
    "init_filter_of_records": (0, 0),
    "init_functions": (0, 1),
    "init_two_large_sets": (0, 1),
    "code_dead_copy_div_zero": (1, 0),
    "code_dead_copy_error": (1, 0),
    "code_dead_copy_error_absent": (0, 0),
    "code_dead_copy_print": (2, 0),
    "code_dead_property_error": (1, 1),
    "code_dead_property_print": (0, 1),
    "code_dead_quantifier_error": (0, 1),
    "code_dead_quantifier_print": (0, 2),
    "code_straight_short_circuit": (0, 0),
    "code_closed_fast_overflow": (1, 0),
    "code_closed_cache_arg": (0, 0),
    "code_recursive_known_arg": (0, 0),
}
# The ways of driver.py with compiled code: alone, one source at a time, with planted asks, and with all of it at once
WAYS = ["ic", "1ic", "icp", "ictp", "rcp", "icn", "c"]
SAID = re.compile(rb"^Engine: (\d+) states expanded by the evaluator, (\d+) entries checked by it", re.M)

# Faults in the compiler: what, the text that is changed, the text it becomes. engine.py --faults plants them.
FAULTS = [
    ("a missing guard", "        unless_member(s, j, @unsafe { NO });\n", ""),
    ("two choices swapped", "step(item(nb(n), i), e, k); end_way(w);", "step(item(nb(n), nn(n) - 1 - i), e, k); end_way(w);"),
    ("< for <=", "if p == resolve.P_LT { tape.LT } else { tape.LE })", "tape.LT)"),
    ("a write that wipes out the one before it", "st(MADE + w, if ld(MADE + w) == 0 { y } else { two(tape.OR, ld(MADE + w), y) });", "st(MADE + w, y);"),
    ("a known value that is not written", "while i < WIDTH { st(FIXED + i * 8, ld(FIXED + i * 8) | ld(ENCODED + i * 8)); i = i + 1; }", ""),
    ("an empty function that is chosen", "        if hides_empty(v, p) { return ask(Q_EMPTY); }\n", ""),
    ("a number that is not tested before it is written", "        ask_unless(within(n, b_of(t), c_of(t)));\n", ""),
    ("a member that is not tested before it is written", "        if @unsafe { MAY_MISS } { ask_if(tape.GEU, p, int(size(b_of(t))), Q_FIT); }\n", ""),
    ("a known value that is not tested before it is written", "if shape.encode(s, p, ENCODED) != 0 { ask(Q_FIT); return; }", "shape.encode(s, p, ENCODED);"),
    ("a flag not set", "if (f & bit) == 0 && LIVE && concerned(", "if i > 0 && (f & bit) == 0 && LIVE && concerned("),
    ("a type that is not tested", "    go_member(d, known(test_word(list, i, 2)), false, l);\n", ""),
    ("an invariant that is not tested", "if test_word(list, i, 0) == 0 { go_true(test_word(list, i, 1), test_word(list, i, 2), false, l); return; }", "if test_word(list, i, 0) == 0 { return; }"),
    ("a state constraint ignored", "if concerned(LIMITS, i, written) { go_test(LIMITS, i, outside); }", ""),
    ("an action constraint ignored", "go_true(at(search.ACTION_CONSTRAINTS, i), 0, false, outside);", ""),
    ("a step outside that is stored", "int(flags_outside | ctx.OUTSIDE |", "int(flags_outside |"),
    ("a test that waits until after an ask", "        flush();\n        // What follows only knows", "        // What follows only knows"),
    ("a number that leaves 32 bits", "if low < LOWEST || high > HIGHEST { ask_if(", "if low < LOWEST && high > HIGHEST { ask_if("),
    ("an argument outside the domain", "    if @unsafe { MAY_MISS } { ask_if(tape.GEU, at, int(c_of(f)), Q_DOMAIN); }\n", ""),
    ("a field that some records lack", "        ask_if(tape.NE, by_table(a_of(d), flags, n), int(0), Q_DOMAIN);\n", ""),
    ("a divisor that is not tested", "    if good < n { ask_if(tape.NE,", "    if good < 0 { ask_if(tape.NE,"),
    ("a variable without a value", "if ld(NXT + i * 8) == 0 { ask(Q_UNSET); return; }", "if ld(NXT + i * 8) == 0 { return; }"),
    ("a CASE without a true guard", "if nc(n) != 0 { step(nc(n), e, k); } else { ask(Q_CASE); }", "if nc(n) != 0 { step(nc(n), e, k); }"),
    ("a condition that is no boolean", "if a_of(d) != TRUE && a_of(d) != FALSE { ask(Q_BOOLEAN); return; }", ""),
    ("kinds that TLC cannot compare", "if lazy(a_of(y)) || !fits_in(a_of(y), b_of(x)) { return ask(Q_KINDS); }", ""),
    ("a rest that makes a state twice", "if FILLED == search.VARS && POSSIBLE == 0 {", "if FILLED < 0 {"),
    ("a choice that looks at both sides", "fn unchanged_since(m: i64) -> bool { @unsafe { LIVE && WAITING_COUNT == 0 && EFFECTS == ld(m + 16) } }", "fn unchanged_since(m: i64) -> bool { @unsafe { LIVE && WAITING_COUNT == 0 && m != 0 } }"),
    ("a comparison left out for a second value", "else { go_equals(ld(NXT + v * 8), now, false, NO); go_on(k); }", "else { go_on(k); }"),
    ("an empty function that is written", " || hides_empty(v, p)", ""),
    ("EXCEPT on an empty function", "return if numbers_only(x) { f } else { ask(Q_EMPTY) };", "return f;"),
    ("an index that is not known and leaves no trace", "while i < n { let w: i64 = shape.word(s) * 8; st(WAS_READ + w, ld(WAS_READ + w) | leaf_mask(b_of(part(f, i)), 0)); i = i + 1; }", ""),
    ("an invariant that prints and is skipped", "if TEXT_EFFECT { always = 1; }", ""),
    ("a test taken for one that always holds", "        let holds: bool = LIVE && !tape.led(no) && QUESTIONS == asked;\n        undo(m);\n        holds", "        let holds: bool = LIVE && QUESTIONS == asked;\n        undo(m);\n        holds"),
    ("a step taken for one that changes nothing", "            if c != 0 || INITIALLY { same = false; }\n", "            if INITIALLY { same = false; }\n"),
    ("members that a list lacks", "        if @unsafe { MISSED } != 0 { d = @unsafe { MISSED }; }\n", ""),
    ("a name remembered for another successor", "if d != 0 && !PRIMED && !READ_NEXT && WAITING_COUNT == 0 {", "if d != 0 && !PRIMED && WAITING_COUNT == 0 {"),
    ("a quotient of a number below 0", "let below: i64 = if low < 0 {", "let below: i64 = if low < LOWEST {"),
    ("an initial state that is not tested", " || @unsafe { INITIALLY } { return true; }", " { return true; }"),
    ("a value taken for all there is after an ask", "QUESTIONS = QUESTIONS + 1; CUT_OFF = true;\n        tape.branch(", "QUESTIONS = QUESTIONS + 1;\n        tape.branch("),
    ("a known value with a lazy part that is not opened", "        let f: i64 = opened(d);\n        if f == 0 || !is_function(f) { ask(Q_KINDS); return; }\n", "        let f: i64 = if ld(d) == KNOWN && lazy(a_of(d)) { 0 } else { opened(d) };\n        if f == 0 { return; }\n"),
    ("a side that is no boolean", "    if !is_boolean(a) || !is_boolean(b) { return 0; }\n", "    if !is_boolean(a) || !is_known(a) && !is_boolean(b) { return 0; }\n"),
    ("a list of one condition that is no boolean", "if i == 0 { if is_boolean(d) { d } else { 0 } } else {", "if i == 0 { d } else {"),
    ("a member of another kind", "    if is_known(x) { let v: i64 = worked(resolve.P_IN, a_of(x), s); return if v == NONE { ask(Q_KINDS) } else { known(v) }; }\n", ""),
    ("a table as large as 2^64", "    if ah - al >= MOST_PAIRS || bh - bl >= MOST_PAIRS || ", "    if "),
    ("an argument that makes a state twice", "        return ld(b + 8) != H_LATER || single(ld(b + 16), ld(b + 24), d + 1);\n", "        return true;\n"),
    ("a table with rows of the wrong length", 'let at: i64 = two(tape.ADD, two(tape.MUL, plus(a_of(a), 0 - b_of(a)), int(columns)), plus(a_of(b), 0 - b_of(b)));', 'let at: i64 = two(tape.ADD, two(tape.MUL, plus(a_of(a), 0 - b_of(a)), int(columns + 1)), plus(a_of(b), 0 - b_of(b)));'),
    ("a range of quotients rounded to zero", 'fn rounded(x: i64, b: i64) -> i64 { if x < 0 { -1 - (-1 - x) / b } else { x / b } }', 'fn rounded(x: i64, b: i64) -> i64 { x / b }'),
    ("a large set moved into its first word", 'st(ops + to / 64 * 8, two(tape.OR, ld(ops + to / 64 * 8), y));', 'st(ops, two(tape.OR, ld(ops), y));'),
    ("a member of a large set looked up in its first word", 'while j < c_of(set) { w = tape.pick(tape.test(tape.EQ, two(tape.SHR, at, int(6)), int(j)), part(set, j), w); j = j + 1; }', 'while j < 1 { w = tape.pick(tape.test(tape.EQ, two(tape.SHR, at, int(6)), int(j)), part(set, j), w); j = j + 1; }'),
    ("the first word of a large set taken for all of it", 'while i < c_of(a) {\n        let o: i64 = ld(t + i * 8);', 'while i < 1 {\n        let o: i64 = ld(t + i * 8);'),
    ("the size of the first word of a large set", 'while i < c_of(s) { o = two(tape.ADD, o, tape.one(tape.COUNT, part(s, i))); i = i + 1; }', 'while i < 1 { o = two(tape.ADD, o, tape.one(tape.COUNT, part(s, i))); i = i + 1; }'),
    ("the lower end of 32 bits", 'ask_if(tape.GTU, plus(o, 0 - LOWEST), int(4294967295), Q_RANGE);', 'ask_if(tape.GT, plus(o, 0 - LOWEST), int(4294967295), Q_RANGE);'),
    ("two values that one part should have", 'if (ld(p + 8) & mask & (ld(p + 16) ^ bits)) != 0 { WAITING_COUNT = 0; go(l); return; }', 'if false { WAITING_COUNT = 0; go(l); return; }'),
    ("a difference that is a union", 'go_member(y, known(elem(s, 1)), if k == value.DIFF { !when } else { when }, l);', 'go_member(y, known(elem(s, 1)), when, l);'),
    ("records with other fields", 'while same && i < n { same = elem(b_of(y), i) == elem(s, i); i = i + 1; }', ''),
    ("a product with members that are no tuples", "        same = numbered(y) && n == size(s);", "        same = n == size(s);"),
    ("a product with a record", "        if !numbered(y) && !all_numbers(b_of(y)) { ask(Q_KINDS); return; }\n", ""),
    ("<=> on a value that is no boolean", 'if !is_boolean(a) || !is_boolean(b) { ask(Q_BOOLEAN); return; }', ''),
    ("a tuple changed at a model value", 'if lazy(a_of(x)) || !fits_in(a_of(x), b_of(g)) || kind_of(a_of(x)) == value.MODEL { return ask(Q_KINDS); }', 'if lazy(a_of(x)) || !fits_in(a_of(x), b_of(g)) { return ask(Q_KINDS); }'),
    ("a function of several arguments outside its domain", 'while i < nn(n) { go_member(part(f, i), ld(sets + i * 8), false, no); i = i + 1; }', ''),
    ("an operator that is passed and reads something", 'if b != 0 && ld(b + B_MARK) != DESCRIBED && (ld(b + 8) == H_LATER || ld(b + 8) == H_OPER) && first_time(b) { read_text(ld(b + 16), ld(b + 24)); }', 'if b != 0 && ld(b + B_MARK) != DESCRIBED && ld(b + 8) == H_LATER && first_time(b) { read_text(ld(b + 16), ld(b + 24)); }'),
    ("one member taken for each", 'env = bind_bound(item(nb(n), j), known(elem(p, left % size(p))), env);', 'env = bind_bound(item(nb(n), j), known(elem(p, 0)), env);'),
    ("\\A in an action from its end", '        // Names are bound from the last to the first, as eval.blood does it.\n        let mut left: i64 = m;', '        // Names are bound from the last to the first, as eval.blood does it.\n        let mut left: i64 = each - 1 - m;'),
    ("a test taken for passed where another choice made it", " && tape.passed(at(FACTS, i)) {", " {"),
    ("parts that a restart finds in used memory", "while i < parts { set_part(d, i, 0); i = i + 1; }", ""),
    ("a dead way that drops a new stub", "if l <= from_label || (l != end && tape.placed_at(l) <= i) { return false; }", "if l <= from_label { return false; }"),
    ("a dead way that drops a write", "if l <= from_label || (l != end && tape.placed_at(l) <= i) { return false; }\n                }\n                else { return false; }", "if l <= from_label || (l != end && tape.placed_at(l) <= i) { return false; }\n                }\n                else { }"),
    ("a jump that drops tests for another label", "if WAITING_COUNT > 0 && WAITING_TO == l { WAITING_COUNT = 0; }\n        flush();\n        EFFECTS = EFFECTS + 1;", "if WAITING_COUNT > 0 { WAITING_COUNT = 0; }\n        flush();\n        EFFECTS = EFFECTS + 1;"),
    ("a label that drops tests for another label", "if WAITING_COUNT > 0 && WAITING_TO == l { WAITING_COUNT = 0; }\n        flush();\n        if tape.led(l)", "if WAITING_COUNT > 0 { WAITING_COUNT = 0; }\n        flush();\n        if tape.led(l)"),
    ("a conjunction cut short on true", "if is_known(r) && a_of(r) == value.bool_of(k == N_DISJ) { return r; }", "if is_known(r) && a_of(r) == value.bool_of(k == N_CONJ) { return r; }"),
    ("an implication cut short on true", "if p == resolve.P_IMPLIES && is_known(x) && a_of(x) == FALSE { return truth(true); }", "if p == resolve.P_IMPLIES && is_known(x) && a_of(x) == TRUE { return truth(true); }"),
    ("a fast closed sum that overflows", "if r >= LOWEST && r <= HIGHEST { return value.int(r); }", "return value.int(r);"),
    ("a cached closed value reused for another argument", "let h: i64 = ((n >> 3) * 40503 ^ (def0 >> 3) * 9973 ^ s1 * 131 ^ (v1 >> 2) * 2654435769) >> 4;\n                let p: i64 = FOUND1 + (h & (VALUES - 1)) * 40;\n                if ld(p) != n || ld(p + 8) != def0 || ld(p + 16) != s1 || ld(p + 24) != v1 {", "let h: i64 = ((n >> 3) * 40503 ^ (def0 >> 3) * 9973 ^ s1 * 131) >> 4;\n                let p: i64 = FOUND1 + (h & (VALUES - 1)) * 40;\n                if ld(p) != n || ld(p + 8) != def0 || ld(p + 16) != s1 {"),
    ("a known argument bound to the empty set in a written-out call", "if b != 0 && ld(b + 8) == H_LATER { st(b + 8, H_VALUE); st(b + 16, v); st(b + 24, 0); }", "if b != 0 && ld(b + 8) == H_LATER { st(b + 8, H_VALUE); st(b + 16, EMPTY_SET); st(b + 24, 0); }"),
]

# Values of every kind, for the variables that are held because nothing holds for all of their values
KINDS = [["1", "2", "7"], ['"a"', '"b"'], ["{1}", "{2}", "0..1", "{0, 1}"], ["<<1>>", "<<2>>", "<<>>"], ["[n |-> 1]", "[n |-> 2]"], ["{m1}", "{}", "SUBSET {m1}"]]
LARGE = ["2147483647", "2147483640", "(-2147483647)", "(-2147483640)", "1073741824", "65536"]
NAMES = ['"a"', '"b"', '"c"']
MODELS = ["m1", "m2", "m3"]
# How a variable of each type starts, and a set that holds its values.
VARIABLES = {
    "x": ("int", "0..4"), "y": ("int", "-2..3"), "b": ("bool", "BOOLEAN"), "s": ("name", "Names"), "p": ("proc", "Procs"),
    "S": ("ints", "SUBSET (0..3)"), "Q": ("procs", "SUBSET Procs"), "f": ("procint", "[Procs -> 0..3]"), "g": ("intname", "[0..2 -> Names]"),
    "h": ("procprocs", "[Procs -> SUBSET Procs]"), "r": ("record", "[n : 0..3, t : Names, q : SUBSET Procs]"),
    "h1": ("any", None), "h2": ("any", None), "e": ("mixed", "{m1, m2, 1, 2}"), "rz": ("lazy", "[a : SUBSET (0..3), b : 0..3]"),
    "t": ("lazypair", "(SUBSET (0..3)) \\X (0..3)"), "w": ("large", "Int"), "W": ("wide", "SUBSET (0..70)"), "c": ("fixed", None),
    "u": ("pair", "(0..3) \\X Procs"), "M": ("messages", "SUBSET Messages"), "k": ("nested", "[Procs -> [0..1 -> 0..2]]"),
}


# Sets that hold the first value of a variable but not all that a step can give it
NARROW = {"x": "0..3", "s": '{"a", "b"}', "p": "{m1, m2}", "S": "SUBSET (0..2)", "Q": "SUBSET {m1, m2}", "f": "[Procs -> 0..1]", "g": '[0..2 -> {"b", "a"}]', "r": "[n : 0..2, t : Names, q : SUBSET Procs]",
          "h": "[Procs -> SUBSET {m1, m2}]", "u": "(0..2) \\X {m1, m2}", "k": "[Procs -> [0..1 -> 0..1]]", "rz": "[a : SUBSET (0..3), b : 0..1]", "t": "(SUBSET (0..3)) \\X (0..1)", "e": "{m1, 1}", "W": "SUBSET (0..66)"}


def int_names(variables):
    return [v for v in variables if v in "xy"]


class Maker:
    # sets.py and sequences.py have makers with more of them.
    VARIABLES = VARIABLES

    def __init__(self, seed, with_properties=False, with_keys=False):
        self.r = random.Random(seed)
        self.with_keys = with_keys
        self.with_properties = with_properties
        self.errors = self.r.choice([0, 0, 0, 0.01, 0.03])
        self.odd = self.r.choice([0, 0, 0, 0.02, 0.05, 0.12])     # how often a condition is no boolean
        self.names = 0
        # Two held variables come together, so that they can be compared.
        self.fixed_value = self.r.choice(['"a"', "1", "m1", "{1}", "<<1, 2>>", "TRUE", "0..1"])    # of a variable that never changes
        self.variables = self.r.sample([v for v in self.VARIABLES if v[0] != "h" or v == "h"], self.r.choice([2, 3, 3, 4]))
        if self.r.random() < 0.12 and "W" not in self.variables: self.variables[0] = "W"
        if self.r.random() < 0.25: self.variables = ["h1", "h2", *self.variables[:2]]
        self.scope = [(v, self.VARIABLES[v][0]) for v in self.variables]
        self.primed = set()
        self.operators = []

    def pick(self, *options):
        return self.r.choice(options)()

    def fresh(self):
        self.names += 1
        return f"i{self.names}"

    def names_of(self, t):
        """What stands for a value of a type: variables, bound names, and variables of the next state that have a value."""
        found = [n for n, u in self.scope if u == t]
        return found + [v + "'" for v in sorted(self.primed) if self.VARIABLES[v][0] == t]

    def with_name(self, t, body):
        n = self.fresh()
        self.scope.append((n, t))
        text = body(n)
        self.scope.pop()
        return text

    def settle(self):
        """For a maker that has chosen other variables: h1 and h2 only come together, and errors are rarer, because each ends a search."""
        self.variables = [v for v in self.variables if v not in ("h1", "h2") or {"h1", "h2"} <= set(self.variables)]
        self.errors = self.r.choice([0, 0, 0, 0, self.errors])

    def keep_going(self, config):
        """Leaves out most of the invariants that a step may break soon."""
        return re.sub(r" (Likely|Little|Least)\b", lambda m: m[0] if self.r.random() < 0.4 else "", config)

    # ---- values ----

    def value(self, t, d):
        known = self.names_of(t)
        if known and self.r.random() < (0.75 if d <= 0 else 0.3):
            return self.r.choice(known)
        if self.r.random() < self.errors:
            return self.r.choice(["1", '"a"', "m1", "{}", "<<1, 2>>", "TRUE", "(x0 \\div 0)", "[i \\in Procs |-> 0][1]"]).replace("x0", "1")
        if d > 0 and self.r.random() < 0.12:
            return self.pick(lambda: f"(IF {self.truth(d - 1)} THEN {self.value(t, d - 1)} ELSE {self.value(t, d - 1)})",
                             lambda: f"(CASE {self.truth(d - 1)} -> {self.value(t, d - 1)} [] {self.truth(d - 1)} -> {self.value(t, d - 1)} [] OTHER -> {self.value(t, d - 1)})",
                             lambda: self.let(t, d))
        return getattr(self, t)(d - 1)

    def let(self, t, d):
        u = self.r.choice(["int", "bool", "proc", "ints"])
        x = self.value(u, d - 1)
        return self.with_name(u, lambda n: f"(LET {n} == {x} IN {self.value(t, d - 1)})")

    def int(self, d):
        if d < 0: return self.r.choice(["0", "1", "2", "3", "(-1)"])
        v = lambda t: self.value(t, d)
        return self.pick(lambda: str(self.r.randint(0, 4)), lambda: f"({v('int')} + {v('int')})", lambda: f"({v('int')} - {v('int')})",
                         lambda: f"({v('int')} * {self.r.randint(0, 3)})", lambda: f"({v('int')} % {self.r.randint(1, 5)})", lambda: f"({v('int')} \\div {self.r.randint(1, 3)})",
                         lambda: f"{v('procint')}[{v('proc')}]", lambda: f"{v('record')}.n", lambda: f"{v('pair')}[1]", lambda: f"Cardinality({v('ints')})",
                         lambda: f"Cardinality({v('procs')})", lambda: self.of_two(d), lambda: f"({v('int')} {self.r.choice(['%', '\\div'])} Max(1, {v('int')}))", lambda: f"Max({v('int')}, {v('int')})", lambda: f"{v('nested')}[{v('proc')}][{self.small(d)}]",
                         lambda: f"[j \\in 0..2 |-> {self.with_name('int', lambda n: self.value('int', d - 1).replace(n, 'j'))}][{self.small(d)}]",
                         *[lambda: self.inst_call(d)] * 3)

    def inst_call(self, d):
        """A call into an INSTANCE with a non-plain WITH expression, exercising LET, quantifiers, recursion, and operator arguments."""
        a = self.small(d)
        # One, two and nested parameters, with a WITH that reads a variable or does not. A constant one leaves parts of an
        # operator that can be worked out ahead, although the whole call reads the state.
        inst = self.r.choice(["Inst({})", "Inst({})", "Two({}, {})", "Two({}, {})", "Far({})!Near({})", "Far({})!Near({})"]).format(self.r.choice(["0", "1", self.small(d)]), self.r.choice(["1", "2", self.small(d)]))
        # Half of them have a part that can be worked out ahead beside one that reads the state.
        if self.r.random() < 0.5: return f"{inst}!{self.r.choice(['SubOpen', 'SubWithin'])}(({self.r.choice(int_names(self.variables) or ['1'])} + {a}) % 3)"
        return self.r.choice([
            f"{inst}!SubPlain({a})",
            f"{inst}!SubParam({a})",
            f"{inst}!SubPass({a})",
            f"{inst}!SubRec(2)",
            f"(IF {inst}!SubQuant(0..1) THEN {a} ELSE 0)",
            f"{inst}!SubOpen({a})", f"{inst}!SubWithin({a})",
        ])

    def of_two(self, d):
        """A function of two arguments, applied to them, seldom outside its domain."""
        a, b = self.fresh(), self.fresh()
        self.scope += [(a, "int"), (b, "proc")]
        body = self.value("int", d - 1)
        del self.scope[-2:]
        return f"[{a} \\in 0..1, {b} \\in Procs |-> {body} + {a}][{self.small(d)}, {self.value('proc', d - 1)}]"

    def small(self, d):
        """A number that is 0 or 1, or seldom not."""
        return self.r.choice(["0", "1", f"({self.value('int', d - 1)} % 2)", f"(IF {self.truth(d - 1)} THEN 0 ELSE 1)"])

    def bool(self, d):
        return self.r.choice(["TRUE", "FALSE"]) if d < 0 else f"({self.truth(d)})"

    def name(self, d):
        if d < 0: return self.r.choice(NAMES)
        return self.pick(lambda: self.r.choice(NAMES), lambda: f"{self.value('intname', d)}[{self.small(d)}]", lambda: f"{self.value('record', d)}.t")

    def proc(self, d):
        if d < 0: return self.r.choice(MODELS)
        return self.pick(lambda: self.r.choice(MODELS), lambda: f"{self.value('pair', d)}[2]")

    def ints(self, d):
        if d < 0: return self.r.choice(["{}", "{0, 2}", "0..2", "{1}"])
        v = lambda t: self.value(t, d)
        return self.pick(lambda: f"{{{v('int')}, {v('int')}}}", lambda: f"({v('ints')} \\cup {v('ints')})", lambda: f"({v('ints')} \\cap {v('ints')})",
                         lambda: f"({v('ints')} \\ {v('ints')})", lambda: "0..3", lambda: f"{{{v('int')}}}")

    def procs(self, d):
        if d < 0: return self.r.choice(["{}", "Procs", "{m1}", "{m1, m3}"])
        v = lambda t: self.value(t, d)
        return self.pick(lambda: f"{{{v('proc')}, {v('proc')}}}", lambda: f"({v('procs')} \\cup {{{v('proc')}}})", lambda: f"({v('procs')} \\ {{{v('proc')}}})",
                         lambda: f"({v('procs')} \\cap {v('procs')})", lambda: f"{v('procprocs')}[{v('proc')}]", lambda: f"{v('record')}.q", lambda: f"DOMAIN {v('procint')}")

    def function(self, t, domain, index, inner, d):
        def made():
            return self.with_name(index, lambda n: f"[{n} \\in {domain} |-> {self.value(inner, d - 1)}]")
        if d < 0: return made()
        at = self.value(index, d - 1) if index == "proc" else self.small(d)
        old = self.value(t, d - 1)
        self.scope.append(("@", inner))
        new = self.value(inner, d - 1)
        self.scope.pop()
        return self.pick(made, lambda: f"[{old} EXCEPT ![{at}] = {new}]", lambda: f"[{old} EXCEPT ![{at}] = {new}]")

    def any(self, d): return self.r.choice(self.r.choice(KINDS))
    def mixed(self, d): return self.r.choice(["m1", "m2", "1", "2"])

    def fixed(self, d): return self.fixed_value

    def lazyset(self, d):
        """A set of numbers that TLC does not list, mostly."""
        low = "0" if d < 0 or self.r.random() < 0.6 else self.small(d)
        return self.r.choice([f"{low}..{self.r.randint(0, 3)}", f"{low}..{self.r.randint(0, 3)}", "{0, 1}", "{0}", "{l \\in 0..3 : l # 2}".replace("l ", self.fresh() + " "), "(0..1) \\cup {3}"])

    def lazy(self, d):
        if d >= 0 and self.r.random() < 0.4:
            return self.r.choice([f"[{self.value('lazy', d - 1)} EXCEPT !.a = {self.lazyset(d - 1)}]", f"[{self.value('lazy', d - 1)} EXCEPT !.b = {self.value('int', d - 1)} % 4]"])
        if self.r.random() < 0.5: return f"[a |-> 0..{self.r.randint(0, 3)}, b |-> {self.r.randint(0, 3)}]"
        return f"[a |-> {self.lazyset(d - 1)}, b |-> {self.value('int', d - 1)}]"

    def lazypair(self, d):
        if self.r.random() < self.errors: return f"[{self.value('lazypair', d - 1)} EXCEPT ![m1] = 1]"
        if d >= 0 and self.r.random() < 0.3: return f"[{self.value('lazypair', d - 1)} EXCEPT ![{self.r.choice(['1] = ' + self.lazyset(d - 1), '2] = ' + self.small(d)])}]"
        if self.r.random() < 0.5: return f"<<0..{self.r.randint(0, 3)}, {self.r.randint(0, 3)}>>"
        return f"<<{self.lazyset(d - 1)}, {self.value('int', d - 1)}>>"

    def large(self, d):
        if d < 0: return self.r.choice([*LARGE, "0", "7"])
        v = lambda: self.value("large", d - 1)
        few = lambda: self.r.choice([self.value("int", d - 1), str(self.r.randint(1, 9)), v()])
        return self.pick(lambda: self.r.choice(LARGE), lambda: f"({v()} \\div {few()})", lambda: f"({v()} % {few()})", lambda: f"({v()} \\div 1000)", lambda: f"({v()} - {v()})",
                         lambda: f"({v()} + {few()})", lambda: f"(-{v()})", lambda: f"({v()} % 65536)", lambda: f"(({v()} % 1000) * {few()})")

    def wide(self, d):
        if d < 0: return self.r.choice(["{}", "{3, 66}", "0..70", "{0, 63, 64, 70}", "60..68"])
        v = lambda: self.value("wide", d - 1)
        return self.pick(lambda: f"({v()} \\cup {{{self.r.choice([5, 63, 64, 69])}}})", lambda: f"({v()} \\ {v()})", lambda: f"({v()} \\cap {v()})", lambda: f"({v()} \\cup {v()})",
                         lambda: f"({v()} \\cup {{({self.value('int', d - 1)} % 3) + 63}})")

    def procint(self, d): return self.function("procint", "Procs", "proc", "int", d)
    def intname(self, d): return self.function("intname", "0..2", "int", "name", d)
    def procprocs(self, d): return self.function("procprocs", "Procs", "proc", "procs", d)

    def nested(self, d):
        if d >= 0 and self.r.random() < 0.6: return f"[{self.value('nested', d - 1)} EXCEPT ![{self.value('proc', d - 1)}][{self.small(d)}] = {self.value('int', d - 1)}]"
        return self.with_name("proc", lambda n: f"[{n} \\in Procs |-> [z \\in 0..1 |-> {self.value('int', d - 1)}]]")

    def record(self, d):
        if d >= 0 and self.r.random() < 0.5:
            field, t = self.r.choice([("n", "int"), ("t", "name"), ("q", "procs")])
            return f"[{self.value('record', d - 1)} EXCEPT !.{field} = {self.value(t, d - 1)}]"
        return f"[n |-> {self.value('int', d - 1)}, t |-> {self.value('name', d - 1)}, q |-> {self.value('procs', d - 1)}]"

    def pair(self, d):
        return f"<<{self.value('int', d - 1)}, {self.value('proc', d - 1)}>>"

    def message(self, d):
        return self.pick(lambda: f'[k |-> "vote", from |-> {self.value("proc", d - 1)}]', lambda: '[k |-> "go"]', lambda: '[k |-> "stop"]')

    def messages(self, d):
        if d < 0: return self.r.choice(["{}", '{[k |-> "go"]}'])
        return self.pick(lambda: f"({self.value('messages', d - 1)} \\cup {{{self.message(d)}}})", lambda: f"({self.value('messages', d - 1)} \\ {{{self.message(d)}}})")

    # ---- conditions ----

    def truth(self, d):
        if self.r.random() < self.odd:
            t, op = self.r.choice(["int", "name", "ints", "proc"]), self.r.choice(["/\\", "\\/", "=>"])
            x = self.r.choice(self.names_of(t) or [self.value(t, d - 1)])
            # Beside it a condition that the shapes decide, so that nothing has to be looked at while the code runs.
            n = self.r.choice([x if t == "int" else self.r.choice(self.names_of("int") or ["Cardinality(DOMAIN [i \\in Procs |-> 0])"])])
            decided = self.r.choice([f"{n} {'>' if op[0] == chr(92) else '<'} 99"] * 4 + [f"{n} > 99", "TRUE", "FALSE", self.truth(0)])
            return self.r.choice([x, f"(({decided} {op} {x}) = {self.r.choice(['TRUE', 'FALSE', x])})", f"(({decided} {op} {x}) = {self.r.choice(['TRUE', 'FALSE', '1'])})", f"((/\\ {x}) = {x})", f"(({x} {op} {decided}) = TRUE)"])
        if self.r.random() < self.errors: return self.r.choice(["1 \\in {1, \"a\"}", "{1} \\in {{\"a\"}, {2}}", "[n |-> 1] \\in [m : {1}]", "<<1>> \\in [Procs -> {1}]", '"a" = 1', "1", "{1} = {m1}", '<<1>> = <<"a">>', "CASE FALSE -> TRUE"])
        v = lambda t: self.value(t, d - 1)
        if d <= 0:
            return self.pick(lambda: f"{v('int')} < {self.r.randint(0, 3)}", lambda: v("bool"), lambda: f"{v('proc')} = {self.r.choice(MODELS)}", lambda: f"{v('name')} # {self.r.choice(NAMES)}")
        here = {t for _, t in self.scope}
        if (special := [t for t in ("any", "mixed", "lazy", "lazypair", "large", "wide", "fixed") if t in here]) and self.r.random() < (0.8 if len(self.scope) == 1 else 0.45):
            return self.special(self.r.choice(special), d)
        if self.r.random() < 0.12: return self.called(lambda: self.truth(d - 1))
        if self.r.random() < 0.12:
            n = self.fresh()
            return self.pick(lambda: f"Test(LAMBDA {n} : {n} {self.r.choice(['=', '#', '<'])} {v('int')}, {v('int')})", lambda: f"{v('int')} \\in {self.r.choice(['Nat', 'Int'])} \\ {self.r.choice(['{1}', 'Nat', '{0, 2}'])}",
                             lambda: self.twice(d), lambda: f"{v('intname')} \\in Names \\X Names" if self.r.random() < 0.3 else f"{v('record')} \\in [n : Nat, u : Names, q : SUBSET Procs]")
        t = self.r.choice(["int", "bool", "name", "proc", "ints", "procs", "procint", "intname", "record", "pair", "nested"])
        return self.pick(lambda: f"{v('int')} {self.r.choice(['<', '>', '<=', '>='])} {v('int')}", lambda: f"{v(t)} {self.r.choice(['=', '#'])} {v(t)}",
                         lambda: f"{v('int')} {self.r.choice(['\\in', '\\notin'])} {v('ints')}", lambda: f"{v('proc')} \\in {v('procs')}", lambda: f"{v('procs')} \\subseteq {v('procs')}",
                         lambda: f"{self.message(d - 1)} \\in {v('messages')}", lambda: f"{v('int')} \\in {self.r.choice(['Nat', 'Int', '-1..2'])}",
                         lambda: f"{v('procint')} \\in [Procs -> 0..{self.r.randint(1, 3)}]", lambda: f"{v('record')} \\in [n : Nat, t : Names, q : SUBSET Procs]",
                         lambda: f"{v('pair')} \\in (0..2) \\X Procs", lambda: f"({self.truth(d - 1)} /\\ {self.truth(d - 1)})", lambda: f"({self.truth(d - 1)} \\/ {self.truth(d - 1)})",
                         lambda: f"~({self.truth(d - 1)})", lambda: f"({self.truth(d - 1)} => {self.truth(d - 1)})", lambda: f"({self.truth(d - 1)} <=> {self.truth(d - 1)})",
                         lambda: self.quantified(d, self.r.choice(["\\A", "\\E"]), lambda: self.truth(d - 1)))

    def twice(self, d):
        """Two conditions on one value, which often cannot both hold."""
        t, values = self.r.choice([("int", ["0", "1", "2", "3"]), ("proc", MODELS), ("name", NAMES)])
        x = self.value(t, 0)
        return f"({x} = {self.r.choice(values)} /\\ {self.truth(0)} /\\ {x} = {self.r.choice(values)})"

    def special(self, t, d):
        """A condition on a value of one of the types that are held, lazy, large or wide."""
        v = lambda: self.value(t, d - 1)
        same = lambda: f"{self.r.choice(self.names_of(t))} {self.r.choice(['=', '#'])} {self.r.choice(self.names_of(t)) if t == 'any' else v()}"
        others = ['{"a", "b"}', "{1, 2}", "{m1}", "{{1}, {2}}", "0..3", "Names", "Procs", "{<<1, 2>>}", "SUBSET (0..1)", "BOOLEAN", "Nat"]
        # The set that fits, and seldom one of another kind, on which TLC fails
        fits = {'"a"': 0, "1": 1, "m1": 2, "{1}": 3, "<<1, 2>>": 7, "TRUE": 9, "0..1": 8}[self.fixed_value]
        more = {
            "fixed": [f"c {self.r.choice(['\\in', '\\notin'])} {others[fits] if self.r.random() > max(0.1, self.odd * 3) else self.r.choice(others)}", f"c {self.r.choice(['=', '#'])} {self.fixed_value}",
                      f"{{c}} {self.r.choice(['=', '#'])} {{{self.fixed_value}}}"],
            "any": [f"{self.r.choice(self.names_of(t))} \\in {{{', '.join(self.r.choice(KINDS)[:2])}}}"],
            "mixed": [f"{v()} \\in {{{self.r.choice(['m1, 1', '1, 2', 'm1, m2', 'm1'])}}}", f"{v()} \\in {{m1, {self.value('int', d - 1)}}}", f"{v()} = {self.r.choice(['m1', '1'])}"],
            "lazy": [f"{v()} \\in [a : SUBSET (0..{self.r.randint(0, 3)}), b : {self.r.choice(['{0}', '0..2', 'Nat'])}]", f"{v()}.a \\subseteq {self.lazyset(d - 1)}", f"{v()}.a = {self.lazyset(d - 1)}",
                     f"{v()} \\in [{self.r.choice(['a', 'c'])} : SUBSET (0..3), b : Int]", f"{self.value('int', d - 1)} \\in {v()}.a"],
            "lazypair": [f"{v()} \\in (SUBSET (0..{self.r.randint(0, 3)})) \\X {self.r.choice(['{0}', '0..2', 'Nat'])}", f"{v()}[1] = {self.lazyset(d - 1)}", f"Cardinality({v()}[1]) < 2"],
            "large": [f"{v()} {self.r.choice(['<', '>', '<=', '>='])} {v()}", f"{v()} \\in {self.r.choice(['0..2147483647', '-5..5', 'Nat', '{0, 7}'])}", f"({v()} + {self.value('int', d - 1)}) > 0"],
            "wide": [f"{self.r.choice(['0', '63', '64', '70', self.value('int', d - 1)])} \\in {v()}", f"{v()} \\subseteq {v()}", f"Cardinality({v()}) < {self.r.randint(1, 60)}", f"(({self.value('int', d - 1)} % 4) + 62) \\in {v()}"],
        }
        return same() if self.r.random() < (0.95 if t == "any" else 0.4) else self.r.choice(more[t])

    def called(self, part):
        """Conditions or actions as arguments of operators."""
        return self.pick(lambda: f"Id({part()})", lambda: f"Id({part()} \\/ {part()})", lambda: f"Some({part()}, {part()})", lambda: f"Both({self.truth(0)}, {part()})", lambda: f"Id(Id({part()}))",
                         lambda: (lambda n: f"(LET {n}(o) == o \\/ {self.truth(0)} IN {n}({part()}))")("L" + self.fresh()))

    def about(self, variables, d=2):
        """A condition that reads only these variables."""
        old = self.scope, self.primed
        self.scope, self.primed = [(v, t) for v, t in self.scope if v in variables], set()
        text = self.truth(d)
        self.scope, self.primed = old
        return text

    def quantified(self, d, q, body):
        t, s = self.r.choice([("proc", "Procs"), ("int", "0..2"), ("proc", None), ("int", None), ("name", "Names")])
        s = s or self.value(t + "s", d - 1)
        return self.with_name(t, lambda n: f"({q} {n} \\in {s} : {body()})")

    # ---- actions ----

    def new_value(self, v):
        """A next value that mostly stays in a small set, so that there are few states."""
        t = self.VARIABLES[v][0]
        if t == "fixed": return v
        if t == "any": return self.r.choice(["h1", "h2"]) if self.r.random() < 0.95 else self.any(0)
        if t == "wide" and self.r.random() < 0.6: return f"{v} \\cup {{{self.r.choice([2, 62, 63, 64, 70])}}}"
        x = self.value(t, 2)
        changes = {"int": [f"({v} + {self.r.randint(1, 2)}) % {self.r.randint(3, 5)}"], "bool": [f"~{v}"], "ints": [f"{v} \\cup {{{self.value('int', 1)} % 4}}"],
                   "procs": [f"{v} \\cup {{{self.value('proc', 1)}}}", f"{v} \\ {{{self.value('proc', 1)}}}"],
                   "procint": [f"[{v} EXCEPT ![{self.value('proc', 1)}] = (@ + 1) % {self.r.randint(2, 4)}]"],
                   "procprocs": [f"[{v} EXCEPT ![{self.value('proc', 1)}] = @ \\cup {{{self.value('proc', 1)}}}]"],
                   "nested": [f"[{v} EXCEPT ![{self.value('proc', 1)}][{self.small(1)}] = (@ + 1) % 3]"],
                   "record": [f"[{v} EXCEPT !.n = (@ + 1) % 4]"], "messages": [f"{v} \\cup {{{self.message(1)}}}"]}
        if t in changes and self.r.random() < 0.55: return self.r.choice(changes[t])
        if t == "int" and self.r.random() < 0.9: return f"({x}) % {self.r.randint(2, 5)}"
        return x

    def action(self, d):
        """Gives every variable that has none yet its next value."""
        rest = [v for v in self.variables if v not in self.primed]
        if not rest:
            return self.truth(1)
        if d > 0 and self.r.random() < 0.55:
            old = set(self.primed)
            def branch():
                self.primed = set(old)
                return self.action(d - 1)
            v = self.r.choice(rest)
            def in_order():
                x, more = self.new_value(v), self.r.choice([f"{v}' = {v}'", f"{v}' # {self.value(self.VARIABLES[v][0], 0)}"])
                self.primed = old | {v}
                n = self.fresh()
                return f"((\\A {n} \\in {{1, 2}} : IF {n} = 1 THEN {v}' = {x} ELSE {more}) /\\ {self.action(d - 1)})"
            text = self.pick(in_order, lambda: f"({branch()} \\/ {branch()})", lambda: self.quantified(1, "\\E", branch), lambda: f"(IF {self.truth(1)} THEN {branch()} ELSE {branch()})",
                             lambda: self.called(branch), lambda: f"((\\A {self.fresh()} \\in {{1, 2}} : {self.called(lambda: self.truth(1))}) /\\ {branch()})",
                             lambda: self.r.choice(["[{}]_{}", "<<{}>>_{}"]).format(branch(), f"<<{', '.join(self.variables)}>>") if not old else branch(),
                             lambda: f"({self.truth(2)} /\\ {branch()})", lambda: f"(LET w{d} == {self.value('int', 1)} IN {branch()} /\\ w{d} \\in Int)",
                             lambda: f"(CASE {self.truth(1)} -> {branch()} [] OTHER -> {branch()})")
            self.primed = old
            return text
        old, parts = set(self.primed), []
        self.r.shuffle(rest)
        if self.r.random() < 0.6: parts.append(self.truth(2) if self.r.random() < 0.4 else f"({self.truth(2)} \\/ {self.truth(1)})")
        # Most steps leave both held variables as they are, or the comparison of them would always be made again.
        still = self.r.random() < 0.7
        same = [v for v in rest if (still if v in ("h1", "h2") else self.r.random() < 0.4)]
        for v in rest:
            if v in same: continue
            t = self.VARIABLES[v][0]
            if t in ("int", "proc", "name", "bool") and self.r.random() < 0.2:
                parts.append(f"{v}' \\in {self.VARIABLES[v][1] if t != 'int' else '{' + self.new_value(v) + ', 1}'}")
            else:
                parts.append(f"{v}' = {self.new_value(v)}")
            self.primed.add(v)
            if self.r.random() < 0.15: parts.append(self.truth(1))
        if same: parts.append(f"UNCHANGED <<{', '.join(same)}>>" if len(same) > 1 or self.r.random() < 0.3 else f"UNCHANGED {same[0]}")
        self.primed = old
        return "(" + " /\\ ".join(parts) + ")"

    # ---- properties ----

    def fairness(self, count):
        """Weak or strong fairness of some of the actions, of all steps, or none, and now and then another temporal formula."""
        one = lambda: self.r.choice([f"A{self.r.randrange(count)}({self.r.choice(MODELS)})", f"(\\E q \\in Procs : A{self.r.randrange(count)}(q))"])
        some = self.pick(lambda: ["WF_all(Next)"], lambda: ["WF_all(Next)", f"WF_all({one()})"], lambda: [f"WF_all({one()})"], lambda: [f"WF_{self.r.choice(self.variables)}({one()})"],
                         lambda: [f"\\A o \\in Procs : WF_all(A{self.r.randrange(count)}(o))"], lambda: ["TRUE"],
                         lambda: [f"SF_all({one()})"], lambda: ["WF_all(Next)", f"SF_all({one()})"], lambda: [f"\\A o \\in Procs : SF_all(A{self.r.randrange(count)}(o))"],
                         lambda: [f"SF_{self.r.choice(self.variables)}({one()})", "SF_all(Next)"], lambda: ["WF_all(Next)", f"[]<>({self.truth(1)})"])
        return " /\\ ".join(some)

    def properties(self, lines, count):
        lines.append(f"all == <<{', '.join(self.variables)}>>")
        state = lambda: self.r.choice([self.truth(2), self.truth(1), f"ENABLED A{self.r.randrange(count)}({self.r.choice(MODELS)})", f"ENABLED <<A{self.r.randrange(count)}(m1)>>_{self.r.choice(self.variables)}"])
        eventually = lambda: self.r.choice(["<>", "[]<>"]) + f"({state()})"
        action = lambda: f"A{self.r.randrange(count)}({self.r.choice(MODELS)})"
        def deep(d):
            """A formula in which [] and <> stand inside each other."""
            inner = (lambda: deep(d - 1)) if d > 0 else state
            return self.pick(lambda: f"({state()} ~> {inner()})", lambda: f"[]({state()} => {inner()})", lambda: f"<>({state()} /\\ {inner()})", lambda: f"<>[]({state()})", lambda: f"~({inner()})",
                             lambda: f"[]({state()} \\/ {inner()})", lambda: f"[]<>({inner()})", lambda: f"(\\E o \\in Procs : <>({inner()}))", lambda: f"(IF {state()} THEN {inner()} ELSE <>({state()}))")
        fair = lambda: self.pick(lambda: f"WF_all({action()})", lambda: f"SF_all({action()})", lambda: f"[]<><<{action()}>>_all", lambda: f"<>[][{action()}]_all")
        def step():
            old, self.primed = self.primed, set(self.variables)
            v = self.r.choice(self.variables)
            text = f"[][{self.truth(2)} \\/ {self.truth(1)} \\/ {v}' # {v}]_{self.r.choice(['all', v])}"
            self.primed = old
            return text
        made = []
        for i in range(self.r.randint(1, 3)):
            text = self.pick(step, eventually, eventually, lambda: f"({state()} => {eventually()})", lambda: f"(IF {state()} THEN {eventually()} ELSE {eventually()})",
                             lambda: f"({eventually()} \\/ {eventually()})", lambda: f"\\A o \\in Procs : {eventually()}", lambda: f"({state()} \\/ TRUE) /\\ {step()}",
                             lambda: deep(0), lambda: deep(1), lambda: deep(2), lambda: f"({fair()} => {eventually()})", lambda: f"({fair()} \\/ {deep(0)})", fair, lambda: f"({deep(0)} /\\ {deep(1)})")
            lines.append(f"P{i} == {text}")
            made.append(f"P{i}")
        return made

    # ---- VIEW and SYMMETRY ----

    def keys(self, lines, config):
        """Gives the spec a VIEW, SYMMETRY or both."""
        which = self.r.choice(["view", "view", "symmetry", "symmetry", "symmetry", "both"])
        if which != "view":
            lines.append("Sym == " + self.r.choice(["Permutations(Procs)"] * 5 + ["Permutations({m1, m2})", "Permutations({m2, m3})", "Permutations({m1, m2}) \\cup Permutations({m2, m3})", "{f \\in Permutations(Procs) : f[m1] # m1 \\/ f[m2] = m2}",
                         "{(m1 :> m2 @@ m2 :> m3 @@ m3 :> m1), (m1 :> m1)}", "(IF Cardinality(Procs) > 1 THEN Permutations(Procs) ELSE {})", "Permutations(Procs) \\cup Permutations({m1})"]))
            config.append("SYMMETRY Sym")
        if which != "symmetry":
            some = self.r.sample(self.variables, self.r.randint(1, len(self.variables)))
            types = [t for t in ("int", "bool", "name", "proc", "ints", "procs", "procint", "record", "pair") if self.names_of(t)] or ["int"]
            part = lambda: self.pick(lambda: self.r.choice(some), lambda: self.value(self.r.choice(types), 1))
            lines.append("View == " + self.pick(lambda: f"<<{', '.join(some)}>>", lambda: f"<<{', '.join(some)}>>", lambda: self.r.choice(some), lambda: f"<<{part()}, {part()}>>", lambda: f"[a |-> {part()}, b |-> {part()}]",
                                             lambda: f"(IF {self.truth(1)} THEN {part()} ELSE <<{part()}>>)", lambda: f"<<{self.truth(1)}, {part()}>>", lambda: f"{{{part()}}}"))
            config.append("VIEW View")

    def first(self):
        """The first value of a variable, by type."""
        return {"int": "0", "bool": "FALSE", "name": '"a"', "proc": "m1", "ints": "{0}", "procs": "{}", "procint": "[i \\in Procs |-> 0]", "intname": '[i \\in 0..2 |-> "b"]',
                "procprocs": "[i \\in Procs |-> {}]", "record": '[n |-> 0, t |-> "a", q |-> {m2}]', "pair": "<<0, m1>>", "messages": "{}", "nested": "[i \\in Procs |-> [j \\in 0..1 |-> 0]]",
                "mixed": "m1", "fixed": self.fixed_value, "lazy": "[a |-> {0, 1}, b |-> 0]", "lazypair": "<<0..1, 0>>", "large": "2147483640", "wide": "{1, 64}"}

    def definitions(self):
        """Lines that a maker with more types needs."""
        return []

    def spec(self):
        lines = ["---- MODULE T ----", "EXTENDS Integers, FiniteSets" + (", Sequences" if self.definitions() else "") + (", TLC" if self.with_keys else ""), "CONSTANTS m1, m2, m3", f"VARIABLES {', '.join(self.variables)}",
                 'Procs == {m1, m2, m3}', f"Names == {{{', '.join(NAMES)}}}", "Max(m, n) == IF m < n THEN n ELSE m",
                 "Id(o) == o", "Test(Op(_), o) == Op(o)", "Some(o, l) == o \\/ l", "Both(o, l) == o /\\ l",
                 'Messages == [k : {"vote"}, from : Procs] \\cup [k : {"go", "stop"}]',
                 "---- MODULE Sub ----",
                 "EXTENDS Integers",
                 "VARIABLE sub_w",
                 "SubPlain(sub_a) == LET sub_g == sub_a + sub_w[1] IN (sub_g + sub_w[2]) % 4",
                 "SubParam(sub_a) == LET sub_g(sub_b) == sub_a + sub_b + sub_w[1] IN (sub_g(2) + sub_g(sub_w[2])) % 4",
                 "SubQuant(sub_S) == \\A sub_a \\in sub_S : LET sub_g(sub_b) == sub_a + sub_b + sub_w[1] IN sub_g(1) >= sub_a + sub_w[1]",
                 "SubAp(SubH(_), sub_v) == SubH(sub_v) + sub_w[1]",
                 "SubPass(sub_a) == LET sub_g(sub_b) == sub_a * 10 + sub_b + sub_w[1] IN SubAp(sub_g, 2) % 4",
                 "RECURSIVE SubRec(_)",
                 "SubRec(sub_a) == LET sub_g(sub_b) == sub_a * 10 + sub_b + sub_w[1] IN (IF sub_a = 0 THEN sub_g(1) ELSE sub_g(SubRec(sub_a - 1) % 10)) % 4",
                 "SubOpen(sub_a) == LET sub_g(sub_b) == sub_b + sub_w[1] IN (sub_a + sub_g(1) + sub_g(2)) % 4",
                 "SubWithin(sub_a) == LET sub_g(sub_b) == LET sub_h(sub_c) == sub_b + sub_c + sub_w[2] IN sub_h(1) + sub_h(sub_w[1]) IN IF \\E sub_k \\in 0..2 : sub_g(sub_k) = sub_a THEN sub_g(1) % 4 ELSE sub_a",
                 "====",
                 "---- MODULE Between ----",
                 "EXTENDS Integers",
                 "VARIABLE sub_v",
                 "Near(sub_r) == INSTANCE Sub WITH sub_w <- <<sub_v + sub_r, 1>>",
                 "===="]
        int_var = next((v for v in self.variables if self.VARIABLES[v][0] == "int"), None)
        w_expr = f"<<{int_var} + sub_q, 2>>" if int_var else "<<sub_q + 1, 2>>"
        lines.append(f"Inst(sub_q) == INSTANCE Sub WITH sub_w <- {w_expr}")
        read = f" + {int_var}" if int_var and self.r.random() < 0.3 else ""
        lines.append(f"Two(sub_q, sub_r) == INSTANCE Sub WITH sub_w <- <<sub_q * 3 + sub_r{read}, 2>>")
        lines.append(f"Far(sub_q) == INSTANCE Between WITH sub_v <- sub_q * 2{read}")
        lines += self.definitions()
        first = self.first()
        kinds = self.r.sample(KINDS, 2)
        held = " \\/ ".join("(h1 = {} /\\ h2 = {})".format(*self.r.sample(k, 2)) for k in kinds)
        lines.append("Init == " + (f"({held}) /\\ " if "h1" in self.variables else "") + " /\\ ".join(f"{v} \\in {self.VARIABLES[v][1]}" if v in "xybspSQ" and self.r.random() < 0.4 else f"{v} = {first[self.VARIABLES[v][0]]}" for v in self.variables if v[0] != "h" or v == "h"))
        count = self.r.randint(2, 5)
        for i in range(count):
            lines.append(f"A{i}(c{i}) == " + self.with_name("proc", lambda n: self.action(2).replace(n, f"c{i}")))
        config_properties = self.properties(lines, count) if self.with_properties else []
        lines.append("Next == " + " \\/ ".join(self.r.choice([f"(\\E q \\in Procs : A{i}(q))", f"A{i}({self.r.choice(MODELS)})"]) for i in range(count)))
        config = ["INIT Init", "NEXT Next", "CONSTANTS m1 = m1 m2 = m2 m3 = m3"]
        if config_properties:
            lines.append(f"Spec == Init /\\ [][Next]_all /\\ {self.fairness(count)}")
            config = ["SPECIFICATION Spec", config[2], "PROPERTIES " + " ".join(config_properties)]
        if self.r.random() < 0.8: config.append("CHECK_DEADLOCK FALSE")
        bounds = [f"{v} \\in -9..9" for v in self.variables if self.VARIABLES[v][0] == "int"]
        if self.names > 60: bounds.append("TRUE")
        if self.r.random() < 0.3: bounds.append(f"{self.inst_call(1)} >= 0")
        lines.append("Small == " + (" /\\ ".join(bounds) or "TRUE"))
        config.append("CONSTRAINT Small")
        v = self.r.choice(self.variables)
        lines.append(f"Limit == {self.truth(2)} \\/ {self.truth(1)} \\/ {v} # {v}")
        if self.r.random() < 0.3: config.append("CONSTRAINT Limit")
        lines.append(f"Kept == TRUE \\/ {self.truth(2)}\nLikely == ({self.inst_call(1)} >= 0) /\\ ({self.truth(2)} \\/ {self.truth(1)} \\/ {self.truth(1)})")
        typed = [f"{v} \\in {s}" for v, s in ((v, self.VARIABLES[v][1]) for v in self.variables) if s and self.r.random() < 0.4 and v not in "xy"]
        lines.append("Typed == " + (" /\\ ".join(typed) or "TRUE"))
        # Conditions that each read one or two variables: a step has to test only those that it can change.
        for name in ("Little", "Less", "Least"):
            few = self.r.sample(self.variables, min(len(self.variables), self.r.choice([2, 2, 3])))
            # It holds at first through a variable that a step can change, so that a step has to look at it again.
            last = self.r.choice([v for v in self.variables if v[0] != "h" or v == "h"])
            if "h1" in self.variables and self.r.random() < 0.6: few = ["both", *[v for v in few if v not in ("h1", "h2")]]
            parts = [f"{last} = {first[self.VARIABLES[last][0]]}"] * (self.r.random() < 0.85) + ["h1 = h2" if v == "both" else self.about(["h1", "h2"] if v in ("h1", "h2") else [v], self.r.choice([0, 1, 1, 2])) for v in few]
            # What stands behind another condition is what a test may forget to read.
            self.r.shuffle(parts)
            if (narrow := [f"{v} \\in {NARROW[v]}" for v in self.variables if v in NARROW]) and self.r.random() < 0.4: parts = [self.r.choice(narrow)]
            lines.append(f"{name} == " + " \\/ ".join(parts))
        config.append("INVARIANTS Kept" + "".join(f" {n}" for n, share in (("Typed", 0.3), ("Likely", 0.6), ("Little", 0.5), ("Least", 0.4)) if self.r.random() < share))
        if self.r.random() < 0.3: config.append("CONSTRAINT Less")
        if self.with_keys: self.keys(lines, config)
        self.primed = set(self.variables)
        lines.append(f"Step == {self.truth(2)} \\/ {self.truth(1)} \\/ {v}' # {v}")
        if self.r.random() < 0.3: config.append("ACTION_CONSTRAINT Step")
        return "\n".join(lines) + "\n====\n", "\n".join(config) + "\n"


def rules(program, numbers=RULES, way="ic"):
    """Returns the specs whose numbers are not those expected, as lines."""
    wrong = []
    for name, (states, entries) in numbers.items():
        _, text = driver.run(Path(program).resolve(), driver.REPO / "test/semantics" / name, [f"-engine={way}", "-stats"], 10)
        m = SAID.search(text)
        found = m and (int(m[1]), int(m[2]))
        if found != (states, entries):
            wrong.append(f"{name}: the evaluator did {found} states and entries, not {(states, entries)}")
    return wrong


def one_wrapper(script):
    """Blood writes the wrapper of a function value once for each place that takes it, and a copy of a function is one more
    place. In a program with faults the second one, which is the same, is left out."""
    text, end = script.read_text(), '"$W/raw.ll" > "$W/fixed.ll"'
    assert text.count(end) == 1
    drop = """awk '/^define linkonce_odr .*[$]fnptr"/ { match($0, /@"[^"]*"/); name = substr($0, RSTART, RLENGTH); twice = name in seen; seen[name] = 1 } !twice { print } /^}/ { twice = 0 }'"""
    script.write_text(text.replace(end, f'"$W/raw.ll" | {drop} > "$W/fixed.ll"'))


def faulty(folder, faults=None):
    """Puts all faults into a copy of the sources at once: a copy of the function that holds the text for each, which
    is called instead when the letter z in the way gives the number of the fault. Returns the faults whose text is not
    there exactly once. A fault is (what, module, old text, new text), and without any they are those of FAULTS."""
    source = Path(folder) / "src"
    one_wrapper(Path(folder) / "build.sh")
    faults = list(enumerate(faults or [(what, "code", old, new) for what, old, new in FAULTS]))
    missing = [line for module in {fault[1] for _, fault in faults} for line in copy_functions(source / f"{module}.blood", [f for f in faults if f[1][1] == module])]
    memory, compare = source / "mem.blood", source / "compare.blood"
    memory.write_text(memory.read_text() + "\npub static mut FAULT: i64 = -1;\n")
    text, old = compare.read_text(), "            else if x == 44 {"
    assert text.count(old) == 1, old
    letter = "            else if x == 122 { p = p + 1; mem.FAULT = 0; while ldb(p) >= 48 && ldb(p) <= 57 { mem.FAULT = mem.FAULT * 10 + ldb(p) - 48; p = p + 1; } p = p - 1; }\n"
    compare.write_text(text.replace(old, letter + old))
    return missing


def copy_functions(file, faults):
    text = file.read_text()
    # A function begins with fn at the start of a line. It ends on that line, or with the first line that is only a brace.
    functions = [(m.start(), m[0]) for m in re.finditer(r"^(?:pub )?fn (?:[^\n]*\}\n|[^\n]*\{\n.*?^\}\n)", text, re.M | re.S)]
    missing, copies, calls = [], [], {}
    for i, (what, _, old, new) in faults:
        holders = [(at, f) for at, f in functions if old in f]
        if text.count(old) != 1 or len(holders) != 1:
            missing.append(f"{what}: the text to change is there {text.count(old)} times, in {len(holders)} functions")
            continue
        at, function = holders[0]
        signature = function.split("{")[0]
        name, given = re.match(r"(?:pub )?fn (\w+)", signature)[1], ", ".join(re.findall(r"(\w+): ", signature))
        copies.append(re.sub(r"^(?:pub )?fn \w+", f"fn {name}_{i}", function.replace(old, new), count=1))
        returns = re.search(r"\) -> \w+ $", signature)
        calls.setdefault(at, []).append(f"if @unsafe {{ mem.FAULT }} == {i} {{ " + (f"return {name}_{i}({given}); }}" if returns else f"{name}_{i}({given}); return; }}"))
    for at in sorted(calls, reverse=True):
        brace = text.index("{", at) + 1
        text = text[:brace] + " " + " ".join(calls[at]) + text[brace:]
    file.write_text(text + "\n" + "\n".join(copies))
    return missing


def noticed(program, old, number, folder):
    """What finds the fault with this number, or None. old is the program without it, and folder holds random specs."""
    semantics = driver.folders(driver.REPO / "test/semantics")
    if wrong := rules(program, RULES, f"icz{number}"):
        return f"{len(wrong)} rules, the first {wrong[0]}"
    for way, specs in (("ic", [d for d in semantics if d.name in RULES]), ("rcp", [d for d in semantics if d.name in RULES]), ("ic", semantics), ("rcp", semantics), ("ic", driver.folders(folder))):
        found = driver.compare(program, specs, [f"{way}z{number}"], 1, 10, old, first=True)[0]
        # A run that takes too long says nothing about the fault.
        if found := [f for f in found if "exit None" not in f[2]]:
            return f"differs on {' '.join(found[0])}"
    return None


GENERATED = re.compile(rb"^(\d+) states generated", re.M)


def lively(spec, folder, seed, program):
    """Writes a random spec. spec(seed) gives its text and configuration. Most of them end after a few steps and test little,
    so with a program the first of ten is taken that generates 40 states or more, or fails after ten, or else the one with the most. One in five
    stays as it is, because a spec that fails at once is a test too."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    best = None
    for i in range(1 if program is None or seed % 5 == 0 else 10):
        texts = spec(seed + i * 10_000_019)
        for name, text in zip(("T.tla", "T.cfg"), texts):
            (folder / name).write_text(text)
        if program is None or seed % 5 == 0:
            return
        code, said = driver.run(Path(program).resolve(), folder, (), 1)
        steps = -1 if code is None else int(m[1]) if (m := GENERATED.search(said)) else 0
        if best is None or steps > best[0]: best = steps, texts
        if steps >= 40 or steps >= 10 and code not in (0, 11, 12): return
    for name, text in zip(("T.tla", "T.cfg"), best[1]):
        (folder / name).write_text(text)


def write_all(spec, folder, letter, seeds, program=None, jobs=5):
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(lambda i: lively(spec, Path(folder) / f"{letter}{i:06}", i, program), seeds))


def write(folder, seed, count, with_properties=False, with_keys=False, program=None):
    write_all(lambda i: Maker(i, with_properties, with_keys).spec(), folder, "s", range(seed, seed + count), program)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=1000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--ways", default="ic,ictp")
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--keep", help="write the specs here instead of to a folder that is removed")
    p.add_argument("--only-write", action="store_true")
    p.add_argument("--properties", action="store_true", help="specs with fairness, properties of steps and eventualities, and ENABLED")
    p.add_argument("--keys", action="store_true", help="specs with a VIEW, SYMMETRY or both")
    p.add_argument("--rules", action="store_true")
    args = p.parse_args()
    if args.rules:
        wrong = rules(args.program)
        print("\n".join(wrong) or f"the rules hold in {len(RULES)} specs, with as many asks as they need")
        return 1 if wrong else 0
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(args.keep or temporary)
        write(folder, args.seed, args.count, args.properties, args.keys, args.program)
        if args.only_write:
            return 0
        found, sums = driver.compare(args.program, driver.folders(folder), args.ways.split(","), args.jobs, 30 if args.properties else 10)
    for name, way, text in found[:40]:
        print(f"{name:10} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    print(f"{len(found)} differences")
    return 1 if found or not sums["compared successors"] else 0


if __name__ == "__main__":
    sys.exit(main())
