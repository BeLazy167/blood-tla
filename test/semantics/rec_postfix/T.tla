---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
RECURSIVE _ ^+
a ^+ == IF a = 0 THEN 0 ELSE (a - 1)^+
Inv == 3^+ = 0
====
