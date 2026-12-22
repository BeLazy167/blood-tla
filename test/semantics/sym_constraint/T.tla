---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES s, o
Sym == Permutations(P)
Init == s = [p \in P |-> 0] /\ o = none
Next == \/ \E p \in P : o = none /\ o' = p /\ s' = s
        \/ \E p \in P : o = p /\ s' = [s EXCEPT ![p] = @ + 1] /\ o' = none
Con == \A p \in P : s[p] < 2
Inv == \A p \in P : s[p] < 3
====
