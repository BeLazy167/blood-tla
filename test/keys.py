#!/usr/bin/env python3
"""Compare the keys of states, for a VIEW and for SYMMETRY, in compiled code with those of the evaluator.

    python3 test/keys.py bin/blood-tla [--count 300] [--seed 1] [--ways ic,ictp] [--jobs 4]
    python3 test/keys.py bin/blood-tla --rules
    python3 test/keys.py bin/blood-tla --orbits 100 [--seed 1]

The random specs are those of compiled.py, sequences.py and sets.py, each with a VIEW, SYMMETRY or both. --rules runs specs of test/semantics and compares how many states the evaluator
expanded, and how many keys a helper worked out and how many asked, with the numbers written here. A key that only is right because a
helper works it out proves nothing. --orbits counts the classes of the states that TLC finds without SYMMETRY in Python, see orbits.py,
and compares them with the distinct states of both searches. No other test of keys is free of code that both sides share. FAULTS has faults in the keys, the tables, the order and the counts, which engine.py --faults plants.
"""
import argparse, re, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import compiled
import driver
import orbits
import sequences
import sets

# By spec: states expanded by the evaluator, keys worked out by a helper, keys that asked.
RULES = {
    # tables: every kind of value that a permutation can change
    **{f"sym_{n}": (0, 0, 0) for n in ("count_2", "count_3", "count_4", "count_5", "set_2", "set_3", "set_4", "set_5", "seq", "seq_in_function", "messages", "sets_of_sets", "record",
                                       "function_to_points", "function_to_sets", "pairs", "fixed_part_domain", "two_groups", "three_groups", "overlap", "rotation", "typed", "typed_and_none",
                                       "constraint", "constraint_untrue", "constraint_lost", "mutex_broken", "trace_owner", "step_broken_known")},
    # moved leaves of several words, and places in the key that are others than in the state
    **{f"sym_{n}": (0, 0, 0) for n in ("long_sequence_moves", "unchanged_behind_held", "seq_of_large_sets", "seq_of_other_seqs", "wide_set", "two_words", "one_value_joined", "one_set_of_300",
                                       "quotient_c4", "seq_single_winner", "wide_factor_coupled")},
    # no symmetry at all
    "sym_count_1": (0, 0, None), "sym_list_of_maps": (0, 0, None), "sym_both_small": (0, 0, None),
    # a held value whose images cannot be compared: TLC fails, or never compares them
    "sym_mixed": (1, 0, 1), "sym_mixed_start": (1, 0, 1), "sym_mixed_never_met": (2, 0, 2), "sym_held_moved": (1, 0, 1),
    "sym_typed_against_number": (1, 0, 1), "sym_domains_of_two_kinds": (1, 0, 1), "sym_domains_of_two_kinds_started": (1, 0, 1),
    # the exact lowest image, which only a helper works out
    "sym_maps_to_one": (0, 16, 0), "sym_typed_apart": (0, 7, 0), "sym_view_of_least": (0, 45, 0), "sym_view": (0, 28, 0),
    # a compiled VIEW, and one that fails or prints
    "view_grows": (0, 0, 0), "view_violation": (0, 0, 0), "view_constraint": (0, 0, 0), "view_dup": (0, 0, 0), "view_part_known": (0, 0, 0), "view_error_late": (1, 1, 1), "view_prints": (3, 3, 3),
    # a VIEW that prints or makes strings, also for a step that changes nothing
    "view_prints_when_unchanged": (2, 2, 2), "sym_view_prints_when_unchanged": (3, 3, 3), "sym_view_makes_strings": (2, 5, 2), "view_makes_strings": (2, 5, 2), "view_joins_strings": (4, 5, 4),
}
SAID = re.compile(rb"^Engine: (\d+) states expanded by the evaluator, \d+ entries checked by it, (\d+) restarts", re.M)
KEYS = re.compile(rb"^Engine: (\d+) words in a key, (\d+) keys by a helper, (\d+) keys that asked", re.M)
WAYS = ["ic", "ictp", "rcp", "ick", "1icm", "iqc", "fhtps"]

