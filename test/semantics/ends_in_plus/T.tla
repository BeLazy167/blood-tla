---- MODULE T ----
EXTENDS TLC, Naturals
VARIABLE x
Z == 1
Z2 == LET I == INSTANCE Part WITH O <- + IN 1
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
