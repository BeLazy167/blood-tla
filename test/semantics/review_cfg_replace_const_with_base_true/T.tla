---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
CONSTANT C
VARIABLE x
Init == x = C
Next == UNCHANGED x
====
