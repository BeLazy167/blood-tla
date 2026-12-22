---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Part WITH c <- (L :: 1)
Init == x = 0
Next == UNCHANGED x
Inv == I!P = 1
====
