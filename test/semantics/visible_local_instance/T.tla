---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH C <- 1, v <- x
Init == x = 0
Next == UNCHANGED x
Inv == I!Len(<<>>) = 0
====
