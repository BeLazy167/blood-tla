---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == LET RECURSIVE _ ++ _
 a ++ b == IF a = 0 THEN b ELSE (a - 1) ++ b IN 2 ++ 1 = 1
====
