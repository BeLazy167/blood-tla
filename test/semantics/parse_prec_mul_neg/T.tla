---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 2 * -3
Next == UNCHANGED x
Inv == x = -6
====
