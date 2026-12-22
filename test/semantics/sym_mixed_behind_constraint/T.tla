---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == Permutations(P)
Init == x = [p \in P |-> 0]
Next == \/ x' = [x EXCEPT ![a] = "s"]
        \/ x' = [x EXCEPT ![b] = 1]
Con == x[a] \in {0, 1}
====
