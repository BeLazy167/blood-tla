---- MODULE T ----
VARIABLE x
Init == x = 0 /\ ENABLED (x' = 1)
Next == UNCHANGED x
Inv == x = 0
====
