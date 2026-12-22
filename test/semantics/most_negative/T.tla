---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = -2147483647
Next == x > -2147483647 - 1 /\ x' = x - 1
====
