---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == LET a == x IN ENABLED (a = 1 /\ x' = 3 /\ (ENABLED (a = 3 /\ x' = 9))') /\ x' = 2 /\ a = 1
Inv == x = 1
====
