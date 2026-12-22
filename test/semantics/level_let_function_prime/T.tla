---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [n \in Nat |-> x]
A == F'[0] = 2 \/ x # 1
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == A \/ TRUE
====
