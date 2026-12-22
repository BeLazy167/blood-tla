---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({[a |-> 1], [a |-> "a"]} \cap {})
Next == UNCHANGED x
Inv == TRUE
====
