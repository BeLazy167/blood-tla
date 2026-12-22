---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(z) == INSTANCE Part WITH Op <- LAMBDA a : a = z, v <- x
Init == x = 0
Next == UNCHANGED x
T == I(x')!A
Inv == TRUE
====
