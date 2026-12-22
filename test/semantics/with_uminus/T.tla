---- MODULE T ----
EXTENDS Integers
---- MODULE N ----
CONSTANT Op(_)
Z == Op(3)
====
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Q == INSTANCE N WITH Op <- -.
Inv == Q!Z = 0 - 3
====
