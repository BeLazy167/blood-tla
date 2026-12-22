---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
ASSUME 1 + 1 = 3
VARIABLE x
Init == x = 0
Next == x' = x
====
