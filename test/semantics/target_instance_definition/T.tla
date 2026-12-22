---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH v <- x
Init == x = 0
Next == I!P = 1
Inv == x = 0
====
