---- MODULE T ----
EXTENDS Other
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Oo = 5
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
