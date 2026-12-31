---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = CopiesIn(1, [i \in {1} |-> TRUE])
====
