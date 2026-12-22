---- MODULE T ----
EXTENDS Other
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Oo = 6
====
---- MODULE Other ----
EXTENDS Common
Oo == Cc + 1
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
