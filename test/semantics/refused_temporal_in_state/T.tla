---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A == ([]TRUE)'
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
