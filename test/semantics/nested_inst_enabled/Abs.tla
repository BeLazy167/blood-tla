---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
Act == x' = (x + 1) % 3
En1 == ENABLED (Act /\ L(0)!Step)
En2 == ENABLED <<Act /\ L(1)!Step>>_x
====
