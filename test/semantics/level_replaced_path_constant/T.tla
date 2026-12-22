---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Rf(a) == 5
Rn == 5
I(z) == INSTANCE Part WITH v <- x, c <- z
Lq(a) == I(a)!P
Init == x = 0
Next == UNCHANGED x
Thing == I(1)!P
Other == Lq(1)
Inv == TRUE
====
