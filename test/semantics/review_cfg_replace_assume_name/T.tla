---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
ASSUME A1 == TRUE
R == FALSE
Init == x = A1
Next == UNCHANGED x
====
