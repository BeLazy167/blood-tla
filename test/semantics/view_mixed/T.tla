---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, n
V == IF n = 1 THEN "one" ELSE IF n = 2 THEN {x} ELSE n
Init == x \in P /\ n = 0
Next == n < 5 /\ n' = n + 1 /\ x' \in P
====
