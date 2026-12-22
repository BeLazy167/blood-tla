---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x \in {1, 2, 3}
Next == UNCHANGED x
Inv == (CHOOSE n \in {1, "a"} : n = 1) = 1
====
