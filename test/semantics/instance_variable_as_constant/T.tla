---- MODULE T ----
VARIABLE x
I == INSTANCE Sub WITH v <- 0
Init == x = 0
Next == UNCHANGED x
Inv == I!Inv
====
