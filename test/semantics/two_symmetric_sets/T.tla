---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q
VARIABLE f
Init == f = [p \in P |-> {}]
Next == \E p \in P, q \in Q : f' = [f EXCEPT ![p] = @ \cup {q}]
Sym == Permutations(P) \cup Permutations(Q)
====
