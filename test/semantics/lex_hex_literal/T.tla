---- MODULE T ----
VARIABLE x
Init == x = \hFF
Next == UNCHANGED x
Inv == x = 255
====
