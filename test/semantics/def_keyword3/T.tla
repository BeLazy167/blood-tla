---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
TEMPORALS == 1
Inv == TRUE
====
