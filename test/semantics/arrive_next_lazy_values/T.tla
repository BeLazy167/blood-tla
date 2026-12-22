---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = [s \in SUBSET {1} |-> 1..2]
Inv == TRUE
====
