---- MODULE T ----
VARIABLE x
Next == x' = 0
Spec == TRUE /\ [][Next]_x
====
