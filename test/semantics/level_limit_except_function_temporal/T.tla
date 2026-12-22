---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == [([](x = 0)) EXCEPT ![1] = 1]
Inv == TRUE
====
