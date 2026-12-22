---- MODULE T ----
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_x
Inv == y = 0
====
