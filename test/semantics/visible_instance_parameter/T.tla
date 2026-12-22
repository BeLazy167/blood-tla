---- MODULE T ----
EXTENDS Integers
VARIABLE x
I(p) == INSTANCE Sub WITH C <- p, v <- x
Init == x = 0
Next == UNCHANGED x
Inv == I(1)!C = 1
====
