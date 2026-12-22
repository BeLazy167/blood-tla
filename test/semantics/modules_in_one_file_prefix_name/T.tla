---- MODULE T ----
EXTENDS Common
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Cc = 5
====
---- MODULE Common2 ----
EXTENDS Naturals
Cc == 5
====
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
