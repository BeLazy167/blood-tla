---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
P == FALSE
Init == x = P
Next == UNCHANGED x
====
