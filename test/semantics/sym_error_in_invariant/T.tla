---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, n
Sym == Permutations(P)
Init == x \in P /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ x' = (IF x = a THEN b ELSE a)
Inv == n < 3 \/ n = "x"
====
