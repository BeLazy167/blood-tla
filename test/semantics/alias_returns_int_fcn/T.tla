---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == x' = 1
Inv == x = 0
A == [i \in {2, 3} |-> x + i]
====
