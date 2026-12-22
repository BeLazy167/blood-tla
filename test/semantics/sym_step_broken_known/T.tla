---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, n
Sym == Permutations(P)
Init == x = none /\ n = 0
Next == n' = (n + 1) % 3 /\ x' \in P
Prop == [][~(x = b /\ x' = a /\ n' = 0)]_<<x, n>>
====
