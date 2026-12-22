---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == {<<1, 2>> \in {<<1, 2>>}} = {TRUE}
====
