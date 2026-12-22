---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [n \in Nat |-> n + x]
C == F'[0] < 4
Init == x = 1
Next == x' = x + 1
Inv == x < 9
====
