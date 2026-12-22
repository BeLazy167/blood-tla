---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES q, r
Pairs == P \X (1..6)
Sym == Permutations(P)
Init == q = <<>> /\ r = {}
Next == \/ Cardinality(r) < 2 /\ \E x \in Pairs : r' = r \cup {x} /\ q' = q
        \/ r # {} /\ Len(q) < 2 /\ q' = Append(q, r) /\ r' = {}
Small == Len(q) < 2 \/ r = {}
====
