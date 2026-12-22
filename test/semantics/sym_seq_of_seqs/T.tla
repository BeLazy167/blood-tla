---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE q
Sym == Permutations(P)
Init == q = <<>>
Next == \/ Len(q) < 2 /\ \E p \in P : q' = Append(q, <<p>>)
        \/ q # <<>> /\ Len(q[1]) < 2 /\ \E p \in P : q' = [q EXCEPT ![1] = Append(@, p)]
====
