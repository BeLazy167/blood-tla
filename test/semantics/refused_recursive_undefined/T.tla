---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE P(_)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
