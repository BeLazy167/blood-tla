---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
THEOREM Foo == TRUE
Foo == 3
Inv == TRUE
====
