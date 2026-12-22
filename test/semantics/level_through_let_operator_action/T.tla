---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Lq(O(_)) == LET Q == INSTANCE Op2 WITH v <- x IN Q!P
Init == x = 0
Next == UNCHANGED x
Thing == Lq(LAMBDA a : a = x')
Inv == TRUE
====
