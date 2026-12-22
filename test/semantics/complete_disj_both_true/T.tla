---- MODULE T ----
VARIABLE x
Init == x = 0
Next == x' = 1 /\ (x' = 1 \/ x' = 1)
====
