---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x = 1
Next == x' = 2 /\ [n \in {x, "a"} |-> 3][1] = 3
Inv == TRUE
====
