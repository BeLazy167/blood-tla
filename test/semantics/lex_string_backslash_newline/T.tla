---- MODULE T ----
VARIABLE x
Init == x = "a\
b"
Next == UNCHANGED x
Inv == TRUE
====
