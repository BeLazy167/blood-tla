---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [i \in {0, 1} |-> 1] \notin Int \X Int
====
