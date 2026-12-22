---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = -2147483648
Next == UNCHANGED x
Inv == x < 0
====
