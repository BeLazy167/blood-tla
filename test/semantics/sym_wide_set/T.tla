---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE m
Sym == Permutations(P)
Init == m = {}
Next == \E p \in P, k \in 0..30 : Cardinality(m) < 2 /\ m' = m \cup {[from |-> p, n |-> k]}
====
