---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
THEOREM Th == TRUE
R == 7
Init == x = Th
Next == UNCHANGED x
====
