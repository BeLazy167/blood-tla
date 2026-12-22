---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x < 2
A == [y |-> [s \in SUBSET {1} |-> x], z |-> {s \in SUBSET {1} : TRUE}]
====
