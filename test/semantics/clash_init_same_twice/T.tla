---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x \in {1, 2, 3}
Next == UNCHANGED x
Inv == LET s == {1, "a"} IN s = s
====
