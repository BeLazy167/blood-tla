---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Op(_ foo _, a) == a
Inv == TRUE
====
