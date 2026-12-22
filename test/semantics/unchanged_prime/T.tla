---- MODULE T ----
VARIABLE x
Init == x = 0
Next == x' = 0 /\ UNCHANGED x'
Inv == TRUE
====
