---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == x' = 1 /\ \E i \in {1, 2} : i > 0
====
