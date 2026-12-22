---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
v(n) == x
Spec == Init /\ [][Next]_x /\ WF_v(1)(Next)
Inv == TRUE
====
