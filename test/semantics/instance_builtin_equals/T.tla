---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH Op <- =
Init == x = 0
Next == UNCHANGED x
Inv == ~I!Val
====
