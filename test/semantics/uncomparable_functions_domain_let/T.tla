---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = (LET s == {[i \in {5} |-> 1], [i \in {"q"} |-> 1]} IN [i \in {5} |-> 1] \in s)
Next == UNCHANGED x
Inv == TRUE
====
