---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
---- MODULE N ----
CONSTANT Op(_, _)
Z == Op(3, 1)
====
Q == INSTANCE N WITH Op <- -
Inv == Q!Z = 2
====
