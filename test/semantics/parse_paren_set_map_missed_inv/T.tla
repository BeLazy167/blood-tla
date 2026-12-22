---- MODULE T ----
EXTENDS FiniteSets
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 0 /\ Cardinality({(y \in {1}) : y \in {1, 2}}) = 1
====
