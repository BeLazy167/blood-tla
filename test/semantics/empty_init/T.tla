---- MODULE T ----
VARIABLE x
Init == x \in {}
Next == UNCHANGED x
Inv == x = 0
====
