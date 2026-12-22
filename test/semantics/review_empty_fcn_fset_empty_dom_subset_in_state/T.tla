---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = SUBSET [{} -> {1}]
Next == UNCHANGED x
====
