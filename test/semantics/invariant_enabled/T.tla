---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Up == x < 3 /\ x' = x + 1
Next == Up \/ (x = 3 /\ x' = 3)
Inv == ENABLED Up
====
