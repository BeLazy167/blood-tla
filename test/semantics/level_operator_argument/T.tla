---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Id(f) == f
F == Id([n \in Nat |-> n + x])
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[0] = 1
====
