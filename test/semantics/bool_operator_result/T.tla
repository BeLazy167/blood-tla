---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P(i) == i
Init == x = 0
Next == UNCHANGED x
Inv == P(0)
====
