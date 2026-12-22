---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES m, n
Sym == Permutations(P)
Init == m = {} /\ n = [p \in P |-> 0]
Send(p) == n[p] < 2 /\ n' = [n EXCEPT ![p] = @ + 1] /\ m' = m \cup {[from |-> p, num |-> n[p]]}
Get(p) == \E x \in m : x.from # p /\ m' = m \ {x} /\ n' = n
Next == \E p \in P : Send(p) \/ Get(p)
====
