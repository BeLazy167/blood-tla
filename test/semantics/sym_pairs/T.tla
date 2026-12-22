---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE f
Sym == Permutations(P)
Init == f = [x \in P \X P |-> FALSE]
Next == \E p, q \in P : p # q /\ f' = [f EXCEPT ![p, q] = ~@]
====
