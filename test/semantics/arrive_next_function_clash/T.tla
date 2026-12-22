---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = [i \in {1, 2} |-> {i, "a"}]
Inv == TRUE
====
