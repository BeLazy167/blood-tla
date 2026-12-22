---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
RECURSIVE F(_), _ ++ _
F(n) == n ++ 1
a ++ b == IF a = 0 THEN b ELSE (a - 1) ++ b
Inv == F(2) = 1
====
