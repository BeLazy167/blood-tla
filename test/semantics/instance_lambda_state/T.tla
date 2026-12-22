---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH Op <- LAMBDA a : a + x
Init == x = 0
Next == UNCHANGED x
Inv == I!V2 = 5
====
