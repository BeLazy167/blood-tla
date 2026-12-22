---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({[a |-> 1], [a |-> "a"]} \cup {[a |-> 1]})
Next == UNCHANGED x
Inv == TRUE
====
