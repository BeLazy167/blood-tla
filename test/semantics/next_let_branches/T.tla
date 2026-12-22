---- MODULE T ----
VARIABLE x
Init == x = 0
Next == LET S == x' IN (x' = 0 /\ S = 0) \/ (x' = 1 /\ S = 1)
Inv == x = 0
====
