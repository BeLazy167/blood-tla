---- MODULE T ----
VARIABLE x
Init == x = 0
P == TRUE \/ TRUE
Next == P /\ UNCHANGED x
Inv == x = 0
====
