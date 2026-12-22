---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == Permutations(P)
Init == x = {}
Next == \E p, q \in P : Cardinality(x) < 3 /\ x' = x \cup {<<p, q>>}
====
