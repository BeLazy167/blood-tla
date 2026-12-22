---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Perm(s) == IF Cardinality(s) > 1 THEN Permutations(s) ELSE {}
Sym == Perm(P) \cup Perm(Q)
Init == x \in P \X Q
Next == x' \in P \X Q
====
