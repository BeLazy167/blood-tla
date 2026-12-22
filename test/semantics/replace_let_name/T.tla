---- MODULE T ----
EXTENDS Integers
VARIABLE x
CONSTANT K
Init == x = 0
Next == UNCHANGED x
Inv == LET loc == 1 IN loc = K
One == 1
====
