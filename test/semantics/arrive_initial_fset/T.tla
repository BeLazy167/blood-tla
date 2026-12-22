---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = [1 -> {}]
Next == UNCHANGED x
Inv == TRUE
====
