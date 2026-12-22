---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = [i \in {1, 2} |-> {i, "a"}]
Next == UNCHANGED x
Inv == TRUE
====
