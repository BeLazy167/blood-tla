---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P
VARIABLES s, last
Init == s = [p \in P |-> 0] /\ last \in P
Next == \E p \in P : s[p] < 2 /\ s' = [s EXCEPT ![p] = @ + 1] /\ last' = p
Sym == Permutations(P)
TypeOK == last \in P
====
