"""Cases by hand for test/conform.py: small specs of their own, each with logs and the status that docs/conform.md gives.

A spec is (name, modules, config, [(name of the log, status, options, observations or text)]). The text before the first module is
module T. A log begins with its first observation as written here; nothing is added."""

S = "SPECIFICATION Spec\nCHECK_DEADLOCK FALSE\n"


def module(body, variables="x", extends="Naturals, Sequences, TLC", first="x = 0", constants="", spec=None):
    names = [v.strip() for v in variables.split(",")]
    return (f"---- MODULE T ----\nEXTENDS {extends}\n{constants}VARIABLES {variables}\nInit == {first}\n{body}\n"
            f"Spec == {spec or 'Init /' + chr(92) + ' [][Next]_<<' + ', '.join(names) + '>>'}\n====\n")


def a(name, params=None, **state):
    return {"action": name, **({} if params is None else {"params": params}), **({"state": state} if state else {})}


def s(**state): return {"state": state}


O = s(x=0)


def specs():
    out = []
    def add(name, body, logs, config="", files=None, **how):
        out.append((name, {"T": module(body, **how), **(files or {})}, S + config, logs))

    # ---- one name for several definitions
    step = lambda p, e: f"---- MODULE M{p} ----\nEXTENDS Naturals\nVARIABLE x\nStep({p}) == x' = {e}\n====\n"
    add("same_name", "I1 == INSTANCE Ma\nI2 == INSTANCE Mb\nNext == I1!Step(1) \\/ (x = 99 /\\ I2!Step(99)) \\/ (x = 1 /\\ I2!Step(4))", [
        ("other_param", 20, "", [O, a("Step", {"b": 99}, x=1)]), ("own_param", 0, "", [O, a("Step", {"a": 1}, x=1)]),
        ("second", 0, "", [O, a("Step", {"a": 1}), a("Step", {"b": 4}, x=14)]), ("second_wrong", 20, "", [O, a("Step", {"a": 1}), a("Step", {"a": 4}, x=14)]),
        ("both_params", 20, "", [O, a("Step", {"a": 1, "b": 99}, x=1)]), ("no_params", 0, "", [O, a("Step", {}, x=1)]), ("unknown", 21, "", [O, a("Step", {"c": 1})])],
        files={"Ma": step("a", "a"), "Mb": step("b", "10 + b")})
    add("same_name_let", "Next == (LET Step(a) == x' = a IN Step(1)) \\/ (LET Step(b) == x' = 10 + b IN x = 99 /\\ Step(99)) \\/ (LET Step == x' = 50 IN Step)", [
        ("other_param", 20, "", [O, a("Step", {"b": 99}, x=1)]), ("no_params_other", 20, "", [O, a("Step", {"a": 1}, x=50)]),
        ("empty", 0, "", [O, a("Step", [], x=50)]), ("empty_wrong", 20, "", [O, a("Step", [], x=1)])])
    add("same_name_bound", "Next == \\E i \\in 1..3 : (LET Step(a, b) == x' = a + 10 * b IN Step(i, 7)) \\/ (LET Step(b, a) == x' = 100 * a + b IN Step(7, i))", [
        ("first", 0, "", [O, a("Step", {"a": 2, "b": 7}, x=72)]), ("second", 0, "", [O, a("Step", [7, 2], x=207)]), ("crossed", 20, "", [O, a("Step", [2, 7], x=207)])])
    # Two definitions of one name in one \/, each with the bound name in another place or the same.
    add("same_place", "Next == \\E i \\in 1..3 : (LET Step(a) == x' = a IN Step(i)) \\/ (LET Step(b) == x' = 10 + b IN Step(i))", [
        ("a", 0, "", [O, a("Step", {"a": 2}, x=2)]), ("b", 0, "", [O, a("Step", {"b": 2}, x=12)]), ("b_wrong", 20, "", [O, a("Step", {"b": 2}, x=2)])])

    # The bound name is a in one of them and b in the other, so it cannot be looked for as either.
    crossed = lambda ps, e: f"EXTENDS Naturals\nVARIABLE x\nStep({ps}) == x' = {e}\n====\n"
    add("crossed_params", "I1 == INSTANCE Ma\nI2 == INSTANCE Mb\nNext == \\E i \\in 1..7 : I1!Step(i, 7) \\/ I2!Step(i, 7)", [
        ("first", 0, "", [O, a("Step", {"a": 2, "b": 7}, x=72)]), ("second", 0, "", [O, a("Step", {"a": 7, "b": 2}, x=702)]), ("neither", 20, "", [O, a("Step", {"a": 2, "b": 3})]), ("place", 0, "", [O, a("Step", [2, 7], x=702)])],
        files={"Ma": "---- MODULE Ma ----\n" + crossed("a, b", "a + 10 * b"), "Mb": "---- MODULE Mb ----\n" + crossed("b, a", "100 * a + b")})

    # ---- values of every kind against JSON of every kind
    kinds = ["10000000", "-10000000", "2147483647", "TRUE", '"abc"', "m", "{}", "{1}", "<<>>", "<<1>>", "[k |-> 1]", "[i \\in {5} |-> 1]"]
    texts = ["[]", "[1]", "[[1]]", "{}", '{"k":1}', '{"1":1}', '{"5":1}', '{"...":0}', "10000000", "-10000000", "2147483647", "true", '"abc"', '"m"', "null", "false", "[null]", '{"k":null}']
    fits = {("10000000", "10000000"), ("-10000000", "-10000000"), ("2147483647", "2147483647"), ("TRUE", "true"), ('"abc"', '"abc"'), ("m", '"m"'), ("{}", "[]"), ("{1}", "[1]"),
            ("<<>>", "[]"), ("<<>>", "{}"), ("<<>>", '{"...":0}'), ("<<1>>", "[1]"), ("<<1>>", '{"1":1}'), ("<<1>>", '{"...":0}'), ("[k |-> 1]", '{"k":1}'), ("[k |-> 1]", '{"...":0}'),
            ("[i \\in {5} |-> 1]", '{"5":1}'), ("[i \\in {5} |-> 1]", '{"...":0}')}
    for i, v in enumerate(kinds):
        logs = []
        for j, t in enumerate(texts):
            good = (v, t) in fits
            logs.append((f"state_{j:02}", 0 if good else 20, "", f'{{"state":{{"x":{t}}}}}\n'))
            logs.append((f"param_{j:02}", 0 if good else 20, "", f'{{"action":"Is","params":[{t}]}}\n'))
            logs.append((f"inside_{j:02}", 0 if good else 20, "", f'{{"state":{{"y":[{t}]}}}}\n'))
        add(f"kinds_{i:02}", f"Is(v) == v = x /\\ UNCHANGED <<x, y>>\nNext == \\E v \\in {{{v}}} : Is(v)", logs, "CONSTANT m = m\n", variables="x, y", extends="Integers, Sequences", constants="CONSTANT m\n",
            first=f"x = {v} /\\ y = <<{v}>>")
    add("mixed_values", "Next == UNCHANGED x", [("array", 0, "", [s(x=[])]), ("object", 0, "", [s(x={"k": 1})]), ("number", 0, "", [s(x=10000000)])], first='x = 10000000 \\/ x = {} \\/ x = [k |-> 1] \\/ x = "s"')

    # ---- operators that are passed on
    ops = """Add(a) == x < 99 /\\ x' = x + a
Set(a) == x' = a
Do(Op(_), v) == Op(v)
Keep(Op(_), v) == Op(v) /\\ UNCHANGED y
Twice(Op(_), v) == Keep(Op, v)
Wrap(e) == e
Low(v) == v < 100
"""
    add("passed", ops + "Next == Keep(Add, 3) \\/ (x = 3 /\\ Twice(Set, 7)) \\/ (x = 7 /\\ Do(LAMBDA q : Set(q + 1) /\\ y' = 1, 20)) \\/ (x = 21 /\\ Wrap(Add(1) /\\ UNCHANGED y))", [
        ("wrong_length", 20, "", [s(x=0), a("Keep", [3])]), ("by_name", 0, "-behavior", [s(x=0), a("Keep", {"v": 3}, x=3)]), ("by_name_wrong", 20, "", [s(x=0), a("Keep", {"v": 4}, x=3)]),
        ("operator_asked", 75, "", [s(x=0), a("Keep", ["Add", 3], x=3)]), ("operator_asked_other", 20, "", [s(x=0), a("Keep", ["Add", 4], x=3)]), ("operator_asked_state", 20, "", [s(x=0), a("Keep", ["Add", 3], x=4)]),
        ("inner", 0, "", [s(x=0), a("Add", [3], x=3)]), ("next", 0, "-behavior", [s(x=0), a("Next", x=3)]), ("through_two", 0, "-behavior", [s(x=0), a("Add"), a("Twice", {"v": 7}, x=7)]),
        ("through_two_inner", 0, "", [s(x=0), a("Add"), a("Keep", {"v": 7}, x=7)]), ("through_two_innermost", 0, "", [s(x=0), a("Add"), a("Set", [7], x=7)]),
        ("lambda", 0, "-behavior", [s(x=0), a("Add"), a("Set"), a("Do", {"v": 20}, x=21)]), ("lambda_inner", 0, "", [s(x=0), a("Add"), a("Set"), a("Set", [21], x=21)]),
        ("lambda_wrong", 20, "", [s(x=0), a("Add"), a("Set"), a("Set", [20], x=21)]), ("wrap", 0, "-behavior", [s(x=0), a("Add"), a("Set"), a("Do"), a("Wrap", x=22)]),
        ("wrap_inner", 0, "", [s(x=0), a("Add"), a("Set"), a("Do"), a("Add", [1], x=22)]), ("not_here", 20, "", [s(x=0), a("Wrap")]), ("no_action", 21, "", [s(x=0), a("Low")]),
        ("unnamed", 0, "-behavior", [s(x=0), s(x=3), s(x=7), s(x=21), s(x=22)])], variables="x, y", first="x = 0 /\\ y = 0")
    add("let_around", "Add(k) == x' = x + k\nIn(e) == LET Go(k) == k > 0 /\\ e IN Go(1)\nBy(Op(_)) == LET Go(k) == Op(k) IN Go(4)\nNext == In(Add(1)) \\/ By(Add)", [
        ("expression", 0, "", [O, a("Add", [1], x=1)]), ("operator", 0, "", [O, a("Add", [4], x=4)]), ("wrong", 20, "", [O, a("Add", [4], x=1)]), ("go", 0, "", [O, a("Go", [1], x=1)]), ("in", 0, "-behavior", [O, a("In", x=1)]), ("by", 0, "-behavior", [O, a("By", x=4)])])
    add("passed_bare", ops.replace("Keep(Op(_), v) == Op(v) /\\ UNCHANGED y\nTwice(Op(_), v) == Keep(Op, v)\n", "") + "Next == Do(Add, 1) \\/ Wrap(Set(5))", [
        ("do", 0, "", [O, a("Do", x=1)]), ("do_wrong", 20, "", [O, a("Do", x=5)]), ("wrap", 0, "", [O, a("Wrap", x=5)]), ("wrap_wrong", 20, "", [O, a("Wrap", x=1)]), ("no_action", 21, "", [O, a("Low")])],
        variables="x")
    add("passed_implies", "Add(a) == x' = x + a\nCombine(Op(_, _), p, q) == Op(p, q)\nNext == \\/ x = 0 /\\ Combine(=>, x = 0, Add(1))\n        \\/ x = 1 /\\ x' = 5 /\\ Combine(/\\, TRUE, x' = 5)\n        \\/ x = 5 /\\ x' = 6 /\\ Combine(/\\, TRUE, Add(1))\n        \\/ x = 6 /\\ x' = 7 /\\ Combine(<=>, TRUE, Add(1))", [
        ("inner", 0, "", [O, a("Add", [1], x=1)]), ("inner_wrong", 20, "", [O, a("Add", [2], x=1)]), ("outer", 0, "", [O, a("Combine", x=1)]), ("value", 0, "", [O, a("Add"), s(x=5)]),
        ("and", 0, "", [O, a("Add"), s(x=5), a("Add", x=6)]), ("equal", 75, "", [O, a("Add"), s(x=5), s(x=6), a("Add", x=7)]), ("equal_no_step", 20, "", [O, a("Add"), s(x=5), s(x=6), a("Add", x=8)])])
    add("walk", "RECURSIVE Walk(_, _)\nSet(a) == x' = a\nWalk(Op(_), n) == IF n = 0 THEN Op(7) ELSE Walk(Op, n - 1)\nNext == Walk(Set, 3)", [
        ("walk", 0, "", [O, a("Walk", x=7)]), ("walk_by_n", 0, "", [O, a("Walk", {"n": 2}, x=7)]), ("walk_by_n_wrong", 20, "", [O, a("Walk", {"n": 4}, x=7)]), ("set", 0, "", [O, a("Set", [7])]), ("set_wrong", 20, "", [O, a("Set", [6])])])

    # ---- CASE
    add("case", "A == x' = 1\nB == x' = 2\nC == x' = 3\nNext == (CASE x = 1 -> A [] x = 2 -> B) \\/ C", [
        ("no_arm", 255, "", [O, a("A", x=1)]), ("no_arm_b", 255, "", [O, a("B")]), ("other_action", 0, "", [O, a("C", x=3)]), ("unnamed", 255, "", [O, s(x=3)]), ("whole", 255, "", [O, a("Next", x=3)])])
    add("case_beside", "A == x' = 1\nNext == (CASE x = 1 -> A) \\/ A", [("no_arm", 255, "", [O, a("A", x=1)])])
    add("case_other", "A == x' = 1\nB == x' = 2\nC == x' = 3\nNext == CASE x = 0 -> A [] x < 2 -> B [] OTHER -> C", [
        ("first", 0, "", [O, a("A", x=1)]), ("second", 0, "", [O, a("A"), a("B", x=2)]), ("other", 0, "", [O, a("A"), a("B"), a("C", x=3)]), ("later_arm", 20, "", [O, a("B")]), ("not_other", 20, "", [O, a("C")])])

    # ---- recursion
    add("cycle", "RECURSIVE A(_), B(_), C(_)\nTarget == x' = 1\nC(n) == B(n)\nB(n) == (n > 0 /\\ A(n - 1)) \\/ (n = 0 /\\ Target)\nA(n) == C(n)\nNext == (x = 99 /\\ C(1)) \\/ A(1)", [
        (n, 0, "", [O, a(n, x=1)]) for n in ("Target", "A", "B", "C")] + [("b_0", 0, "", [O, a("B", [0])]), ("b_1", 0, "", [O, a("B", [1])]), ("b_2", 20, "", [O, a("B", [2])])])
    add("cycle_passed", "RECURSIVE A(_, _), B(_, _)\nTarget == x' = 1\nOther == x' = 2\nA(e, n) == IF n = 0 THEN e ELSE B(e, n)\nB(e, n) == A(e, n - 1)\nNext == (x = 9 /\\ A(Other, 2)) \\/ B(Target, 2)", [
        ("target", 0, "", [O, a("Target", x=1)]), ("other", 20, "", [O, a("Other")]), ("a", 0, "", [O, a("A", {"n": 0})]), ("b", 0, "", [O, a("B", {"n": 1})])])
    add("own_use", "RECURSIVE Down(_)\nDown(n) == IF n = 0 THEN x' = x + 1 ELSE Down(n - 1)\nNext == \\E n \\in {2, 5} : Down(n)", [
        ("outer", 0, "", [O, a("Down", [2])]), ("inner", 0, "", [O, a("Down", [4])]), ("innermost", 0, "", [O, a("Down", [0])]), ("none", 20, "", [O, a("Down", [6])])])
    # The use inside has the argument without an error; the one outside cannot be worked out.
    add("own_use_open", "RECURSIVE Down(_, _)\nDown(n, e) == IF n = 0 THEN x' = 1 ELSE Down(n - 1, 7)\nNext == Down(1, Head(<<>>))", [
        ("inner", 255, "", [O, a("Down", [1, 7])]), ("inner_fits", 0, "", [O, a("Down", [0, 7])]), ("by_n", 0, "-behavior", [O, a("Down", {"n": 1})])])

    # ---- arguments without a value
    add("lazy", "Act(v, flag) == (flag => q # <<>>) /\\ x' = v /\\ UNCHANGED q\nSkip(v) == q = <<>> /\\ x' = 5 /\\ UNCHANGED q\nNext == Act(Head(q), TRUE) \\/ Act(0, FALSE) \\/ Skip(Head(q))", [
        ("guarded", 0, "", [s(x=0, q=[]), a("Act", [0, False], x=0)]), ("guarded_name", 0, "", [s(x=0, q=[]), a("Act", {"v": 0}, x=0)]), ("guarded_wrong", 20, "", [s(x=0, q=[]), a("Act", [1, False])]),
        ("needed", 255, "", [s(x=0, q=[]), a("Skip", [1], x=5)]), ("needed_state", 20, "", [s(x=0, q=[]), a("Skip", [1], x=6)]), ("not_asked", 0, "-behavior", [s(x=0, q=[]), a("Skip", x=5)]), ("unnamed", 0, "-behavior", [s(x=0, q=[]), s(x=5)])],
        variables="x, q", first="x = 0 /\\ q = <<>>")
    add("lazy_two", "Act(v, k) == x' = 1\nNext == Act(Head(<<>>), 2) \\/ (Act(1 + 0, 1 + 2) /\\ x = 0)", [
        ("settled_by_other", 0, "", [O, a("Act", [1, 3])]), ("open", 255, "", [O, a("Act", [1, 2])]), ("settled", 20, "", [O, a("Act", [1, 4])])])
    # An error in the body of a use counts only when the arguments fit.
    add("error_in_use", "Act(k) == x' = (IF k = 2 THEN Head(<<>>) ELSE k)\nNext == \\E k \\in 1..3 : Act(k + 0)", [
        ("fits", 0, "", [O, a("Act", [1])]), ("error", 255, "", [O, a("Act", [2])]), ("any", 255, "", [O, a("Act")]), ("none", 20, "", [O, a("Act", [5])])])
    add("primed_argument", "Go(v) == v < 5\nNext == x' \\in 1..9 /\\ Go(x')", [
        ("fits", 0, "-behavior", [O, a("Go", [3], x=3)]), ("wrong", 20, "", [O, a("Go", [3], x=4)]), ("not_there", 20, "", [O, a("Go", [7], x=7)]), ("free", 0, "-behavior", [O, a("Go", {"v": 2})])])
    add("action_argument", "Add(k) == x' = x + k\nIf(c, e) == c /\\ e\nNext == If(x = 0, Add(1)) \\/ If(x = 1, Add(2))", [
        ("by_c", 0, "", [O, a("If", {"c": True}, x=1)]), ("by_e", 0, "-behavior", [O, a("If", {"e": True})]), ("by_e_wrong", 20, "", [O, a("If", {"e": False})]), ("inner", 0, "", [O, a("Add", [1]), a("Add", [2], x=3)])])

    # ---- forms
    add("implies", "A(k) == x' = k\nB == x' = 9\nNext == \\/ x = 0 /\\ (x = 0 => A(1))\n        \\/ x = 1 /\\ x' = 4 /\\ (x = 0 => A(4))\n        \\/ x = 4 /\\ x' = 9 /\\ (B => x' = 9)\n        \\/ x = 9 /\\ x' = 1 /\\ (~A(1) => TRUE)", [
        ("right", 0, "", [O, a("A", [1], x=1)]), ("right_wrong", 20, "", [O, a("A", [2])]), ("left_false", 20, "", [O, a("A"), a("A", x=4)]), ("left", 75, "", [O, a("A"), s(x=4), a("B", x=9)]),
        ("denied_twice", 75, "", [O, a("A"), s(x=4), s(x=9), a("A", x=1)]), ("denied_twice_no_step", 20, "", [O, a("A"), s(x=4), s(x=9), a("A", x=2)])])
    add("denied", "A == x' = 1\nB == x' \\in 1..2\nC == x' = 3\nNext == (B /\\ ~A) \\/ C", [
        ("only_denied", 75, "", [O, a("A")]), ("beside", 0, "", [O, a("B", x=2)]), ("beside_wrong", 20, "", [O, a("B", x=1)]), ("other", 0, "", [O, a("C")]), ("unknown", 21, "", [O, a("D")])])
    add("denied_and_used", "A == x' = 1\nB == x' \\in 1..2\nNext == (B /\\ ~A) \\/ (x = 2 /\\ A)", [
        ("there", 0, "", [O, a("B"), a("A", x=1)]), ("not_there", 20, "", [O, a("A", x=1)]), ("not_there_free", 20, "", [O, a("A")])])
    add("all", "Vars == <<x, y>>\nA(i) == x' = [x EXCEPT ![1] = i] /\\ y' = y\nTick(i) == y' > i\nNext == \\/ y = 0 /\\ x' = x /\\ y' \\in 1..4 /\\ (\\A i \\in 1..2 : Tick(i))\n        \\/ y = 3 /\\ (\\A i \\in {7} : A(i))\n        \\/ y = 4 /\\ (\\A i \\in {} : A(i)) /\\ UNCHANGED Vars", [
        ("one", 0, "", [s(y=0), a("Tick", [1], y=3)]), ("two", 0, "", [s(y=0), a("Tick", [2], y=4)]), ("none", 20, "", [s(y=0), a("Tick", [3], y=4)]), ("not_all", 20, "", [s(y=0), a("Tick", [1], y=2)]),
        ("alone", 0, "", [s(y=0), a("Tick", [1], y=3), a("A", [7], x=[7])]), ("empty", 20, "", [s(y=0), a("Tick", [1], y=4), a("A")])], variables="x, y", first="x = <<0>> /\\ y = 0")
    add("function", "Add(k) == x' = x + k\nF == [k \\in 1..2 |-> Add(k)]\nNext == \\/ x < 3 /\\ (\\E i \\in 1..2 : [k \\in 1..2 |-> Add(k)][i])\n        \\/ x = 3 /\\ F[2]\n        \\/ x = 5 /\\ Add(1)", [
        ("hides", 75, "", [O, a("Add", x=1)]), ("no_step", 20, "", [O, a("Add", x=3)]), ("in_definition", 75, "", [s(), s(x=1), s(x=3), a("Add", [2], x=5)]), ("followed", 0, "", [s(), s(x=1), s(x=3), s(x=5), a("Add", [1], x=6)])])
    add("values", "A == x' = 1\nB == x' = 2\nInc(n) == n + 1\nNext == \\/ x = 0 /\\ x' \\in 1..2 /\\ (A <=> x' = 1)\n        \\/ x = 1 /\\ x' = 2 /\\ (IF B THEN TRUE ELSE FALSE)\n        \\/ x = 2 /\\ x' \\in 1..5 /\\ (CASE A -> FALSE [] OTHER -> x' = 5)\n        \\/ x = 5 /\\ x' \\in 1..2 /\\ {A} = {TRUE}\n        \\/ x = 5 /\\ x' = 7 /\\ x' = Inc(6)", [
        ("equal", 75, "", [O, a("A", x=1)]), ("condition", 75, "", [O, s(x=1), a("B")]), ("condition_no_step", 20, "", [O, s(x=1), a("B", x=3)]), ("guard", 75, "", [O, s(x=1), s(x=2), a("A")]),
        ("in_set", 75, "", [O, s(x=1), s(x=2), s(x=5), a("A", x=1)]), ("not_here", 20, "", [O, s(x=1), a("A", x=3)]), ("whole", 0, "", [O, a("Next", x=1)]), ("operator", 21, "", [O, a("Inc")])])
    add("enabled", "A == x < 2 /\\ x' = x + 1\nB == x' = 0\nNext == A \\/ (~ENABLED A /\\ B)", [
        ("a", 0, "", [O, a("A"), a("A"), a("B", x=0)]), ("b_early", 20, "", [O, a("B")]), ("a_late", 20, "", [O, a("A"), a("A"), a("A")])])
    add("boxes", "A == x' = 1\nB == x' \\in 0..2\nC == x' = x\nNext == \\/ x = 0 /\\ [A]_x /\\ y' = 1\n        \\/ x = 1 /\\ <<B>>_x /\\ y' = 2\n        \\/ x = 2 /\\ y = 2 /\\ <<C>>_x /\\ y' = 3\n        \\/ x = 2 /\\ y' = 4 /\\ <<C>>_<<x, y>>", [
        ("box", 0, "", [s(x=0, y=0), a("A", x=1)]), ("box_still", 20, "", [s(x=0, y=0), a("A", x=0)]), ("box_still_unnamed", 0, "", [s(x=0, y=0), s(x=0, y=1)]), ("angle", 0, "", [s(x=0, y=0), a("A"), a("B", x=2)]),
        ("angle_still", 20, "", [s(x=0, y=0), a("A"), a("B", x=1)]), ("angle_never", 20, "", [s(x=0, y=0), a("A"), a("B", x=2), a("C", y=3)]), ("angle_other", 0, "", [s(x=0, y=0), a("A"), a("B", x=2), a("C", y=4)])],
        variables="x, y", first="x = 0 /\\ y = 0")
    add("let", "Next == LET Go(k) == x' = k + x\n            Two == Go(2)\n        IN (\\E k \\in 4..5 : Go(k)) \\/ Two", [
        ("bound", 0, "", [O, a("Go", [5], x=5)]), ("nested", 0, "", [O, a("Go", {"k": 2}, x=2)]), ("name", 0, "", [O, a("Two", x=2)]), ("wrong", 20, "", [O, a("Go", [3])]), ("wrong_name", 20, "", [O, a("Two", x=4)])])
    add("patterns", "Go(k, l) == x' = 10 * k + l\nNext == \\E <<i, j>> \\in {<<1, 2>>, <<3, 4>>}, n \\in 0..1 : Go(i, j + n)", [
        ("first", 0, "", [O, a("Go", [1, 2], x=12)]), ("second", 0, "", [O, a("Go", [3, 5], x=35)]), ("one", 0, "", [O, a("Go", {"k": 3}, x=34)]), ("crossed", 20, "", [O, a("Go", [1, 4])])])
    add("rest_is_named", "A == x' = 1\nB == y' = 2\nLow == x' < 5 /\\ y' < 5\nNext == A /\\ B /\\ Low", [(n, 0, "", [s(x=0, y=0), a(n, x=1, y=2)]) for n in ("A", "B", "Low")] + [("wrong", 20, "", [s(), a("Low", x=2)])], variables="x, y", first="x = 0 /\\ y = 0")

    # ---- names of instances
    act = "---- MODULE M ----\nEXTENDS Naturals\nVARIABLE x\nAct(n) == x' = n\nGo == LET Put(k) == x' = 20 + k IN \\E k \\in 1..2 : Put(k)\n====\n"
    add("replaced", "I == INSTANCE M\nAlt(k) == x' = k + 10\nNext == \\E n \\in 1..3 : I!Act(n)", [
        ("name", 0, "", [O, a("Act", {"n": 2}, x=12)]), ("place", 0, "", [O, a("Act", [2], x=12)]), ("wrong", 20, "", [O, a("Act", {"n": 2}, x=2)]), ("by", 0, "", [O, a("Alt", {"k": 2}, x=12)]), ("path", 21, "", [O, a("I!Act")]), ("param", 21, "", [O, a("Act", {"k": 2})])],
        "CONSTANT I!Act <- Alt\n", files={"M": act})
    add("replaced_in", "I == INSTANCE M\nAlt(k) == x' = k + 10\nNext == \\E n \\in 1..3 : I!Act(n)", [
        ("name", 0, "", [O, a("Act", [2], x=12)]), ("by", 0, "", [O, a("Alt", {"k": 2}, x=12)])], "CONSTANT Act <- [M] Alt\n", files={"M": act})
    add("let_in_instance", "F(p) == INSTANCE M\nNext == \\E p \\in 5..6 : F(p)!Go", [
        ("own", 0, "", [O, a("Put", [2], x=22)]), ("own_name", 0, "", [O, a("Put", {"k": 1}, x=21)]), ("with_p", 20, "", [O, a("Put", [5, 2], x=22)]), ("p_by_name", 21, "", [O, a("Put", {"p": 5})]),
        ("go", 0, "", [O, a("Go", [5], x=22)]), ("go_by_name", 0, "", [O, a("Go", {"p": 6})]), ("go_wrong", 20, "", [O, a("Go", [7])])], files={"M": act})

    # Inside the instance Act has the parameter p too, so passing it on makes a LAMBDA of it.
    add("passed_in_instance", "F(p) == INSTANCE M\nNext == \\E p \\in 5..6 : F(p)!Go", [
        ("act", 0, "-behavior", [O, a("Act", [5, 2], x=7)]), ("act_by_name", 0, "", [O, a("Act", {"p": 6, "n": 2}, x=8)]), ("act_wrong", 20, "", [O, a("Act", [5, 2], x=8)]), ("do", 0, "-behavior", [O, a("Do", {"p": 6, "v": 2}, x=8)]),
        ("do_wrong", 20, "", [O, a("Do", {"p": 5}, x=8)]), ("do_by_place", 75, "", [O, a("Do", [6, "Act", 2], x=8)])],
        files={"M": "---- MODULE M ----\nEXTENDS Naturals\nCONSTANT p\nVARIABLE x\nAct(n) == x' = p + n\nDo(Op(_), v) == Op(v)\nGo == Do(Act, 2)\n====\n"})
    # An instance puts an expression in the place of a variable, so its definitions are opened with that.
    add("opened", "F(k) == INSTANCE M WITH w <- x + k\nNext == (\\E k \\in 1..2 : F(k)!Go) \\/ (x > 9 /\\ F(1)!Case)", [
        ("let", 0, "-behavior", [O, a("Put", [2], x=2)]), ("let_state", 0, "", [O, a("Put"), a("Put", [3], x=9)]), ("go", 0, "", [O, a("Go", [2], x=4)]), ("go_wrong", 20, "", [O, a("Go", [1], x=4)]),
        ("argument", 0, "", [O, a("Set", {"q": 4})]), ("argument_wrong", 20, "", [O, a("Set", {"q": 5})]), ("case", 0, "", [O, *[a("Go", [2]) for _ in range(3)], a("Case")]), ("case_early", 20, "", [O, a("Case")])],
        files={"M": "---- MODULE M ----\nEXTENDS Naturals\nVARIABLES x, w\nSet(q) == x' = q\nGo == LET Put(e) == Set(w * e) IN \\E e \\in 2..3 : Put(e)\nCase == CASE w > 5 -> Set(w) [] OTHER -> Set(0)\n====\n"})
    add("no_next", "Up == x' = x + 1\nTo(k) == x' = k", [("up", 0, "-behavior", [O, a("Up", x=1)]), ("to", 0, "-behavior", [O, a("To", [7], x=7)]), ("next", 21, "", [O, a("Next")]), ("unnamed", 0, "-behavior", [O, s(x=1), s(x=7)])],
        spec="Init /\\ [][Up \\/ To(7)]_x")
    add("let_spec", "To(k) == x' = k", [("go", 0, "", [O, a("Go", x=7)]), ("to", 0, "-behavior", [O, a("To", [7], x=7)]), ("to_wrong", 20, "", [O, a("To", [6])])], spec="LET Go == To(7) IN Init /\\ [][Go]_x")

    # ---- keys that are neither strings nor numbers
    z = lambda text: f'{{"state":{{"x":{text}}}}}\n'
    add("keys", "Next == UNCHANGED x", [
        ("right", 0, "", z(r'{"<<\"a b\">>":1,"<<\"ab\">>":2}')), ("swapped", 20, "", z(r'{"<<\"a b\">>":2,"<<\"ab\">>":1}')), ("spaces", 0, "", z(r'{" << \"a b\" >> ":1,"<<\"ab\">>":2}')),
        ("more_spaces", 20, "", z(r'{"<<\"a  b\">>":1,"<<\"ab\">>":2}')), ("one", 20, "", z(r'{"<<\"ab\">>":1,"...":0}'))], first='x = (<<"a b">> :> 1 @@ <<"ab">> :> 2)')
    add("keys_quoted", "Next == UNCHANGED x", [
        ("right", 0, "", z(r'{"<<\"a\\\" b\", 1>>":1,"<<\"a\\\"b\",1>>":2}')), ("swapped", 20, "", z(r'{"<<\"a\\\" b\", 1>>":2,"<<\"a\\\"b\",1>>":1}')), ("backslash", 20, "", z(r'{"<<\"a\\\\\" b\", 1>>":1,"...":0}'))],
        first=r'x = (<<"a\" b", 1>> :> 1 @@ <<"a\"b", 1>> :> 2)')
    add("keys_words", "Next == UNCHANGED x", [
        ("right", 0, "", z('{"TRUE":1,"FALSE":0}')), ("around", 0, "", z('{" TRUE ":1,"FALSE":0}')), ("parted", 20, "", z('{"T R U E":1,"FALSE":0}')), ("record", 20, "", z('{"TRUE":1,"FALS E":0}'))], first="x = [b \\in BOOLEAN |-> IF b THEN 1 ELSE 0]")

    # ---- numbers and text in JSON
    add("numbers", "Next == x' = x", [
        (f"n_{i:02}", w, "", z(t)) for i, (w, t) in enumerate([(20, "1" + "0" * 100000 + "e-1000000"), (0, "1" + "0" * 100000 + "e-100000"), (20, "1e-100001"), (20, "1e100001"), (0, "0.1e1"), (20, "1e99999999999999999999999"), (20, "1e-99999999999999999999999"),
         (20, "0e-2"), (0, "10e-1"), (0, "1e00000000000000000000000000000"), (0, "0." + "0" * 100000 + "1e100001"), (20, "0." + "0" * 100000 + "1e100002")])], first="x = 1")
    add("zeros", "Next == x' = x", [(f"n_{i}", w, "", z(t)) for i, (w, t) in enumerate([(0, "0e-2"), (0, "0.00"), (0, "-0"), (0, "0e99999999999999999999"), (0, "0e-99999999999999999999"), (20, "1e-99999")])])
    raw = lambda b: b'{"state":{"x":"' + b + b'"}}\n'
    add("text", "Next == x' = x", [
        (f"bad_{i}", 21, "", raw(b)) for i, b in enumerate([b"\xe0\x80\x80", b"\xe0\x9f\xbf", b"\xed\xa0\x80", b"\xed\xbf\xbf", b"\xf4\x90\x80\x80", b"\xf0\x80\x80\x80", b"\xf0\x8f\xbf\xbf", b"\xf5\x80\x80\x80", b"\xc0\x80", b"\xc1\xbf", b"\xe2\x82", b"\x80", b"\\ud83d\\u12"])] + [
        (f"good_{i}", 20, "", raw(b)) for i, b in enumerate([b"\xe0\xa0\x80", b"\xed\x9f\xbf", b"\xee\x80\x80", b"\xf0\x90\x80\x80", b"\xf4\x8f\xbf\xbf", b"\xc2\x80", b"\\ud83d", b"\\ud83dx"])] + [
        ("pair", 0, "", raw(b"\\uD83D\\uDE00")), ("plain", 0, "", raw("\U0001f600".encode())), ("halves", 20, "", raw(b"\\uDE00\\uD83D"))], first='x = "\U0001f600"')

    # ---- what the config says
    many = "\n".join(f"Inv{i} == {'x # 1' if i in (61, 125) else 'x >= 0'}" for i in range(130))
    add("many_invariants", many + "\nNext == x' \\in 1..2", [
        ("last", 12, "", [O, s(x=1)]), ("some", 0, "", [O, s()]), ("none", 0, "", [O, s(x=2)])], "INVARIANTS " + " ".join(f"Inv{i}" for i in range(130)) + "\n")
    add("no_boolean", "Bad == x + 1\nLate == x = 0 \\/ x\nNext == x' = 1", [("first", 255, "", [O])], "INVARIANT Bad\n")
    add("no_boolean_late", "Late == x = 0 \\/ x\nNext == x' = 1", [("kept", 0, "", [O]), ("late", 255, "", [O, s(x=1)])], "INVARIANT Late\n")
    # The first invariant that is false settles it, and a behaviour that broke one stays broken whatever comes later.
    late = "One == x # 1\nLate == IF x = 2 THEN 5 ELSE TRUE\nNext == x' = x + 1 \\/ (x = 0 /\\ x' = 7) \\/ (x = 7 /\\ x' = 2)"
    add("false_then_error", "One == x # 1\nBad == IF x = 1 THEN 5 ELSE TRUE\nNext == x' = 1", [("first", 12, "", [O, s()])], "INVARIANTS One Bad\n")
    add("error_then_false", "One == x # 1\nBad == IF x = 1 THEN 5 ELSE TRUE\nNext == x' = 1", [("first", 255, "", [O, s()])], "INVARIANTS Bad One\n")
    add("broken_then_error", late, [("broken", 12, "", [O, s(x=1), s(x=2)]), ("two_ways", 255, "-hidden 1", [O, s(x=2)]), ("clean", 255, "", [O, s(x=7), s(x=2)])], "INVARIANTS One Late\n")
    beside = "One == x # 1\nLate == IF x = 2 THEN 5 ELSE TRUE\nNext == x' = x + 1 \\/ (x = 0 /\\ x' = 7)"
    add("error_on_a_broken_way", beside, [("beside", 0, "", [O, s(), s()]), ("hidden", 12, "-hidden 1", [O, s(x=2)]), ("later", 12, "-hidden 1", [O, s(x=2), s(x=3)])], "INVARIANTS One Late\n")
    add("error_after_a_broken_way", "One == x # 1\nLate == IF x = 2 THEN 5 ELSE TRUE\nTwo == x # 2\nNext == \\/ x = 0 /\\ x' \\in {1, 7}\n        \\/ x = 1 /\\ x' = 2\n        \\/ x = 7 /\\ x' = 8\n        \\/ x = 8 /\\ x' = 2", [
        ("met_later", 255, "", [O, s(), s(), s(x=2)]), ("not_met", 0, "", [O, s(), s()]), ("broken", 12, "", [O, s(), s(x=2)])], "INVARIANTS One Late Two\n")
    add("view", "View == x > 0\nNext == x' = x + 1", [("two", 0, "", [O, s(x=1), s(x=2)]), ("three", 0, "", [O, s(), s(), s(x=3)]), ("hidden", 0, "-hidden 2", [O, s(x=3)])], "VIEW View\n")
    add("symmetry", "Symm == Permutations({a, b})\nGo(k) == x' = k\nNext == \\E k \\in {a, b} : Go(k)", [
        ("a", 0, "", [O, a("Go", ["a"], x="a")]), ("b", 0, "", [O, a("Go", ["b"], x="b")]), ("a_b", 0, "", [O, s(x="a"), s(x="b")]), ("free", 0, "", [O, s(), s(x="b")])], "CONSTANTS a = a b = b\nSYMMETRY Symm\n", constants="CONSTANTS a, b\n")
    add("names_in_config", "Next == x' = 1", [("alias", 151, "", [O])], "ALIAS Nope\n")
    add("names_in_config_2", "Next == x' = 1", [("postcondition", 151, "", [O])], "POSTCONDITION Nope\n")
    add("property", "Up == [][x' > x]_x\nSmall == [](x < 2)\nNext == x' \\in 0..2", [("down", 0, "", [O, s(x=2), s(x=1)]), ("mismatch", 20, "", [O, s(x=5)])], "PROPERTIES Up Small\n")

    # ---- entries of the log, and a first observation without an action
    add("entries", "Up(k) == x' = x + k\nNext == Up(1)", [
        ("orphan", 21, "", [O, {"params": [1]}, s(x=1)]), ("orphan_state", 21, "", [O, {"params": [1], "state": {"x": 1}}]), ("orphan_null", 0, "", [O, {"params": None}, s(x=1)]), ("orphan_empty", 21, "", [O, {"params": {}}]),
        ("twice", 21, "", '{"state":{"x":0}}\n{"action":"Up","params":{"k":1,"k":1}}\n'), ("twice_other", 21, "", '{"state":{"x":0}}\n{"action":"Up","params":{"k":1,"k":2}}\n'),
        ("others", 0, "", [O, {"event": "Up", "vars": {"x": 7}}, {}, s(x=1)]), ("only_others", 21, "", [{"event": "Up"}])])
    add("first", "Up == x' = x + 1\nNext == Up", [
        ("plain", 0, "", [s(x=0)]), ("no_step", 20, "", [s(x=1)]), ("hidden_0", 0, "-hidden 2", [s(x=0)]), ("hidden_1", 0, "-hidden 2", [s(x=1)]), ("hidden_2", 0, "-hidden 2", [s(x=2)]), ("hidden_3", 20, "-hidden 2", [s(x=3)]),
        ("action_0", 20, "-hidden 2", [a("Up", x=0)]), ("action_1", 0, "-hidden 2", [a("Up", x=1)]), ("action_3", 0, "-hidden 2", [a("Up", x=3)]), ("action_4", 20, "-hidden 2", [a("Up", x=4)]), ("second", 20, "-hidden 1", [s(x=1), s(x=1)]), ("second_look", 0, "-hidden 1 -stutter", [s(x=1), s(x=1)]),
        ("limit", 22, "-hidden 1 -limit 1", [O, s(x=1)]), ("limit_enough", 0, "-hidden 1 -limit 2", [O, s(x=1)])])
    return out + reviewed()


