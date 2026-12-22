---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [n \in Nat |-> [m \in Nat |-> n + m + x]]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[0][0] = 1
====
