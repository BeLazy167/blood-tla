---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLE q
Init == q = [p \in P |-> <<>>]
Next == \E p \in P : Len(q[p]) < 11 /\ q' = [q EXCEPT ![p] = Append(@, (Len(@) * 17 + 3) % 200)]
Inv == \A p \in P : Len(q[p]) < 12 /\ \A i \in DOMAIN q[p] : q[p][i] \in 0..199
====
