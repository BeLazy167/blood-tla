---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES f, g
Sym == Permutations(P)
Init == f = [p \in P |-> 0] /\ g = [p \in P |-> 0]
Next == \E p \in P, k \in 1..3 : \/ f[p] = 0 /\ f' = [f EXCEPT ![p] = k * 1000000] /\ g' = g
                                 \/ f[p] # 0 /\ g[p] = 0 /\ g' = [g EXCEPT ![p] = f[p] + k] /\ f' = f
====
