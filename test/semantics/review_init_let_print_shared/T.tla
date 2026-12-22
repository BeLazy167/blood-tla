---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, y
Init == LET a == Print("p", 1) IN x \in {1, 2} /\ y = a
Next == UNCHANGED <<x, y>>
====
