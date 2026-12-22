---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ \E i \in {1, 2} : i > 0
Inv == x < 2
====
