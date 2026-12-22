---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [[n \in Nat |-> x] EXCEPT ![0] = 7]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[1] = 1
====