# What is wrong, the module, the text that is changed, the text it becomes
FAULTS = [
    # tables
    ("the last permutation left out", "keys", "branch(tape.LTU, m8, int(nmaps * 8), again0);", "branch(tape.LTU, m8, int(nmaps * 8 - 8), again0);"),
    ("a value of a list that no permutation changes", "keys", "set_bits(words, bit_place(t, 0), ld(places(shape.a(s), shape.a(t), m) + x * 8));", "set_bits(words, bit_place(t, 0), x);"),
    ("members of a set that no permutation changes", "keys", "let y: i64 = ld(to + (from + i) * 8);", "let y: i64 = from + i;"),
    ("elements of a sequence that no permutation changes", "keys", "{ to = ld(places(shape.a(shape.b(s)), shape.a(shape.b(t)), m) + y * 8); }", "{ to = y; }"),
    ("elements that are not there", "keys", "let there: i64 = if from == 0 { some }", "let there: i64 = if from >= 0 { int(n) }"),
    ("a sequence of sequences whose elements stay as they are", "keys", "kind(s) == shape.SMALL || e != 0 && kind(e) != shape.ONE && (kind(e) != shape.BITS || bits(e) >= MOST_BITS)", "kind(s) == shape.SMALL"),
    ("an argument that stays in its place", "keys", "part(t, place_of(shape.a(t), sym.image(elem(shape.a(s), i), m)))", "part(t, i)"),
    ("images of a held value under one permutation only", "keys", "let v: i64 = emit(tape.AT, two(tape.ADD, ld(ORBIT + r * 8), mo), 0, 0);", "let v: i64 = emit(tape.AT, ld(ORBIT + r * 8), 0, 0);"),
    ("a held value that stays in its place", "keys", "if t != ld(r0 + r * 8) { mem.put(ROWS, r * ROW_STEP + 1, 0); }", ""),
    ("a part that no permutation changes left out", "keys", "if ld(masks + i * 8) != 0 { or_into(", "if ld(masks + i * 8) == 7 { or_into("),
    ("shapes without room for the images", "keys", "if !alike(r, s) {", "if false && !alike(r, s) {"),
    ("values that cannot be compared", "keys", "if !takes(ld(place), sym.image(v, m)) { return false; }", ""),
    # order
    ("an image that is lower in its first word only", "keys", "branch(tape.EQ, x0, ld(best), tie0);", "branch(tape.EQ, x0, ld(best), next0);"),
    ("the highest image in the last word", "keys", "branch(tape.GEU, xp, ld(best + p * 8), next_p);", "branch(tape.LEU, xp, ld(best + p * 8), next_p);"),
    ("the other words of a lower image left as they are", "keys", "while j < n_ord { emit(tape.SET, ld(best + j * 8), image_word_one(fac, at(ord, j), win_mo, words, nmaps, from_winners), 0); j = j + 1; }", ""),
    ("the first variable that is declared counts most", "sym", "                let at_i: i64 = at(order, i) * 8;\n", "                let at_i: i64 = i * 8;\n"),
    ("the highest image", "sym", "            if c < 0 {\n", "            if c > 0 {\n"),
    ("products of permutations left out", "sym", "while from < cnt(MAPS) {", "while from < cnt(MAPS) && from == 1 {"),
    ("the VIEW of the state in the place of its image", "search", "if other { eval.look_at(LOWEST, UNSET, 0); }", ""),
    # what a review planted and this test let pass
    ("the second word of a leaf copied to the first", "keys", "if what == COPY { if x != 0 { set_bits(words, bit_place(t, from), x); } return; }", "if what == COPY { if x != 0 { set_bits(words, shape.word(t) * 64 + shape.shift(t) + from, x); } return; }"),
    ("a leaf that no permutation changes taken for one in the same place", "keys", "if shape.leaf_shift(s, i) == shape.leaf_shift(t, i) {", "if true {"),
    ("a typed model value beside a number", "keys", "if ld(mould) != 0 || ld(mould + 8) != 0 && ld(mould + 8) != t { return false; }", "if ld(mould + 8) != 0 && ld(mould + 8) != t { return false; }"),
    ("domains that cannot be compared", "keys", "while i < n { if !takes(ld(mould + 16), value.argument(v, i)) { return false; } i = i + 1; }", ""),
    ("one value that is forgotten beside a range", "keys", "while i < size(list) && kind(r) != shape.HELD { r = with_value(r, elem(list, i)); i = i + 1; }", "while false { r = with_value(r, elem(list, i)); i = i + 1; }"),
    ("a VIEW that meets a string and does not ask", "keys", "if lex.ranks() != ranks || mem.out_len() != written { link.leave(); }", "if mem.out_len() != written { link.leave(); }"),
    ("a VIEW without its known part", "code", "st(keys.WORDS + i * 8, if o == 0 { int(ld(FIXED + i * 8)) } else { two(tape.OR, o, int(ld(FIXED + i * 8))) });", "st(keys.WORDS + i * 8, if o == 0 { int(0) } else { o });"),
    ("a VIEW with an effect that is compiled", "code", "        if TEXT_EFFECT { return 0; }\n", ""),
    # and the mistakes that it found
    ("a table of an even size", "names", "SIZE = SIZE * 2 + 1;", "SIZE = SIZE * 2;"),
    ("a chain that keeps its order when the table grows", "names", "while i < cnt(old) { chain(ROW, at(old, i)); i = i + 1; }", "while i < cnt(old) { chain(ROW, at(old, cnt(old) - 1 - i)); i = i + 1; }"),
    ("a set without room", "keys", "{ return both(s, or_held(shape.subset(v))); }", "{ return both(s, shape.subset(v)); }"),
    ("a step that changes nothing and gets no VIEW", "keys", "if WAY == WHOLE && search.VIEW != 0 { ctx.OUTSIDE }", "if WAY == WHOLE && search.VIEW != 0 { ctx.OUTSIDE | ctx.SAME }"),
    ("an empty function that is <<>> in the lowest image", "search", "sym.smallest(if VIEW == 0 { plain_row } else { row }, LOWEST, in_order())", "sym.smallest(plain_row, LOWEST, in_order())"),
    ("a definition of SYMMETRY that is not worked out again", "search", "let mut v: i64 = eval.eval(body, 0);", "let mut v: i64 = if is_constant(d) { ld(d + resolve.F_VALUE) } else { eval.eval(body, 0) };"),
    # keys and counts
    ("keys that are not stored", "visit", "while i < key_length(w) { emit(tape.PUT, to_key,", "while i < key_length(w) - 1 { emit(tape.PUT, to_key,"),
    ("the state compared in the place of its key", "visit", "fn key_at(w: i64) -> i64 { @unsafe { if KEYS > 0 { w * 8 + 8 } else { 0 } } }", "fn key_at(w: i64) -> i64 { 0 }"),
    ("a key that asks in a drain and is passed", "drive", "        if bad != 0 { link.leave(); }\n", ""),
    ("the last source in the place of the one whose key asks", "drive", "while s < open && ld(end_of(s)) <= e {", "while s < open {"),
    ("a VIEW that prints and does not ask", "keys", "        if lex.ranks() != ranks || mem.out_len() != written { link.leave(); }\n        zero(", "        zero("),
    ("a trace found by the states that were stored", "search", "FINDING = true;", "FINDING = false;"),
    # stage 5 keyer and symmetry cache
    ("single-winner threshold off by one", "keys", "branch(tape.NE, wcount, int(8), tie_p);", "branch(tape.NE, wcount, int(16), tie_p);"),
    ("first tie drops best_mo", "keys", "branch(tape.NE, wc0, int(8), had_tie);\n                emit(tape.PUT, int(win_buf), emit(tape.ADD, best_mo, int(0), 0), 0);", "branch(tape.NE, wc0, int(8), had_tie);"),
    ("single-winner fast path forgets winner for trailing stage", "keys", "if p == 1 && best_mo != 0 && keep_winners { emit(tape.PUT, int(win_buf), win_mo, 0); }", ""),
    ("factor kernel ignores values inside a leaf", "keys", "if k == shape.ONE || k == shape.BITS { return list_fixed(shape.a(s), m); }", "if k == shape.ONE || k == shape.BITS { return true; }"),
    ("factor combination skips non-trivial intersection H", "keys", "if H_SIZE == 1 {", "if H_SIZE >= 1 {"),
    ("chunks joined across different factors", "keys", "&& chunk(last, 5) == 0 && chunk(last, 8) == fac;", "&& chunk(last, 5) == 0;"),
    ("zero chunk assumed to output zero when it does not", "keys", "if x == 0 && v != 0 { set_chunk(c, 7, 0); }", "if false && x == 0 && v != 0 { set_chunk(c, 7, 0); }"),
    ("sequence chunk skipped one element too early on single-winner path", "keys", "branch(tape.LEU, length, int(piece(p0, 2)), skip);", "branch(tape.LEU, length, int(piece(p0, 2) + 1), skip);"),
    ("keys.lowest ignores slice mask", "keys", "let a: i64 = ld(TRIED + w * 8) & msk;", "let a: i64 = ld(TRIED + w * 8);"),
    ("cached plain comparison drops sign flip", "sym", "return if flip { 0 - c } else { c };", "return c;"),
    ("adaptive set sort skips out-of-order element", "sym", "if fast_compare(ld(t + (i - 1) * 8), x) > 0 {", "if false && fast_compare(ld(t + (i - 1) * 8), x) > 0 {"),
    ("held H_ADD returns early when element differs", "held", "if e == x { value.drop_to(t); return tables.first(); }", "if e != x { value.drop_to(t); return tables.first(); }"),
]


