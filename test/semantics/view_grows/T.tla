---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, n
V == n * n
Init == x \in P /\ n = 0
Next == n < 40 /\ n' = n + 3 /\ x' \in P
====
