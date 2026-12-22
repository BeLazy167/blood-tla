---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == \E BOOLEAN \in {1} : BOOLEAN = 1
====
