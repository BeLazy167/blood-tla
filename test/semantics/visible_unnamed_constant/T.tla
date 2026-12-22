---- MODULE T ----
EXTENDS Integers
VARIABLE x
INSTANCE Sub WITH C <- 1, v <- x
Init == x = 0
Next == UNCHANGED x
Inv == C = 1
====
