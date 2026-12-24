---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
Check == L(0)!Step /\ (L(0)!Val' \in {0, 1})
====
