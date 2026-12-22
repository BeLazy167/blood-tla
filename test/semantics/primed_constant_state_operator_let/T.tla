---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
St(a) == a = x

Init == x = 0
Next == LET IL == INSTANCE Part WITH Op <- St, v <- x IN IL!A
Inv == x < 1
====
