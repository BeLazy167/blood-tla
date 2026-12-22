---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ([a |-> 1] \in {[a |-> 1], [a |-> "a"]})
Next == UNCHANGED x
Inv == TRUE
====
