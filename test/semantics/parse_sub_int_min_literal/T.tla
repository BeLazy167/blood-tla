---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 1 - 2147483648
Next == UNCHANGED x
Inv == x = -2147483647
====
