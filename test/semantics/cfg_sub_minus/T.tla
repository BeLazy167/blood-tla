---- MODULE T ----
EXTENDS Integers
CONSTANT N(_, _)
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == N(3, 2) = 1
====
