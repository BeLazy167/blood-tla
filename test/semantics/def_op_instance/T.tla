---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
a (+) b == INSTANCE Integers
Inv == TRUE
====
