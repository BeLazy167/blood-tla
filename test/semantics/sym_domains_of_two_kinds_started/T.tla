---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLE x
Init == x = [p \in P |-> IF p = a THEN [i \in {7} |-> 0] ELSE [k |-> 0]]
Next == UNCHANGED x
====
