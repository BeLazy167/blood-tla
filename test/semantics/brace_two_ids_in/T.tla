---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
y == 1
z == 2
Inv == {y, z \in {2}} = {1, TRUE}
====
