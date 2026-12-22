---- MODULE T ----
EXTENDS M
G == 2
VARIABLE x
Init == x = Val
Next == UNCHANGED x
Inv == x = 9
====
