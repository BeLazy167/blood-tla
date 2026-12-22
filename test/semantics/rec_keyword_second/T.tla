---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
ASSUME PrintT(<<[a |-> 1, IF |-> 2]>>)
====
