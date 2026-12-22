---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == UNCHANGED x
RECURSIVE -. _
-. a == IF a = 0 THEN 7 ELSE -. (a - 1)
Inv == (- 3) = 7
====
