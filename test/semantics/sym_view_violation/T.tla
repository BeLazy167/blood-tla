---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y, n
Sym == Permutations(P)
V == <<x, n>>
Init == x = none /\ y = none /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ x' \in P /\ y' \in P
Inv == ~(n = 3 /\ x = y)
====
