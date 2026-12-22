---- MODULE T ----
EXTENDS Integers
VARIABLE x
INSTANCE Sub WITH Op <- LAMBDA a : a + 2
Init == x = 0
Next == UNCHANGED x
Inv == V2 = 7
====
