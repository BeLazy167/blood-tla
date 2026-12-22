---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = x + 1
AC == LET a == x
      IN a = 0 /\ (ENABLED (a = 1 /\ x' = 2))'
Inv == x < 2
====
