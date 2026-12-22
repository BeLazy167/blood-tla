---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [[n \in 1..3 |-> 0] EXCEPT ![1] = x]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[1] = 1
====
