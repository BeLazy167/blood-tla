---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
R == [a |-> 0, a |-> 1]
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
