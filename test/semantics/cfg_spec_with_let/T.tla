---- MODULE T ----
VARIABLE x
Next == UNCHANGED x
Spec == LET I == x = 0 IN I /\ [][Next]_x
Inv == x = 0
====
