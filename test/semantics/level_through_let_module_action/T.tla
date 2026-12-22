---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(z) == INSTANCE Part WITH v <- x, c <- z
Init == x = 0
Next == UNCHANGED x
Thing == I(x')!P
Inv == TRUE
====
