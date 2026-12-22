---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT C
D == 4
O1(a) == 5
O2(a, b) == 6
Init == x = 0
Next == UNCHANGED x
Inv == C = {TRUE, FALSE}
====
