---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ [][Next]_x /\ []TRUE
Inv == x = 0
====
