---- MODULE T ----
VARIABLE x
Init == x = "\a"
Next == UNCHANGED x
Inv == x = "a"
====
