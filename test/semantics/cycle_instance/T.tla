---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE A
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
