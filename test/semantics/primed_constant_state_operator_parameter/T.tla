---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
St(a) == a = x
I(z) == INSTANCE Part WITH Op <- St, v <- x
Init == x = 0
Next == I(1)!A
Inv == x < 1
====
