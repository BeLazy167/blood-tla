---- MODULE T ----
EXTENDS Integers
VARIABLE x
I(p) == INSTANCE Sub WITH Op <- LAMBDA a : a + p
Init == x = 0
Next == UNCHANGED x
Inv == I(3)!V2 = 8
====
