---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 1
A == [y |-> x]
====
