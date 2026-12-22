---- MODULE T ----
EXTENDS TLC, Naturals
VARIABLE x
Z == 1
I == INSTANCE Part WITH O <- +
COROLLARY TRUE
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