def rules(program, numbers=RULES, way="ic", first=False):
    """What does not hold. With `first`, for a planted fault, only the first: there a run that never ends says nothing, and gets less time."""
    wrong = []
    for name, want in numbers.items():
        status, text = driver.run(Path(program).resolve(), driver.REPO / "test/semantics" / name, [f"-engine={way}", "-stats"], 2 if first else 10)
        if first and status is None:
            continue
        states, keys = SAID.search(text), KEYS.search(text)
        found = (int(states[1]) if states else None, int(keys[2]) if keys else 0, int(keys[3]) if keys else None)
        if states and int(states[2]):
            wrong.append(f"{name}: the search started again, so a shape had no room for an image")
        if found != want:
            wrong.append(f"{name}: the evaluator did {found[0]} states, a helper {found[1]} keys, and {found[2]} keys asked, not {want}")
        if first and wrong:
            break
    return wrong


def faulty(folder):
    return compiled.faulty(folder, FAULTS)


def specs():
    return [d for d in driver.folders(driver.REPO / "test/semantics") if re.search(r"^\s*(VIEW|SYMMETRY)\b", (d / "T.cfg").read_text(), re.M)]


def noticed(program, old, number, folder):
    if wrong := rules(program, RULES, f"icz{number}", first=True):
        return wrong[0]
    for way, where in (("ic", specs()), ("ictp", specs()), ("", specs()), ("ic", driver.folders(folder)), ("ictp", driver.folders(folder))):
        found = driver.compare(program, where, [f"{way}z{number}"], 1, 10, old, first=True)[0]
        if found := [f for f in found if "exit None" not in f[2]]:
            return f"differs on {' '.join(found[0])}"
    return None


