---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [s \in SUBSET {1} |-> 1 \div 0] \notin {}
====
