---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
S == {1}
Init == x = S
Next == UNCHANGED x
====
