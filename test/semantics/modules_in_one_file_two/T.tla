---- MODULE T ----
EXTENDS Common, Other
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Cc = Oo
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====

---- MODULE Other ----
EXTENDS Naturals
Oo == 5
====
