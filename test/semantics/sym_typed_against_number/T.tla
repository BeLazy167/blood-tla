---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLE x
Init == x = [p \in P |-> 0]
Next == \/ x' = [x EXCEPT ![A_1] = A_2]
        \/ x' = [x EXCEPT ![A_2] = 1]
====
