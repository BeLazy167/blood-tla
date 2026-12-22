---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [[n \in Nat |-> x] EXCEPT ![x] = 0]
Init == x = 1
Next == x < 4 /\ x' = x + 1
Inv == F[2] < 3 /\ F[x] = 0
====
