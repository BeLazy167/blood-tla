---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
a /\ b == 5
Inv == (TRUE /\ TRUE) = 5
====
