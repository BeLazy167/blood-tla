---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH Op <- 5
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
