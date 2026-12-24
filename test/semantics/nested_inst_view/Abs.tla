---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
ViewVal == <<L(0)!Val, L(1)!Val>>
====
