---- MODULE T ----
EXTENDS Integers
RECURSIVE _ (+) _
a (+) b == IF b = 0 THEN a ELSE (a + 1) (+) (b - 1)
VARIABLE x
Init == x = (2 (+) 3)
Next == UNCHANGED x
Inv == x = 5
====
