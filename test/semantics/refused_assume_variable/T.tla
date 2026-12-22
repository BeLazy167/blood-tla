---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
ASSUME x = 0
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
