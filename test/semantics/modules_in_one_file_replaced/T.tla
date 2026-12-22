---- MODULE T ----
EXTENDS Common
VARIABLE x
Init == x = 0
Next == UNCHANGED x
R == 7
Inv == Cc = 7
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
