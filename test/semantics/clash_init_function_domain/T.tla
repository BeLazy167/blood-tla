---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x \in {1, 2, 3}
Next == UNCHANGED x
Inv == [n \in {1, "a"} |-> 3][1] = 3
====
