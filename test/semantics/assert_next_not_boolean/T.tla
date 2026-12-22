---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == Assert(3, 1) /\ x' = 1
Inv == TRUE
====
