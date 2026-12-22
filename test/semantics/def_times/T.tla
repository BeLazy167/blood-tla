---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
a \X b == a
Inv == TRUE
====
