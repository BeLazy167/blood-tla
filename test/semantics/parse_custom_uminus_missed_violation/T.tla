---- MODULE T ----
EXTENDS Naturals
-. a == a + 100
VARIABLE x
Init == x = -5
Next == UNCHANGED x
Inv == x = 0 - 5
====
