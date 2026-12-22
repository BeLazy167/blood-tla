---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
THEOREM x = 0
<1> DEFINE
q == 1
<1> QED OBVIOUS
Yy == 3
Inv == Yy \in {1, 2, 3}
====
