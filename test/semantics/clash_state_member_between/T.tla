---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x = 1
Next == x' = 2 /\ 2 \in {x, 2, "a"}
Inv == TRUE
====
