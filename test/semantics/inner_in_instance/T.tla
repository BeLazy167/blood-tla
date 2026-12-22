---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH c <- 5
Init == x = 0
Next == UNCHANGED x
Inv == I!Get = 11
====
