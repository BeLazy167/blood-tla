---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A == (x' = 1)'
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
