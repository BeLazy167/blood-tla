---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(k) == INSTANCE Part WITH v <- x, c <- k
Init == x = 0
Next == LET IL == INSTANCE Part WITH v <- x, c <- 1 IN UNCHANGED IL!vs
Inv == x < 2
====
