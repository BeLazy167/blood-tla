---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE r
Sym == Permutations(P)
Init == r = [owner |-> none, seen |-> {}, n |-> 0]
Next == \/ \E p \in P : r.owner = none /\ r' = [r EXCEPT !.owner = p, !.seen = @ \cup {p}]
        \/ r.owner # none /\ r.n < 3 /\ r' = [r EXCEPT !.owner = none, !.n = @ + 1]
====
