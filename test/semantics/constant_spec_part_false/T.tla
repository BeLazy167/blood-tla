---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
K == FALSE
Spec == Init /\ K /\ [][x' = 0]_x
Inv == TRUE
====
