---- MODULE T ----
VARIABLE x

Init == x = 0
Next == UNCHANGED x
y == 1
Inv == {y \in {1} = TRUE} = {TRUE}
====
