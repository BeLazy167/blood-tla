---- MODULE T ----
VARIABLE x
Init == x = 0
OtherInit == x = 1
Next == UNCHANGED x
Inv == x = 1
====
