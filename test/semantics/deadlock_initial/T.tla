---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in {1, 2}
Next == x = 1 /\ x' = 1
====
