---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(k) == INSTANCE Part WITH v <- x, c <- k
Init == x = 0
Next == I(1)!Still \/ UNCHANGED I(2)!vs
Inv == x < 2
====
