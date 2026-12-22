---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == ENABLED (x = 1 /\ x' = 5) /\ x = 1
Next == x < 3 /\ x' = x + 1
Inv == TRUE
====
