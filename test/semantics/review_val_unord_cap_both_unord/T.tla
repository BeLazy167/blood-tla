---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = ({1, "a"} \cap {1, "b"})
Next == UNCHANGED x
====
