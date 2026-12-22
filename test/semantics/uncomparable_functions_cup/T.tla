---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({[i \in {5} |-> 1], [i \in {5} |-> "a"]} \cup {[i \in {5} |-> 1]})
Next == UNCHANGED x
Inv == TRUE
====
