---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == L(1):: x = 0
====
