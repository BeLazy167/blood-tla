---- MODULE T ----
VARIABLE x
Init == x = 0
y == 0
Next == [y \in {0}]_x
Inv == TRUE
====
