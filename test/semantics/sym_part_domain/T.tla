---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE f
Sym == Permutations(P)
Init == \E p \in P : f = [x \in {p} |-> 0]
Next == \/ \E p \in P \ DOMAIN f : f' = [x \in DOMAIN f \cup {p} |-> 1]
        \/ \E p \in DOMAIN f : f[p] < 2 /\ f' = [f EXCEPT ![p] = @ + 1]
====
