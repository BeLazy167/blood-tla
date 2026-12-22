---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES q, r
Sym == Permutations(P)
Init == q = <<>> /\ r = <<>>
Next == \/ Len(r) < 5 /\ \E p \in P : r' = Append(r, p) /\ q' = q
        \/ Len(q) < 1 /\ Len(r) > 2 /\ q' = Append(q, r) /\ r' = <<>>
Small == r \in [1..Len(r) -> P] /\ Len(r) < 6 /\ (q = <<>> \/ Len(r) < 3)
====
