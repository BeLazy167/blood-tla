---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = ([a |-> 1] \in {[a |-> 1], [a |-> "a"]})
Next == UNCHANGED x
====
