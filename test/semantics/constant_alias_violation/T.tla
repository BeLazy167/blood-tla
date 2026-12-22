---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x = 0
A == [y |-> 1]
J == x = 1
====
