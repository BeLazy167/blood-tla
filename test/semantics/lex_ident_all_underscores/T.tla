---- MODULE T ----
VARIABLE x
__ == 1
Init == x = __
Next == UNCHANGED x
Inv == x = 1
====
