---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == IF Cardinality(P) > 1 THEN Permutations(P) ELSE {}
Init == x \in P
Next == x' \in P
====
