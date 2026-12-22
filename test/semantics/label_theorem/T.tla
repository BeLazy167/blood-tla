---- MODULE T ----
EXTENDS Integers
VARIABLE x
THEOREM L :: TRUE
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
