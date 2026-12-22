---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE q
Sym == Permutations(P)
Init == q = [p \in P |-> <<>>]
Next == \E p, r \in P : Len(q[p]) < 2 /\ (\A s \in P : s # p => Len(q[s]) < 2) /\ q' = [q EXCEPT ![p] = Append(@, r)]
====
