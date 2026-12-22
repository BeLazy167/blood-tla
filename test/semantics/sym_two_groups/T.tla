---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES x, y
Sym == Permutations(P) \cup Permutations(Q)
Init == x = [p \in P |-> none] /\ y = {}
Next == \E p \in P, q \in Q : x[p] # q /\ x' = [x EXCEPT ![p] = q] /\ y' = y \cup {<<p, q>>}
Small == Cardinality(y) < 4
====
