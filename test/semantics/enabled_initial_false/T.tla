---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1 /\ ENABLED (x' = 1 /\ x' = 2)
Next == x < 3 /\ x' = x + 1
Inv == TRUE
====
