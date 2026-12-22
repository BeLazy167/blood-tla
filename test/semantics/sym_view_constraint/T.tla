---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P)
V == y
Init == x \in P /\ y = 0
Next == y' = y + 1 /\ x' \in P
Con == x # a
Inv == y < 3
====
