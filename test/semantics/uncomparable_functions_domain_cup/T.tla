---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({[i \in {5} |-> 1], [i \in {"q"} |-> 1]} \cup {[i \in {5} |-> 1]})
Next == UNCHANGED x
Inv == TRUE
====
