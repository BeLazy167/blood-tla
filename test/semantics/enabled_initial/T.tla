---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {1, 2} /\ ENABLED (x < 2 /\ x' = 5)
Next == x < 3 /\ x' = x + 1
Inv == TRUE
====
