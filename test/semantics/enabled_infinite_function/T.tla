---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [n \in Nat |-> n + x]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ENABLED (x' = 9 /\ F'[0] = 9 /\ F[0] = x)
====
