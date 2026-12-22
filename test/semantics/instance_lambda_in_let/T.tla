---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET J == INSTANCE Sub WITH Op <- LAMBDA a : a + x IN J!V2 = 5
====
