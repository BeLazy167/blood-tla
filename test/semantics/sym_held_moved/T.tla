---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE f
Sym == Permutations(P)
Init == f = [p \in P |-> <<>>]
Next == \E p, q \in P : \/ f[p] = <<>> /\ f' = [f EXCEPT ![p] = [who |-> q, n |-> 1]]
                        \/ f[p] # <<>> /\ f' = [f EXCEPT ![p] = {q, p}]
Two == TRUE
====
