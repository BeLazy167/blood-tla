---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
y == TRUE
Inv == {y \in {TRUE} \/ x = 0} = {TRUE}
====
