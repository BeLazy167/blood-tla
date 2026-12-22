---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, n
Sym == Permutations(P)
vars == <<x, n>>
Init == x = none /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ x' \in P
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == [][n' > n]_vars
====
