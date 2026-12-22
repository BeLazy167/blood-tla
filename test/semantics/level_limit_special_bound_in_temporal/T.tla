---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Thing == \E n \in {x'} : [](n = x)
Inv == TRUE
====
