---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == IF TRUE THEN [n \in Nat |-> x] ELSE [n \in Nat |-> 0]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[1] = 1
====
