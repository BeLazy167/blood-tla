---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLE x
Init == x = [p \in P |-> 0]
Next == \E p \in P : \/ x[p] = 0 /\ x' = [x EXCEPT ![p] = [k |-> 0]]
                     \/ x[p] # 0 /\ x' = [q \in P |-> IF q = p THEN x[p] ELSE [i \in {7} |-> 0]]
====
