---- MODULE T ----
EXTENDS FiniteSets
VARIABLE x
Init == x = Cardinality([1 -> {}])
Next == UNCHANGED x
====
