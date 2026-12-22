---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == [n \in {[](x = 0)} |-> 1]
Inv == TRUE
====
