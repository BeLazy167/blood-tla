---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(k) == INSTANCE Part WITH v <- x, c <- k
Init == x = 0
Next == LET IL == INSTANCE Part WITH v <- x, c <- x + 1 IN x < 3 /\ IL!A
Inv == x < 2
====
