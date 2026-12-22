---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Lr(a) == LET Q == INSTANCE Part WITH v <- x, c <- a IN Q!P
Lq(a) == Lr(a) + 1
Init == x = 0
Next == UNCHANGED x
Thing == Lq(x')
Inv == TRUE
====
