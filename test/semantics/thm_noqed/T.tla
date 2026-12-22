---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
THEOREM x = 0
<1>1. x = 0 OBVIOUS
Yy == 3
Inv == Yy \in {1, 2, 3}
====
