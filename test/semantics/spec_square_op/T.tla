---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
v(n) == x
Spec == Init /\ [][Next]_v(1)
Inv == TRUE
====
