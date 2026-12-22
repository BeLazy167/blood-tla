---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == 1
R == F + 1
Init == x = 0
Next == UNCHANGED x
Inv == F = x
====
