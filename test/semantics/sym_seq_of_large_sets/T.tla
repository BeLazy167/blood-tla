---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE q
Pairs == P \X (1..4)
Sym == Permutations(P)
Init == q = <<>>
Next == \E x, y \in Pairs : Len(q) < 2 /\ q' = Append(q, {x, y})
====
