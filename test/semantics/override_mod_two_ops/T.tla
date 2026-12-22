---- MODULE T ----
EXTENDS M
G == 2
H == 3
VARIABLE x
Init == x = Val
Next == UNCHANGED x
Inv == x = 3
====
