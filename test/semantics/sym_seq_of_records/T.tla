---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE q
Sym == Permutations(P)
Init == q = <<>>
Next == \/ \E p \in P, k \in 0..1 : Len(q) < 3 /\ q' = Append(q, [who |-> p, n |-> k])
        \/ q # <<>> /\ q' = Tail(q)
====
