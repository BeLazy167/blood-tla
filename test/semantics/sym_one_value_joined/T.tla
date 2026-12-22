---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLES f, g, h
Init == f = [p \in P |-> IF p = a THEN 9 ELSE 0] /\ g = [p \in P |-> IF p = a THEN {7, 8} ELSE {}] /\ h = [p \in P |-> IF p = a THEN <<5, 6, 7>> ELSE <<>>]
Next == \/ f' = [f EXCEPT ![b] = (@ + 1) % 4] /\ UNCHANGED <<g, h>>
        \/ \E i \in 0..2 : g' = [g EXCEPT ![b] = @ \cup {i}] /\ UNCHANGED <<f, h>>
        \/ Len(h[b]) < 2 /\ h' = [h EXCEPT ![b] = Append(@, Len(@))] /\ UNCHANGED <<f, g>>
====
