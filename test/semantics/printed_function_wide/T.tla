---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<[s \in SUBSET {1, 2, 3} |-> <<s, Cardinality(s), Cardinality(s) * 1000>>]>>)
====
