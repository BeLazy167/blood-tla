---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES s, last
Sym == Permutations(P)
Init == s = [p \in P |-> 0] /\ last = none
Next == \E p \in P : s[p] < 2 /\ s' = [s EXCEPT ![p] = @ + 1] /\ last' = p
Inv == last \in P \cup {none}
====
