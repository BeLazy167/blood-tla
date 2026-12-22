---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = [s \in SUBSET {1} |-> 1..2]
Next == UNCHANGED x
Inv == TRUE
====
