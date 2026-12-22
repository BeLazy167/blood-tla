---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE f
Sym == Permutations(P)
Init == f = [x \in {a, b} |-> 0]
Next == \E p \in {a, b} : f[p] < 2 /\ f' = [f EXCEPT ![p] = @ + 1]
====
