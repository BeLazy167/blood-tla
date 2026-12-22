---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = (LET s == {[a |-> 1], [a |-> "a"]} IN [a |-> 1] \in s)
Next == UNCHANGED x
Inv == TRUE
====
