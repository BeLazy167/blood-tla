---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, vt, vf, vr, vs, ve
Df == <<x>>
Dg == [i \in {7, 8} |-> x]
Ds(a) == <<a>>
Ct == <<1, 2>>
Cg == [i \in {7, 8} |-> 1]
Cr == [a |-> 1]
De == {x}
Ce == {1, 2}
Init == x \in {0, 1, 2} /\ vt = <<x>> /\ vf = [i \in {7, 8} |-> x] /\ vr = [a |-> x] /\ vs = [i \in 1..2 |-> x] /\ ve = {x}
Next == UNCHANGED <<x, vt, vf, vr, vs, ve>>
Inv == (CHOOSE t \in SUBSET {x} : t # {}) \subseteq {"a"}
====
