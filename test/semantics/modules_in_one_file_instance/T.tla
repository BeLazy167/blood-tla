---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == UNCHANGED x
I == INSTANCE Common
Inv == I!Cc = 5
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
