---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P)
Init == x = {} /\ y \in P
Next == \/ \E p \in P \ x : x' = x \cup {p} /\ y' = y
        \/ y' \in x /\ x' = x \ {y}
====
