---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P)
Init == x \in P /\ y = 0
Next == x # a /\ y' = y + 1 /\ x' = x
Con == x # a
Inv == y < 2
====
