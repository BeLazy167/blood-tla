---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == LET a == PrintT("hi") IN x \in {1, 2} /\ a
Next == UNCHANGED x
====
