---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x /\ (UNCHANGED x \/ TRUE)
Inv == x < 2
====
