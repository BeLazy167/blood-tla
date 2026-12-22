---- MODULE T ----
EXTENDS Integers
VARIABLE x
ASSUME L :: TRUE
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
