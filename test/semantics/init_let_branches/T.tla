---- MODULE T ----
VARIABLE x
Init == LET S == x IN (x = 0 /\ S = 0) \/ (x = 1 /\ S = 1)
Next == UNCHANGED x
Inv == x = 0
====
