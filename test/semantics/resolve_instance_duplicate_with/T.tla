---- MODULE T ----
VARIABLE x
I == INSTANCE Sub WITH C <- 1, C <- 2
Init == x = 0
Next == UNCHANGED x
Inv == I!Val = 1
====
