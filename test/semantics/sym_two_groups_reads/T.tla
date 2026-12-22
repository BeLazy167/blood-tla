---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P) \cup Permutations(Q)
Init == x = none /\ y = none
Next == (x' \in P /\ y' = y) \/ (y' \in Q /\ x' = x) \/ (x' = none /\ y' = none)
====
