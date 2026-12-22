---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Lq(c) == LET Q == INSTANCE Part WITH v <- x IN Q!P
Init == x = 0
Next == UNCHANGED x
Thing == Lq(x')
Inv == TRUE
====
