---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Lq(a) == LET Q == INSTANCE Part WITH v <- x, c <- a + 1 IN Q!P
Init == x = 0
Next == UNCHANGED x
Thing == Lq(x')
Inv == TRUE
====
