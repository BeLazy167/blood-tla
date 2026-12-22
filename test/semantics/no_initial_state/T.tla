---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in {1, 2} /\ x > 5
Next == x' = x
====
