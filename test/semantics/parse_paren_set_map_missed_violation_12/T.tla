---- MODULE T ----
EXTENDS FiniteSets
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Cardinality({(y \in {1}) : y \in {1, 2}}) = 1
====
