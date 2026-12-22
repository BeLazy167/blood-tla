---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
St(a) == a = x
I == INSTANCE Part WITH Op <- St, v <- x
Init == x = 0
Next == I!A
Inv == x < 1
====
