---- MODULE T ----
EXTENDS Integers
VARIABLE x
CONSTANT K
Init == x = 0
Next == UNCHANGED x
Inv == K > x
====
