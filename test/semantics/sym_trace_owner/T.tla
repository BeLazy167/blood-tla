---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES s, o
Sym == Permutations(P)
Init == s = [p \in P |-> 0] /\ o \in P
Next == \E p \in P : p # o /\ s' = [s EXCEPT ![p] = @ + 1] /\ o' = p
Inv == \E p \in P : s[p] = 0
====
