---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES m, n
Sym == Permutations(P)
Init == m = {} /\ n = 0
Next == \E p \in P, s \in SUBSET P, k \in 0..9 : n < 2 /\ k \in {n, 9} /\ n' = n + 1 /\ m' = m \cup {[from |-> p, to |-> s, vote |-> [i \in 1..k |-> p]]}
====
