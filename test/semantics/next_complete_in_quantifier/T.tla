---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == \E i \in {1, 2} : x < 3 /\ x' = x + 1 /\ (i = 1 \/ i < 3)
Inv == x < 2
====
