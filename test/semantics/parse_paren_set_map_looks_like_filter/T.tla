---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == {(y \in {1, 2}) : y \in {1, 2, 3}} = {TRUE, FALSE}
====
