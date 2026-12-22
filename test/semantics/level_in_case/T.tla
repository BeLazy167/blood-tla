---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == CASE FALSE -> [n \in Nat |-> 0] [] OTHER -> [n \in Nat |-> x]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[1] = 1
====
