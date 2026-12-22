---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES f, m
Sym == Permutations(P)
Init == f = [p \in P |-> {}] /\ m = {}
Next == \E p, q \in P, k \in 0..6 : Cardinality(m) < 2 /\ f' = [f EXCEPT ![p] = @ \cup {<<q, [i \in 1..k |-> p]>>}] /\ m' = m \cup {[from |-> q, vote |-> [i \in 1..k |-> p]]}
====
