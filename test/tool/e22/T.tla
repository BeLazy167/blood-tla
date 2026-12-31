---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = BagCardinality([i \in {1} |-> x])
====
