---- MODULE T ----
EXTENDS Common
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Cc = 5
====
Some words here.
---- MODULE Common ----
EXTENDS Naturals
Cc == 5
====
More words
