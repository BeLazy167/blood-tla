---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES pc, lock
Sym == Permutations(P)
Init == pc = [p \in P |-> "out"] /\ lock = none
Try(p) == pc[p] = "out" /\ pc' = [pc EXCEPT ![p] = "try"] /\ lock' = lock
In(p) == pc[p] = "try" /\ lock = none /\ pc' = [pc EXCEPT ![p] = "in"] /\ lock' = p
Leave(p) == pc[p] = "in" /\ pc' = [pc EXCEPT ![p] = "out"] /\ lock' = none
Next == \E p \in P : Try(p) \/ In(p) \/ Leave(p)
Mutex == \A p, q \in P : pc[p] = "in" /\ pc[q] = "in" => p = q
====
