---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE q
Sym == Permutations(P)
Init == q = <<>>
Next == \E s \in SUBSET P : \/ Len(q) < 2 /\ q' = Append(q, s)
                            \/ q # <<>> /\ q' = <<s>>
====