def reviewed():
    """The cases of the review of 2026-12-23, as the reviewer wrote them."""
    return [
        ('01-same-name-object-params', {'M1': "---- MODULE M1 ----\nEXTENDS Naturals\nVARIABLE x\nStep(a) == x' = a\n====\n", 'M2': "---- MODULE M2 ----\nEXTENDS Naturals\nVARIABLE x\nStep(b) == x' = 10 + b\n====\n", 'T': '---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nI1 == INSTANCE M1\nI2 == INSTANCE M2\nInit == x = 0\nNext == I1!Step(1) \\/ (x = 99 /\\ I2!Step(99))\nSpec == Init /\\ [][Next]_x\n====\n'},
         S, [('review', 20, '', b'{"state": {"x": 0}}\n{"action": "Step", "params": {"b": 99}, "state": {"x": 1}}\n')]),
        ('01b-same-name-sibling-lets', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = 0\nNext == (LET Step(a) == x' = a IN Step(1))\n     \\/ (LET Step(b) == x' = 10 + b IN x = 99 /\\ Step(99))\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 20, '', b'{"state": {"x": 0}}\n{"action": "Step", "params": {"b": 99}, "state": {"x": 1}}\n')]),
        ('02-array-vs-large-int-segfault', {'T': '---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = 10000000 \\/ x = {}\nNext == UNCHANGED x\nSpec == Init /\\ [][Next]_x\n====\n'},
         S, [('review', 0, '', b'{"state": {"x": []}}\n')]),
        ('03-ho-show-params-segfault', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLES x, y\nAdd(a) == x < 3 /\\ x' = x + a\nDo(Op(_), v) == Op(v) /\\ UNCHANGED y\nInit == x = 0 /\\ y = 0\nNext == Do(Add, 3)\nSpec == Init /\\ [][Next]_<<x, y>>\n====\n"},
         S, [('review', 20, '', b'{"state": {"x": 0, "y": 0}}\n{"action": "Do", "params": [3]}\n')]),
        ('03b-ho-behavior-segfault', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLES x, y\nAdd(a) == x < 3 /\\ x' = x + a\nDo(Op(_), v) == Op(v) /\\ UNCHANGED y\nInit == x = 0 /\\ y = 0\nNext == Do(Add, 3)\nSpec == Init /\\ [][Next]_<<x, y>>\n====\n"},
         S, [('review', 0, '-behavior', b'{"state": {"x": 0, "y": 0}}\n{"action": "Do", "params": {"v": 3}, "state": {"x": 3, "y": 0}}\n')]),
        ('04-case-no-other-false-conforms', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nA == x' = 1\nInit == x = 0\nNext == (CASE x = 1 -> A) \\/ A\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 255, '', b'{"state": {"x": 0}}\n{"action": "A", "state": {"x": 1}}\n')]),
        ('04b-case-no-other-false-mismatch', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nA == x' = 1\nInit == x = 0\nNext == CASE x = 1 -> A\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 255, '', b'{"state": {"x": 0}}\n{"action": "A"}\n')]),
        ('05-mutual-recursion-cycle', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nRECURSIVE A(_), B(_), C(_)\nTarget == x' = 1\nC(n) == B(n)\nB(n) == (n > 0 /\\ A(n - 1)) \\/ (n = 0 /\\ Target)\nA(n) == C(n)\nInit == x = 0\nNext == (x = 99 /\\ C(1)) \\/ A(1)\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 0, '', b'{"state": {"x": 0}}\n{"action": "Target", "state": {"x": 1}}\n')]),
        ('06-eager-param-eval-cbn', {'T': "---- MODULE T ----\nEXTENDS Naturals, Sequences\nVARIABLES x, q\nAct(v, flag) == (flag => q # <<>>) /\\ x' = v /\\ UNCHANGED q\nInit == x = 0 /\\ q = <<>>\nNext == Act(Head(q), TRUE) \\/ Act(0, FALSE)\nSpec == Init /\\ [][Next]_<<x, q>>\n====\n"},
         S, [('review', 0, '', b'{"state": {"x": 0}}\n{"action": "Act", "params": [0, false], "state": {"x": 0}}\n')]),
        ('07-key-spaces-inside-strings', {'T': '---- MODULE T ----\nEXTENDS Naturals, Sequences, TLC\nVARIABLE z\nInit == z = (<<"a b">> :> 1 @@ <<"ab">> :> 2)\nNext == UNCHANGED z\nSpec == Init /\\ [][Next]_z\n====\n'},
         S, [('review', 20, '', b'{"state": {"z": {"<<\\"a b\\">>": 2, "<<\\"ab\\">>": 1}}}\n')]),
        ('08-higher-order-wrapper-missing', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nAdd(a) == x < 3 /\\ x' = x + a\nDo(Op(_), v) == Op(v)\nInit == x = 0\nNext == Do(Add, 1)\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 0, '', b'{"state": {"x": 0}}\n{"action": "Do", "state": {"x": 1}}\n')]),
        ('09a-implies-passed-op', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nAdd(a) == x' = x + a\nCombine(Op(_, _), a, b) == Op(a, b)\nInit == x = 0\nNext == x = 0 /\\ Combine(=>, x = 0, Add(1))\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 0, '', b'{"state": {"x": 0}}\n{"action": "Add", "params": [1], "state": {"x": 1}}\n')]),
        ('09b-const-path-override-name', {'M': "---- MODULE M ----\nEXTENDS Naturals\nVARIABLE x\nAct(n) == x' = n\n====\n", 'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nI == INSTANCE M\nAlt(n) == x' = n + 10\nInit == x = 0\nNext == \\E n \\in 1..3 : I!Act(n)\nSpec == Init /\\ [][Next]_x\n====\n"},
         S + 'CONSTANT I!Act <- Alt\n', [('review', 0, '', b'{"state": {"x": 0}}\n{"action": "Act", "params": {"n": 2}, "state": {"x": 12}}\n')]),
        ('10a-json-number-exp-truncation', {'T': '---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = 1\nNext == UNCHANGED x\nSpec == Init /\\ [][Next]_x\n====\n'},
         S, [('review', 20, '', b'{"state":{"x":1' + b'0' * 100000 + b'e-1000000}}\n')]),
        ('10b-json-invalid-utf8-accepted', {'T': '---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = "a"\nNext == UNCHANGED x\nSpec == Init /\\ [][Next]_x\n====\n'},
         S, [('review', 21, '', b'{"state":{"x":"\xed\xa0\x80"}}\n')]),
        ('10c-over-60-invariants-wrong-name', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = 0\nNext == x' = 1\nSpec == Init /\\ [][Next]_x\n" + "".join(f"Inv{i} == x {'>= 0' if i < 61 else '# 1'}\n" for i in range(62)) + "====\n"},
         S + "".join(f"INVARIANT Inv{i}\n" for i in range(62)), [('review', 12, '', b'{"state": {"x": 0}}\n{"state": {"x": 1}}\n')]),
        ('10d-orphan-params-ignored', {'T': "---- MODULE T ----\nEXTENDS Naturals\nVARIABLE x\nInit == x = 0\nNext == x < 3 /\\ x' = x + 1\nSpec == Init /\\ [][Next]_x\n====\n"},
         S, [('review', 21, '', b'{"state": {"x": 0}}\n{"params": [1]}\n{"state": {"x": 1}}\n')]),
    ]


def outputs():
    """(spec, log, what the output has to say, what -json has to say by key)"""
    return [
        ("10c-over-60-invariants-wrong-name", "review", "Invariant Inv61 is violated", {"name": "Inv61"}),
        ("many_invariants", "last", "Invariant Inv61 is violated", {"name": "Inv61"}),
        ("many_invariants", "some", "Invariant Inv125 is violated in 1 of the 2 states", {}),
        ("property", "down", "Not checked: PROPERTIES Up, Small\n", {"notChecked": ["Up", "Small"]}),
        ("property", "mismatch", "Not checked: PROPERTIES Up, Small\n", {"notChecked": ["Up", "Small"]}),
        ("entries", "others", '2 entries of the trace left out for having neither an "action" nor a "state"; the first one, at line 2, has the keys "event", "vars".', {"ignored": 2}),
        ("entries", "only_others", '1 entry of the trace left out for having neither an "action" nor a "state"; the first one, at line 1, has the key "event".', {"ignored": 1}),
        ("replaced", "path", "Its actions are: Next, Act, Alt.", {}),
        ("values", "operator", "Its actions are: Next.", {}),
        ("denied", "only_denied", "unsupported: whether a step is one of A,", {}),
        ("function", "hides", "of module T", {}),
        ("passed", "by_name", "<Keep(Add,3) line ", {}),
        ("passed", "lambda", "<Do(LAMBDA,20) line ", {}),
        ("primed_argument", "fits", "<Go(3) line ", {}),
        ("lazy", "not_asked", "<Skip(_) line ", {}),
    ]
