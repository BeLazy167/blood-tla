---- MODULE T ----
CONSTANT F(_)
G(a, b) == a
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 0
====
