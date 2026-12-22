---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P) \cup Permutations(Q)
Init == x = [p \in P |-> 0] /\ y \in Q
Next == \E p \in P : x[p] < 2 /\ x' = [x EXCEPT ![p] = @ + 1] /\ y' \in Q
====
