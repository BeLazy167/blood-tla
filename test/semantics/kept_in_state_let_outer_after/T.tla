---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == LET a == x IN x' = 2 /\ (ENABLED (a = 2 /\ x' = 9))' /\ a = 1
Inv == x = 1
====
