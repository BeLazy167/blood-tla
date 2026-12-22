---- MODULE T ----
EXTENDS Integers
VARIABLE x
ASSUME FALSE
Init == x = 0
Next == UNCHANGED x
Inv == FALSE
====
