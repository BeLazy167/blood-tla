---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == (CASE OTHER -> TRUE)
====
