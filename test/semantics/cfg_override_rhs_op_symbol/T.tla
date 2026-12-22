---- MODULE T ----
EXTENDS Integers
CONSTANT Op(_, _)
VARIABLE x
Init == x = Op(2, 3)
Next == UNCHANGED x
Inv == x = 5
====
