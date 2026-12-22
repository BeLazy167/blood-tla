---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = ({1, "a"} \ {1})
Next == UNCHANGED x
====
