---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 2 ^ -1
Next == UNCHANGED x
Inv == TRUE
====
