---- MODULE T ----
EXTENDS TLC, Naturals
VARIABLE x
Z == 1
I == INSTANCE Part WITH O <- +
HIDE DEF Z
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
