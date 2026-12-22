---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, none
VARIABLES s, owner
Init == s = [p \in P |-> 0] /\ owner = none
Next == \/ \E p \in P : owner = none /\ owner' = p /\ s' = s
        \/ \E p \in P : owner = p /\ s' = [s EXCEPT ![p] = @ + 1] /\ owner' = none
Sym == Permutations(P)
Inv == \E p \in P : s[p] = 0
Small == \A p \in P : s[p] < 3
====
