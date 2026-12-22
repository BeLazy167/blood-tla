---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES n, x
Sym == Permutations(P)
Init == n = [p \in P |-> IF p = a THEN 0 ELSE IF p = b THEN 1 ELSE 2] /\ x = [p \in P |-> IF p = a THEN "s" ELSE 0]
Next == n[a] < 3 /\ n' = [n EXCEPT ![a] = 3] /\ x' = x
====
