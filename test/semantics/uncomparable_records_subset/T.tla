---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = ({[a |-> 1]} \subseteq {[a |-> 1], [a |-> "a"]})
Next == UNCHANGED x
Inv == TRUE
====