def write(folder, seed, count, program=None):
    """Specs of the three generators in turn, so that keys hold sequences and sets of sets too."""
    def spec(i):
        maker = (compiled.Maker, sequences.Maker, sets.SetMaker)[i % 3](i)
        maker.with_keys = True
        return maker.spec()
    compiled.write_all(spec, folder, "k", range(seed, seed + count), program)


ORBIT_WAYS = ((), ("-engine=ic",), ("-engine=icm",), ("-engine=iqc",))
DISTINCT = re.compile(rb"^\d+ states generated, (\d+) distinct", re.M)


def classes(program, count, seed, jobs):
    """Returns how many specs were counted, those that differ, and the number of their classes. A spec that TLC does not finish,
    or with many states, is passed over."""
    program = Path(program).resolve()

    def one(i):
        folder = Path(temporary) / f"o{i:06}"
        want, _ = orbits.expected(folder, i)
        if want is None:
            return None
        got = [(m := DISTINCT.search(driver.run(program, folder, way, 20)[1])) and int(m[1]) for way in ORBIT_WAYS]
        return i, want, got

    done, wrong, total = 0, [], 0
    with tempfile.TemporaryDirectory() as temporary, ThreadPoolExecutor(jobs) as pool:
        while done < count:
            some = range(seed, seed + max(jobs, count - done))
            seed = some.stop
            for i, want, got in filter(None, pool.map(one, some)):
                done += 1
                total += want
                if set(got) != {want}:
                    names = [(way or ("the evaluator",))[0] for way in ORBIT_WAYS]
                    wrong.append(f"seed {i}: {want} classes, but " + ", ".join(f"{name} {n}" for name, n in zip(names, got)))
    return done, wrong, total


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program")
    p.add_argument("--count", type=int, default=300)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--ways", default="ic,ictp")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--rules", action="store_true")
    p.add_argument("--orbits", type=int, help="how many specs to count the classes of")
    args = p.parse_args()
    if args.orbits:
        done, wrong, total = classes(args.program, args.orbits, args.seed, args.jobs)
        print("\n".join(wrong + [f"{done} specs with {total} classes counted, {len(wrong)} differ"]))
        return 1 if wrong else 0
    if args.rules:
        wrong = rules(args.program)
        print("\n".join(wrong) or f"the rules hold in {len(RULES)} specs")
        return 1 if wrong else 0
    with tempfile.TemporaryDirectory() as folder:
        write(folder, args.seed, args.count, args.program)
        sequences.drop_slow(folder, args.program)
        found, sums = driver.compare(args.program, specs() + driver.folders(folder), args.ways.split(","), args.jobs, 10)
    for name, way, text in found[:40]:
        print(f"{name:32} {way:18} {text}")
    print(", ".join(f"{k}: {v}" for k, v in sums.items()))
    print(f"{len(found)} differences")
    return 1 if found or not sums["compared successors"] else 0


if __name__ == "__main__":
    sys.exit(main())
