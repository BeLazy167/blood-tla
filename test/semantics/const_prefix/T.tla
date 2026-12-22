---- MODULE T ----
EXTENDS Naturals
CONSTANT -. _
VARIABLE x
Init == x = 0
Next == UNCHANGED x
P(a) == a + 1
Inv == (- 1) = 2
====
