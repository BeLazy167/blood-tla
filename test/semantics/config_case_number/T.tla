---- MODULE T ----
EXTENDS Integers
VARIABLE x
P(a) == a
R == 7
I(z) == INSTANCE Part
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
